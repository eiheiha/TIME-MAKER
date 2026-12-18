package com.timemaker.android.ui.event

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExposedDropdownMenuBox
import androidx.compose.material3.ExposedDropdownMenuDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TimePicker
import androidx.compose.material3.rememberTimePickerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.Event
import com.timemaker.android.util.fmtTime
import java.util.Calendar

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
fun EventEditDialog(
    event: Event?,
    categories: List<Category>,
    onDismiss: () -> Unit,
    onSave: (Event) -> Unit,
    onDelete: (Event) -> Unit
) {
    var title by remember { mutableStateOf(event?.title ?: "") }
    var catId by remember { mutableStateOf(event?.categoryId ?: categories.firstOrNull()?.id ?: 0) }
    var startMs by remember { mutableStateOf(event?.startMs ?: System.currentTimeMillis()) }
    var endMs by remember { mutableStateOf(event?.endMs ?: System.currentTimeMillis() + 30 * 60_000) }
    var tags by remember { mutableStateOf(event?.tags ?: "") }
    var note by remember { mutableStateOf(event?.note ?: "") }

    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = {
            TextButton(onClick = {
                val name = categories.find { it.id == catId }?.name ?: title
                onSave(
                    Event(
                        id = event?.id ?: 0,
                        categoryId = catId,
                        title = title.ifBlank { name },
                        startMs = startMs,
                        endMs = endMs,
                        note = note,
                        tags = tags
                    )
                )
            }) { Text("保存") }
        },
        dismissButton = {
            if (event != null) {
                TextButton(onClick = { onDelete(event) }) { Text("删除") }
            } else {
                TextButton(onClick = onDismiss) { Text("取消") }
            }
        },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedTextField(
                    value = title, onValueChange = { title = it },
                    label = { Text("内容") }, singleLine = true,
                    modifier = Modifier.fillMaxWidth()
                )
                CategoryDropdown(catId, categories) { catId = it }
                TimeField("开始", startMs) { startMs = it; if (endMs < it) endMs = it + 30 * 60_000 }
                TimeField("结束", endMs) { endMs = it }
                OutlinedTextField(
                    value = tags, onValueChange = { tags = it },
                    label = { Text("标签（逗号分隔）") }, singleLine = true,
                    modifier = Modifier.fillMaxWidth()
                )
                OutlinedTextField(
                    value = note, onValueChange = { note = it },
                    label = { Text("备注") },
                    modifier = Modifier.fillMaxWidth().padding(bottom = 4.dp)
                )
            }
        }
    )
}

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
private fun CategoryDropdown(selectedId: Long, categories: List<Category>, onSelect: (Long) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    ExposedDropdownMenuBox(expanded = expanded, onExpandedChange = { expanded = !expanded }) {
        OutlinedTextField(
            readOnly = true,
            value = categories.find { it.id == selectedId }?.name ?: "未分类",
            onValueChange = {},
            label = { Text("分类") },
            trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded) },
            modifier = Modifier.menuAnchor().fillMaxWidth()
        )
        ExposedDropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
            categories.forEach { cat ->
                DropdownMenuItem(
                    text = { Text(cat.name) },
                    onClick = { onSelect(cat.id); expanded = false }
                )
            }
        }
    }
}

@Composable
private fun TimeField(label: String, ts: Long, onPick: (Long) -> Unit) {
    var show by remember { mutableStateOf(false) }
    OutlinedButton(onClick = { show = true }, modifier = Modifier.fillMaxWidth()) {
        Text("$label　${fmtTime(ts)}")
    }
    if (show) {
        TimePickerDialog(initial = ts, onPick = { onPick(it); show = false }, onDismiss = { show = false })
    }
}

@OptIn(androidx.compose.material3.ExperimentalMaterial3Api::class)
@Composable
private fun TimePickerDialog(initial: Long, onPick: (Long) -> Unit, onDismiss: () -> Unit) {
    val cal = Calendar.getInstance().apply { timeInMillis = initial }
    val state = rememberTimePickerState(
        initialHour = cal.get(Calendar.HOUR_OF_DAY),
        initialMinute = cal.get(Calendar.MINUTE),
        is24Hour = true
    )
    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = {
            TextButton(onClick = {
                val d = Calendar.getInstance().apply {
                    timeInMillis = initial
                    set(Calendar.HOUR_OF_DAY, state.hour)
                    set(Calendar.MINUTE, state.minute)
                    set(Calendar.SECOND, 0)
                    set(Calendar.MILLISECOND, 0)
                }
                onPick(d.timeInMillis)
            }) { Text("确定") }
        },
        dismissButton = { TextButton(onDismiss) { Text("取消") } },
        text = { TimePicker(state) }
    )
}
