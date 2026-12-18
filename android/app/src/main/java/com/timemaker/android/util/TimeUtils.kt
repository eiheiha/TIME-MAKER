package com.timemaker.android.util

import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Locale

const val DAY_MS = 24L * 60 * 60 * 1000

/** 某天 0 点的时间戳 */
fun startOfDay(ts: Long = System.currentTimeMillis()): Long {
    val c = Calendar.getInstance().apply { timeInMillis = ts }
    c.set(Calendar.HOUR_OF_DAY, 0)
    c.set(Calendar.MINUTE, 0)
    c.set(Calendar.SECOND, 0)
    c.set(Calendar.MILLISECOND, 0)
    return c.timeInMillis
}

/** "2026-08-09" -> 当天 0 点时间戳 */
fun parseDateStart(dateStr: String): Long? {
    return try {
        val sdf = SimpleDateFormat("yyyy-MM-dd", Locale.getDefault())
        val d = sdf.parse(dateStr) ?: return null
        startOfDay(d.time)
    } catch (e: Exception) { null }
}

/** 相对某天的偏移（delta 天）后的 0 点 */
fun startOfDayOffset(deltaDays: Int, base: Long = System.currentTimeMillis()): Long {
    return startOfDay(base) + deltaDays * DAY_MS
}

/** HH:mm */
fun fmtTime(ts: Long): String {
    val c = Calendar.getInstance().apply { timeInMillis = ts }
    return "%02d:%02d".format(c.get(Calendar.HOUR_OF_DAY), c.get(Calendar.MINUTE))
}

/** M月d日 周X */
fun fmtDate(ts: Long): String {
    val c = Calendar.getInstance().apply { timeInMillis = ts }
    val wk = arrayOf("日", "一", "二", "三", "四", "五", "六")[c.get(Calendar.DAY_OF_WEEK) - 1]
    return "${c.get(Calendar.MONTH) + 1}月${c.get(Calendar.DAY_OF_MONTH)}日 周$wk"
}

/** 时长 -> "1小时20分" / "35分" */
fun fmtDuration(ms: Long): String {
    val totalMin = (ms / 60000).toInt()
    val h = totalMin / 60
    val m = totalMin % 60
    return when {
        h > 0 && m > 0 -> "${h}小时${m}分"
        h > 0 -> "${h}小时"
        else -> "${m}分"
    }
}

/** 把 HH:mm 合并进某天 0 点，得到时间戳 */
fun combineDayTime(dayStart: Long, hour: Int, minute: Int): Long {
    return dayStart + hour * 3600_000L + minute * 60_000L
}

/** 短星期标签：今天/昨天/周X */
fun fmtWeekShort(ts: Long): String {
    val today = startOfDay()
    val c = Calendar.getInstance().apply { timeInMillis = ts }
    val wk = arrayOf("日", "一", "二", "三", "四", "五", "六")[c.get(Calendar.DAY_OF_WEEK) - 1]
    return when (ts) {
        today -> "今天"
        today - DAY_MS -> "昨天"
        else -> "周$wk"
    }
}
