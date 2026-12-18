package com.timemaker.android.ui.plan

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Memo
import com.timemaker.android.data.model.PlanItem
import com.timemaker.android.data.model.Event
import com.timemaker.android.util.parseDateStart
import com.timemaker.android.util.startOfDay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.util.Calendar

/** 考公 6 科参考方案（真实老师，演示数据） */
data class SubjectPlan(
    val name: String,
    val teacher: String,
    val meta: String,
    val quota: String
)

object ExamPlan {
    val subjects = mutableListOf(
        SubjectPlan("资料分析", "高照", "3+2实战班16节 · 夸夸刷12章", "今日配额：第8–16节"),
        SubjectPlan("判断推理", "花生十三 + 刘义恒 + 程意", "逻辑12 · 图推10 · 定义类比", "图推 7/10 达标"),
        SubjectPlan("言语", "张弓", "方法精讲12节", "✅ 已完成，保温刷题"),
        SubjectPlan("申论", "白鹭 + 袁东", "小题精练 + 大作文", "今日：小题精练"),
        SubjectPlan("数量", "花生 + 小p", "数量 + 数推", "今日：模块刷题"),
        SubjectPlan("常识/政治", "超格", "政治早自习28节 · 常识14节", "今日：政治早自习")
    )
}

class PlanViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)
    val dayStart: Long = startOfDay()

    val plans: StateFlow<List<PlanItem>> =
        repo.planOfDay(dayStart).stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val categories = repo.categories.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    private val _lastAdjust = MutableStateFlow<String?>(null)
    val lastAdjust: StateFlow<String?> = _lastAdjust.asStateFlow()

    private fun atHm(h: Int, m: Int): Long {
        val c = Calendar.getInstance().apply { timeInMillis = dayStart }
        c.set(Calendar.HOUR_OF_DAY, h); c.set(Calendar.MINUTE, m); c.set(Calendar.SECOND, 0)
        return c.timeInMillis
    }

    /** 依据考公方案自动生成今日计划（幂等：先清当天再写） */
    fun generateToday() {
        viewModelScope.launch {
            val catId = (repo.getCategoryByName("学习") ?: repo.getCategoryByName("其他"))?.id ?: 0
            val segs = listOf(
                "资料分析·高照" to ("09:05" to "10:20"),
                "判断推理·图推(刘义恒)" to ("10:40" to "12:00"),
                "言语·保温(张弓)" to ("14:00" to "15:30"),
                "申论·小题(白鹭)" to ("15:50" to "17:00"),
                "数量关系(花生+小p)" to ("19:00" to "20:30"),
                "常识/政治(超格)" to ("20:40" to "21:30")
            )
            repo.planOfDayOnce(dayStart).forEach { repo.deletePlan(it) }
            segs.forEach { (title, pair) ->
                val (s, e) = pair
                val (sh, sm) = s.split(":").map { it.toInt() }
                val (eh, em) = e.split(":").map { it.toInt() }
                repo.insertPlan(
                    PlanItem(
                        dayStartMs = dayStart, categoryId = catId, title = title,
                        planStartMs = atHm(sh, sm), planEndMs = atHm(eh, em), source = "ai"
                    )
                )
            }
        }
    }

    /** 解析 AI 一句话命令：生成/添加/调整计划 */
    fun handleAiCommand(text: String) {
        viewModelScope.launch {
            val t = text.trim()
            if (t.isEmpty()) return@launch
            when {
                t.contains("生成") || t.contains("排") || t.contains("今天") || t.contains("计划") || t.contains("考公") -> {
                    generateToday()
                    _lastAdjust.value = "已按参考方案生成今日 6 段计划。"
                }
                else -> {
                    // 尝试按时间解析成一段计划
                    val p = com.timemaker.android.ai.parseQuick(t)
                    if (p.startMs > 0) {
                        val catId = categories.value.firstOrNull { it.name == p.categoryHint }?.id
                            ?: repo.getCategoryByName(p.categoryHint)?.id
                            ?: (repo.getCategoryByName("学习") ?: repo.getCategoryByName("其他"))?.id ?: 0
                        var e = p.endMs
                        if (e <= p.startMs && p.durationMin > 0) e = p.startMs + p.durationMin * 60_000L
                        if (e <= p.startMs) e = p.startMs + 60 * 60_000L
                        repo.insertPlan(
                            PlanItem(
                                dayStartMs = dayStart, categoryId = catId, title = p.title,
                                planStartMs = p.startMs, planEndMs = e,
                                source = "ai", note = "AI 解析：$t"
                            )
                        )
                        _lastAdjust.value = "已添加：${p.title} ${formatHm(p.startMs)}-${formatHm(e)}"
                    } else {
                        _lastAdjust.value = "团团没听懂时间，试着写「14:00-15:30 学资料分析」"
                    }
                }
            }
        }
    }

    private fun formatHm(ms: Long): String {
        val c = Calendar.getInstance().apply { timeInMillis = ms }
        return String.format("%02d:%02d", c.get(Calendar.HOUR_OF_DAY), c.get(Calendar.MINUTE))
    }

    /** 突发：把你说的具体时间 + 事情解析成一条计划写上去（不自动重排，避免乱动你的安排） */
    fun burstPlan(text: String) {
        viewModelScope.launch {
            val t = text.trim()
            if (t.isEmpty()) return@launch
            val p = com.timemaker.android.ai.parseQuick(t)
            val start = if (p.startMs > 0) p.startMs else atHm(15, 0)
            var end = if (p.endMs > p.startMs) p.endMs else start + (if (p.durationMin > 0) p.durationMin * 60_000L else 3_600_000L)
            if (end <= start) end = start + 3_600_000L
            val catId = categories.value.firstOrNull { it.name == p.categoryHint }?.id
                ?: repo.getCategoryByName(p.categoryHint)?.id
                ?: (repo.getCategoryByName("其他") ?: repo.getCategoryByName("生活"))?.id ?: 0
            val title = p.title.ifBlank { "突发事项" }
            repo.insertPlan(
                PlanItem(
                    dayStartMs = dayStart, categoryId = catId, title = title,
                    planStartMs = start, planEndMs = end,
                    source = "burst", note = "突发：$t"
                )
            )
            _lastAdjust.value = "已加入突发：${formatHm(start)}–${formatHm(end)} $title"
        }
    }

    fun clearAdjust() { _lastAdjust.value = null }

    /** 把脚本导出的计划 JSON 导入到「预计计划」 */
    fun importPlans(json: String) {
        viewModelScope.launch {
            try {
                val arr = org.json.JSONArray(json)
                var n = 0
                for (i in 0 until arr.length()) {
                    val o = arr.getJSONObject(i)
                    val dateStr = o.optString("date", "")
                    val dayStartMs = if (dateStr.isNotBlank()) parseDateStart(dateStr) ?: dayStart else dayStart
                    val (sh, sm) = parseHm(o.optString("start", "09:00"))
                    val (eh, em) = parseHm(o.optString("end", "10:00"))
                    val title = o.optString("title", "").ifBlank { continue }
                    val catName = o.optString("category", "")
                    val catId = if (catName.isNotBlank()) repo.getCategoryByName(catName)?.id
                        else null
                        ?: (repo.getCategoryByName("学习") ?: repo.getCategoryByName("其他"))?.id ?: 0
                    repo.insertPlan(
                        PlanItem(
                            dayStartMs = dayStartMs, categoryId = catId, title = title,
                            planStartMs = dayStartMs + sh * 3_600_000L + sm * 60_000L,
                            planEndMs = dayStartMs + eh * 3_600_000L + em * 60_000L,
                            source = "import"
                        )
                    )
                    n++
                }
                _lastAdjust.value = "已导入 $n 条计划到预计计划"
            } catch (e: Exception) {
                _lastAdjust.value = "导入失败：${e.message}"
            }
        }
    }

    private fun parseHm(s: String): Pair<Int, Int> {
        val parts = s.split(":")
        val h = parts.getOrNull(0)?.toIntOrNull() ?: 9
        val m = parts.getOrNull(1)?.toIntOrNull() ?: 0
        return h to m
    }

    /** 保存用户编辑后的参考方案 */
    fun updateSubject(index: Int, subject: SubjectPlan) {
        ExamPlan.subjects.toMutableList()[index] = subject
    }

    fun saveEvent(event: Event) {
        viewModelScope.launch { repo.insertEvent(event) }
    }
}
