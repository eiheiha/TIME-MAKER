package com.timemaker.android.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Send
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import com.timemaker.android.ai.parseQuick
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.Event
import com.timemaker.android.ui.theme.colorFromHex
import java.util.Calendar

private fun parseHm(s: String): Pair<Int, Int>? {
    val m = Regex("""(\d{1,2}):(\d{2})""").find(s) ?: return null
    return m.groupValues[1].toInt() to m.groupValues[2].toInt()
}

private fun atToday(h: Int, m: Int): Long {
    val c = Calendar.getInstance()
    c.set(Calendar.HOUR_OF_DAY, h); c.set(Calendar.MINUTE, m); c.set(Calendar.SECOND, 0); c.set(Calendar.MILLISECOND, 0)
    return c.timeInMillis
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun RecordSheet(
    categories: List<Category>,
    onSave: (Event) -> Unit,
    onDismiss: () -> Unit
) {
    var quick by remember { mutableStateOf("") }
    var title by remember { mutableStateOf("") }
    var startH by remember { mutableStateOf(14) }
    var startM by remember { mutableStateOf(0) }
    var endH by remember { mutableStateOf(15) }
    var endM by remember { mutableStateOf(30) }
    var note by remember { mutableStateOf("") }
    var selectedCat by remember { mutableStateOf(categories.firstOrNull()?.id ?: 0L) }

    fun applyTime(ms: Long, isStart: Boolean) {
        val c = java.util.Calendar.getInstance().apply { timeInMillis = ms }
        val h = c.get(java.util.Calendar.HOUR_OF_DAY)
        val m = c.get(java.util.Calendar.MINUTE)
        if (isStart) { startH = h; startM = m } else { endH = h; endM = m }
    }

    ModalBottomSheet(onDismissRequest = onDismiss) {
        Column(
            Modifier.fillMaxWidth().padding(16.dp).padding(bottom = 16.dp)
        ) {
            Box(
                Modifier.width(38.dp).height(4.dp).clip(RoundedCornerShape(2.dp))
                    .background(MaterialTheme.colorScheme.outline).align(Alignment.CenterHorizontally)
            )
            Text("记一笔", style = MaterialTheme.typography.titleLarge, modifier = Modifier.padding(vertical = 10.dp))

            // 团团一句话解析
            Row(
                Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp))
                    .background(MaterialTheme.colorScheme.surfaceVariant).padding(8.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                BasicTextField(
                    value = quick,
                    onValueChange = { quick = it },
                    modifier = Modifier.weight(1f).padding(horizontal = 8.dp),
                    singleLine = true,
                    decorationBox = { inner ->
                        if (quick.isEmpty()) Text("说一句就记，如：刚背了30分钟单词", color = Color.Gray)
                        inner()
                    }
                )
                IconButton(onClick = {
                    if (quick.isNotBlank()) {
                        val p = parseQuick(quick)
                        title = p.title
                        note = p.tags.joinToString(" ")
                        selectedCat = categories.firstOrNull { it.name == p.categoryHint }?.id ?: selectedCat
                        if (p.startMs > 0) applyTime(p.startMs, true)
                        if (p.endMs > p.startMs) applyTime(p.endMs, false)
                        else if (p.durationMin > 0 && p.startMs > 0) applyTime(p.startMs + p.durationMin * 60_000L, false)
                    }
                }) {
                    Icon(Icons.Filled.Send, "解析")
                }
            }

            // 滚轮时间选择
            Row(Modifier.fillMaxWidth().padding(top = 10.dp), horizontalArrangement = Arrangement.SpaceEvenly) {
                Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("开始", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.outline)
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        WheelPicker(count = 24, selected = startH, onSelected = { startH = it }, modifier = Modifier.width(60.dp)) { String.format("%02d", it) }
                        Text(":", style = MaterialTheme.typography.titleLarge, modifier = Modifier.padding(horizontal = 4.dp))
                        WheelPicker(count = 60, selected = startM, onSelected = { startM = it }, modifier = Modifier.width(60.dp)) { String.format("%02d", it) }
                    }
                }
                Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("结束", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.outline)
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        WheelPicker(count = 24, selected = endH, onSelected = { endH = it }, modifier = Modifier.width(60.dp)) { String.format("%02d", it) }
                        Text(":", style = MaterialTheme.typography.titleLarge, modifier = Modifier.padding(horizontal = 4.dp))
                        WheelPicker(count = 60, selected = endM, onSelected = { endM = it }, modifier = Modifier.width(60.dp)) { String.format("%02d", it) }
                    }
                }
            }

            LazyRow(Modifier.fillMaxWidth().padding(vertical = 10.dp), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                items(categories, key = { it.id }) { cat ->
                    val sel = cat.id == selectedCat
                    Box(
                        Modifier.clip(RoundedCornerShape(10.dp))
                            .background(if (sel) colorFromHex(cat.colorHex) else MaterialTheme.colorScheme.surfaceVariant)
                            .clickable { selectedCat = cat.id }
                            .padding(horizontal = 12.dp, vertical = 6.dp)
                    ) {
                        Text(
                            cat.name,
                            color = if (sel) Color.White else MaterialTheme.colorScheme.onSurface,
                            style = MaterialTheme.typography.labelMedium,
                            maxLines = 1, overflow = TextOverflow.Ellipsis
                        )
                    }
                }
            }

            OutlinedTextField(
                value = note, onValueChange = { note = it },
                label = { Text("备注（可选）") }, modifier = Modifier.fillMaxWidth(),
                minLines = 2, maxLines = 3
            )

            TextButton(
                onClick = {
                    val s = atToday(startH, startM)
                    var e = atToday(endH, endM)
                    if (e <= s) e += 24 * 60 * 60_000L
                    val finalTitle = title.ifBlank { categories.firstOrNull { it.id == selectedCat }?.name ?: "未命名" }
                    onSave(
                        Event(
                            id = 0, categoryId = selectedCat, title = finalTitle,
                            startMs = s, endMs = e, note = note
                        )
                    )
                },
                modifier = Modifier.fillMaxWidth().padding(top = 12.dp)
            ) {
                Text("保存到今天", style = MaterialTheme.typography.titleMedium)
            }
        }
    }
}
