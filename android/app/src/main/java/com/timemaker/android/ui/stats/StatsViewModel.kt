package com.timemaker.android.ui.stats

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.data.AppDatabase
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Category
import com.timemaker.android.ui.components.DonutSlice
import com.timemaker.android.ui.theme.colorFromHex
import com.timemaker.android.util.DAY_MS
import com.timemaker.android.util.fmtWeekShort
import com.timemaker.android.util.startOfDay
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn

data class WeekBar(val label: String, val minutes: Int)

class StatsViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)

    val categories: StateFlow<List<Category>> =
        repo.categories.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    private val allEvents = repo.allEvents

    /** 今天各分类时长（分钟）环形图 */
    val todaySlices: StateFlow<List<DonutSlice>> = allEvents.combine(categories) { evs, cats ->
        val s = startOfDay()
        val map = mutableMapOf<Long, Long>()
        evs.filter { it.startMs in s until s + DAY_MS }.forEach { e ->
            map[e.categoryId] = (map[e.categoryId] ?: 0L) + e.durationMs
        }
        cats.mapNotNull { cat ->
            val v = map[cat.id] ?: 0L
            if (v > 0) DonutSlice(cat.name, v / 60000f, colorFromHex(cat.colorHex)) else null
        }
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val todayTotalMin: StateFlow<Int> = todaySlices.map { it.sumOf { s -> s.value.toDouble() }.toInt() }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), 0)

    /** 近 7 天每日总时长（分钟） */
    val weekBars: StateFlow<List<WeekBar>> = allEvents.map { evs ->
        val today = startOfDay()
        (6 downTo 0).map { d ->
            val dayS = today - d * DAY_MS
            val mins = evs.filter { it.startMs in dayS until dayS + DAY_MS }
                .sumOf { it.durationMs / 60000 }.toInt()
            WeekBar(fmtWeekShort(dayS), mins)
        }
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())
}
