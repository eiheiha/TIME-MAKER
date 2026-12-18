package com.timemaker.android.ui.day

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.ChevronLeft
import androidx.compose.material.icons.filled.ChevronRight
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.timemaker.android.data.model.Event
import com.timemaker.android.ui.components.DualDayTimeline
import com.timemaker.android.ui.components.RecordSheet
import com.timemaker.android.ui.event.EventEditDialog
import com.timemaker.android.ui.theme.Peach
import com.timemaker.android.ui.theme.colorFromHex
import com.timemaker.android.util.fmtDate
import com.timemaker.android.util.fmtDuration
import com.timemaker.android.util.fmtTime

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TimelineScreen() {
    val vm: TimelineViewModel = viewModel()
    val events by vm.events.collectAsStateWithLifecycle()
    val plans by vm.plans.collectAsStateWithLifecycle()
    val categories by vm.categories.collectAsStateWithLifecycle()
    val dayStart by vm.dayStart.collectAsStateWithLifecycle()
    val dayOffset by vm.dayOffset.collectAsStateWithLifecycle()
    val totalMs by vm.totalMs.collectAsStateWithLifecycle()

    var editing by remember { mutableStateOf<Event?>(null) }
    var showRecord by remember { mutableStateOf(false) }

    val catMap = remember(categories) { categories.associateBy { it.id } }
    val now = System.currentTimeMillis()

    // FAB 滚动隐藏/出现：离开顶部时隐藏，回到顶部时显示
    val listState = rememberLazyListState()
    val fabVisible by remember { derivedStateOf { !listState.canScrollBackward } }

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Column {
                        Text(fmtDate(dayStart), style = MaterialTheme.typography.titleMedium)
                        Text(
                            if (dayOffset == 0) "今天已记录 ${fmtDuration(totalMs)}" else "",
                            style = MaterialTheme.typography.labelSmall
                        )
                    }
                },
                navigationIcon = {
                    IconButton(onClick = { vm.shiftDay(-1) }) { Icon(Icons.Filled.ChevronLeft, "前一天") }
                },
                actions = {
                    IconButton(onClick = { vm.shiftDay(1) }) { Icon(Icons.Filled.ChevronRight, "后一天") }
                }
            )
        },
        floatingActionButton = {
            AnimatedVisibility(visible = fabVisible) {
                FloatingActionButton(onClick = { showRecord = true }) {
                    Icon(Icons.Filled.Add, "记一笔")
                }
            }
        }
    ) { padding ->
        LazyColumn(
            state = listState,
            modifier = Modifier.fillMaxSize().padding(padding).padding(horizontal = 12.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            item { Spacer(Modifier.height(4.dp)) }
            item {
                val done = plans.count { it.done }
                val total = plans.size
                val recorded = events.sumOf { it.durationMs }
                OutlinedCard(Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text("今天计划 $total 段，已完成 $done 段", style = MaterialTheme.typography.bodyMedium, fontWeight = FontWeight.SemiBold)
                        Text("已记录 ${fmtDuration(recorded)}", style = MaterialTheme.typography.labelSmall, color = Color.Gray, modifier = Modifier.padding(top = 2.dp))
                        if (plans.isEmpty()) {
                            Text("还没有计划，去「计划」页让团团生成 →", style = MaterialTheme.typography.bodySmall, color = Peach, modifier = Modifier.padding(top = 6.dp))
                        }
                    }
                }
            }
            item {
                DualDayTimeline(
                    plans = plans,
                    events = events,
                    categories = categories,
                    modifier = Modifier.fillMaxWidth()
                )
            }
            item { Spacer(Modifier.height(8.dp)) }
        }
    }

    if (editing != null) {
        EventEditDialog(
            event = editing,
            categories = categories,
            onDismiss = { editing = null },
            onSave = { vm.saveEvent(it); editing = null },
            onDelete = { vm.deleteEvent(it); editing = null }
        )
    }
    if (showRecord) {
        RecordSheet(
            categories = categories,
            onSave = { vm.saveEvent(it); showRecord = false },
            onDismiss = { showRecord = false }
        )
    }
}

@Composable
private fun ColHeader(title: String, tint: Color, sub: String) {
    Column(Modifier.fillMaxWidth().padding(bottom = 2.dp)) {
        Text(title, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold, color = tint)
        Text(sub, style = MaterialTheme.typography.labelSmall, color = Color.Gray)
    }
}

@Composable
private fun EmptyHint(text: String) {
    Box(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(12.dp))
            .background(MaterialTheme.colorScheme.surfaceVariant).padding(12.dp)
    ) { Text(text, style = MaterialTheme.typography.bodySmall, color = Color.Gray) }
}

@Composable
private fun Tag(text: String, fg: Color, bg: Color) {
    Spacer(Modifier.height(4.dp))
    Box(
        Modifier.clip(RoundedCornerShape(8.dp)).background(bg).padding(horizontal = 8.dp, vertical = 2.dp)
    ) { Text(text, style = MaterialTheme.typography.labelSmall, color = fg) }
}
