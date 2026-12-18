package com.timemaker.android.ui.day

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.ai.parseQuick
import com.timemaker.android.data.AppDatabase
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Event
import com.timemaker.android.data.model.PlanItem
import com.timemaker.android.util.DAY_MS
import com.timemaker.android.util.startOfDay
import com.timemaker.android.util.startOfDayOffset
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

class TimelineViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)

    val categories: StateFlow<List<com.timemaker.android.data.model.Category>> =
        repo.categories.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    private val _dayOffset = kotlinx.coroutines.flow.MutableStateFlow(0)
    val dayOffset: StateFlow<Int> = _dayOffset.asStateFlow()

    val dayStart: StateFlow<Long> = _dayOffset.map { startOfDayOffset(it) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), startOfDay())

    val events: StateFlow<List<Event>> = repo.allEvents.combine(dayStart) { list, s ->
        list.filter { it.startMs in s until s + DAY_MS }
            .sortedBy { it.startMs }
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val plans: StateFlow<List<PlanItem>> = dayStart.flatMapLatest { d ->
        repo.planOfDay(d)
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val totalMs: StateFlow<Long> = events.map { it.sumOf { e -> e.durationMs } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), 0L)

    fun shiftDay(delta: Int) {
        _dayOffset.value += delta
    }

    /** 团团一句话记一笔（本地解析版） */
    fun quickAdd(text: String) {
        val p = parseQuick(text)
        viewModelScope.launch {
            val cat = repo.getCategoryByName(p.categoryHint) ?: repo.getCategoryByName("其他")
            val catId = cat?.id ?: 0
            val durMin = if (p.durationMin > 0) p.durationMin else 30
            val end = System.currentTimeMillis()
            val start = end - durMin * 60_000L
            repo.insertEvent(
                Event(
                    categoryId = catId,
                    title = p.title,
                    startMs = start,
                    endMs = end,
                    tags = p.tags.joinToString(",")
                )
            )
        }
    }

    fun saveEvent(event: Event) {
        viewModelScope.launch {
            val id = if (event.id == 0L) repo.insertEvent(event) else { repo.updateEvent(event); event.id }
            // 联动：把时间重叠且未完成的计划项标记为已完成
            val day = dayStart.value
            repo.planOfDayOnce(day).firstOrNull { !it.done && event.startMs < it.planEndMs && event.endMs > it.planStartMs }
                ?.let { repo.updatePlan(it.copy(done = true, actualEventId = id)) }
        }
    }

    fun deleteEvent(event: Event) {
        viewModelScope.launch { repo.deleteEvent(event) }
    }
}
