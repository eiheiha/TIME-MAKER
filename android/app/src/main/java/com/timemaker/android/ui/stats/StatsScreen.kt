package com.timemaker.android.ui.stats

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.timemaker.android.ui.components.DonutChart

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun StatsScreen() {
    val vm: StatsViewModel = viewModel()
    val slices by vm.todaySlices.collectAsStateWithLifecycle()
    val totalMin by vm.todayTotalMin.collectAsStateWithLifecycle()
    val week by vm.weekBars.collectAsStateWithLifecycle()
    val maxWeek = (week.maxOfOrNull { it.minutes } ?: 0).coerceAtLeast(1)

    Scaffold(
        topBar = { TopAppBar(title = { Text("统计") }) }
    ) { padding ->
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(padding).padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            item {
                OutlinedCard(Modifier.fillMaxWidth()) {
                    Column(
                        modifier = Modifier.fillMaxWidth().padding(16.dp),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Text("今日时长分布", style = MaterialTheme.typography.titleMedium)
                        Spacer(Modifier.height(12.dp))
                        Box(contentAlignment = Alignment.Center) {
                            DonutChart(slices, size = 180.dp, centerText = "${totalMin}分")
                            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                                Text("${totalMin}", style = MaterialTheme.typography.titleLarge)
                                Text("分钟", style = MaterialTheme.typography.labelSmall)
                            }
                        }
                        Spacer(Modifier.height(12.dp))
                        slices.forEach { s ->
                            Row(
                                Modifier.fillMaxWidth().padding(vertical = 3.dp),
                                verticalAlignment = Alignment.CenterVertically
                            ) {
                                Box(Modifier.size(12.dp).clip(RoundedCornerShape(3.dp)).background(s.color))
                                Spacer(Modifier.width(8.dp))
                                Text(s.label, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.weight(1f))
                                Text("${s.value.toInt()}分", style = MaterialTheme.typography.labelMedium)
                            }
                        }
                        if (slices.isEmpty()) {
                            Text("今天还没有记录～", color = Color.Gray)
                        }
                    }
                }
            }

            item { Text("近 7 天", style = MaterialTheme.typography.titleMedium) }

            items(week) { bar ->
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(bar.label, style = MaterialTheme.typography.labelSmall, modifier = Modifier.width(44.dp))
                    Box(
                        Modifier.height(18.dp).fillMaxWidth((bar.minutes.toFloat() / maxWeek).coerceIn(0.04f, 1f))
                            .clip(RoundedCornerShape(6.dp))
                            .background(MaterialTheme.colorScheme.primary)
                    )
                    Spacer(Modifier.width(8.dp))
                    Text("${bar.minutes}分", style = MaterialTheme.typography.labelSmall)
                }
            }
        }
    }
}
