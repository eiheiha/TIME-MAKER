package com.timemaker.android.ai

/**
 * 团团「一句话记一笔」本地解析（MVP 离线版）。
 * 真实联网调用时，可把同样的输入交给 LLM，再映射回 ParsedIntent。
 */
data class ParsedIntent(
    val title: String,
    val categoryHint: String,   // 推测的分类名
    val durationMin: Int,       // 时长（分钟），0 表示未识别
    val startMs: Long = 0L,     // 识别出的开始时间（当天 0 时为基准毫秒）
    val endMs: Long = 0L,       // 识别出的结束时间
    val tags: List<String> = emptyList()
)

/** 把 HH:MM 转成当天毫秒 */
fun timeOfToday(h: Int, m: Int): Long {
    val c = java.util.Calendar.getInstance()
    c.set(java.util.Calendar.HOUR_OF_DAY, h)
    c.set(java.util.Calendar.MINUTE, m)
    c.set(java.util.Calendar.SECOND, 0)
    c.set(java.util.Calendar.MILLISECOND, 0)
    return c.timeInMillis
}

private val CATEGORY_RULES = listOf(
    "学习" to listOf("学习", "背", "单词", "英语", "考公", "看书", "读书", "刷题", "听课", "复习"),
    "睡眠" to listOf("睡", "午休", "休息", "躺"),
    "生活" to listOf("吃饭", "早餐", "午餐", "晚餐", "洗澡", "购物", "出门", "通勤", "家务"),
    "运动" to listOf("运动", "跑步", "健身", "瑜伽", "散步", "打球"),
    "工作" to listOf("工作", "开会", "办公", "写代码", "项目"),
    "娱乐" to listOf("游戏", "视频", "刷", "追剧", "音乐", "聊天")
)

private val TAG_RULES = listOf(
    "高效" to listOf("高效", "专注", "认真"),
    "摸鱼" to listOf("摸鱼", "发呆", "走神"),
    "备考" to listOf("备考", "冲刺", "复习")
)

private fun normalizeHour(raw: String, def: Int): Int {
    var h = raw.toIntOrNull() ?: def
    if (h in 0..11 && (Regex("下午|晚上|晚").containsMatchIn(raw)) ) h += 12
    return h
}

private fun extractTimes(text: String): Pair<Long, Long>? {
    // 14:00-15:30 或 14:00~15:30
    val clockRange = Regex("""(\d{1,2}):(\d{2})\s*[\-~到]\s*(\d{1,2}):(\d{2})""").find(text)
    if (clockRange != null) {
        val (_, sh, sm, eh, em) = clockRange.groupValues
        val s = timeOfToday(sh.toInt(), sm.toInt())
        var e = timeOfToday(eh.toInt(), em.toInt())
        if (e <= s) e += 24 * 60 * 60_000L
        return s to e
    }
    // 下午3点到5点 / 3点到5点 / 9-11点
    val zhRange = Regex("""(上午|下午|晚上|早|晚)?\s*(\d{1,2})\s*[点:]?\s*[\-~到]\s*(上午|下午|晚上|早|晚)?\s*(\d{1,2})\s*点?""").find(text)
    if (zhRange != null) {
        val (a1, h1, a2, h2) = zhRange.groupValues.drop(1)
        var sh = h1.toIntOrNull() ?: return null
        var eh = h2.toIntOrNull() ?: return null
        if (a1.contains("下午") || a1.contains("晚")) { if (sh in 1..11) sh += 12 }
        if (a2.contains("下午") || a2.contains("晚")) { if (eh in 1..11) eh += 12 }
        if (eh <= sh) eh += 12
        val s = timeOfToday(sh, 0)
        var e = timeOfToday(eh, 0)
        if (e <= s) e += 24 * 60 * 60_000L
        return s to e
    }
    // 单个时间：下午3点学了1小时
    val single = Regex("""(上午|下午|晚上|早|晚)?\s*(\d{1,2})\s*[点:]\s*(\d{1,2})?""").find(text)
    if (single != null) {
        val (_, ampm, h, m) = single.groupValues
        var sh = h.toIntOrNull() ?: return null
        if (ampm.contains("下午") || ampm.contains("晚")) { if (sh in 1..11) sh += 12 }
        val sm = m.toIntOrNull() ?: 0
        val s = timeOfToday(sh, sm)
        return s to 0L
    }
    return null
}

/** 解析 "刚背了30分钟单词" 或 "14:00-15:30 学资料分析" 之类的句子 */
fun parseQuick(raw: String): ParsedIntent {
    val text = raw.trim()
    if (text.isEmpty()) return ParsedIntent("", "其他", 0)

    // 时间范围
    var startMs = 0L
    var endMs = 0L
    val times = extractTimes(text)
    if (times != null) { startMs = times.first; endMs = times.second }

    // 时长
    var durationMin = 0
    val hourM = Regex("""(\d+(\.\d+)?)\s*(小时|个钟|h|H)""").find(text)
    val minM = Regex("""(\d+)\s*(分钟|分|min|m|M)""").find(text)
    if (hourM != null) {
        durationMin += (hourM.groupValues[1].toDoubleOrNull() ?: 0.0).toInt() * 60
    }
    if (minM != null) {
        durationMin += minM.groupValues[1].toInt()
    }
    if (endMs == 0L && startMs != 0L && durationMin > 0) {
        endMs = startMs + durationMin * 60_000L
    }

    // 分类
    var categoryHint = "其他"
    for ((cat, keys) in CATEGORY_RULES) {
        if (keys.any { text.contains(it) }) { categoryHint = cat; break }
    }

    // 标签
    val tags = TAG_RULES.filter { (_, keys) -> keys.any { text.contains(it) } }.map { it.first }

    // 标题：去掉时长/时间数字部分，留动作词
    var title = text
        .replace(Regex("""\d{1,2}:\d{2}\s*[\-~到]\s*\d{1,2}:\d{2}"""), "")
        .replace(Regex("""(上午|下午|晚上|早|晚)?\s*\d{1,2}\s*[点:]?\s*[\-~到]\s*(上午|下午|晚上|早|晚)?\s*\d{1,2}\s*点?"""), "")
        .replace(Regex("""(上午|下午|晚上|早|晚)?\s*\d{1,2}\s*[点:]\s*\d{1,2}"""), "")
        .replace(Regex("""\d+(\.\d+)?\s*(小时|个钟|h|H)"""), "")
        .replace(Regex("""\d+\s*(分钟|分|min|m|M)"""), "")
        .replace(Regex("""[了我刚的]+"""), "")
        .trim()
    if (title.isEmpty()) title = categoryHint

    return ParsedIntent(title = title, categoryHint = categoryHint, durationMin = durationMin,
        startMs = startMs, endMs = endMs, tags = tags)
}
