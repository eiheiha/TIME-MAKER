package com.timemaker.android.ui.memo

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.SnackbarResult
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import kotlinx.coroutines.launch
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.timemaker.android.ui.theme.Peach
import com.timemaker.android.util.fmtTime

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MemoScreen() {
    val vm: MemoViewModel = viewModel()
    val memos by vm.memos.collectAsStateWithLifecycle()
    val unfinished by vm.unfinished.collectAsStateWithLifecycle()

    var showAdd by remember { mutableStateOf(false) }
    var title by remember { mutableStateOf("") }
    var content by remember { mutableStateOf("") }
    var level by remember { mutableStateOf("normal") }

    val snack = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()
    val lastDeleted by vm.lastDeleted.collectAsStateWithLifecycle()

    LaunchedEffect(lastDeleted) {
        if (lastDeleted != null) {
            val result = snack.showSnackbar(
                message = "已删除「${lastDeleted?.title}」",
                actionLabel = "撤销",
                withDismissAction = true
            )
            if (result == SnackbarResult.ActionPerformed) {
                vm.undoDelete()
            } else {
                vm.clearDeleted()
            }
        }
    }

    Scaffold(
        topBar = { TopAppBar(title = { Text("备忘") }) },
        snackbarHost = { SnackbarHost(snack) },
        floatingActionButton = {
            FloatingActionButton(onClick = { showAdd = true }) { Icon(Icons.Filled.Add, "加备忘") }
        }
    ) { padding ->
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(padding).padding(horizontal = 16.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            // 未完成提醒
            if (unfinished.isNotEmpty()) {
                item {
                    Spacer(Modifier.height(4.dp))
                    Text("团团盯着你没做完的事", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
                }
                items(unfinished, key = { it.id }) { p ->
                    val interrupted = p.source == "adj"
                    OutlinedCard(
                        Modifier.fillMaxWidth(),
                        colors = androidx.compose.material3.CardDefaults.outlinedCardColors(
                            containerColor = if (interrupted) Color(0xFFFFF1E3) else Color(0xFFFDEAE6)
                        )
                    ) {
                        Column(Modifier.padding(12.dp)) {
                            Row(verticalAlignment = Alignment.CenterVertically) {
                                Icon(Icons.Filled.Warning, "提醒",
                                    tint = if (interrupted) Color(0xFFC87F33) else Color(0xFFE5705B))
                                Text(p.title, Modifier.padding(start = 8.dp).weight(1f),
                                    style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold,
                                    maxLines = 1, overflow = TextOverflow.Ellipsis)
                                val lab = if (interrupted) "中断" else "未达成"
                                val lc = if (interrupted) Color(0xFFC87F33) else Color(0xFFE5705B)
                                Box(Modifier.clip(RoundedCornerShape(8.dp)).background(lc.copy(alpha = 0.14f)).padding(horizontal = 8.dp, vertical = 2.dp)) {
                                    Text(lab, style = MaterialTheme.typography.labelSmall, color = lc)
                                }
                            }
                            Text("计划 ${fmtTime(p.planStartMs)}–${fmtTime(p.planEndMs)} 未完成",
                                style = MaterialTheme.typography.labelSmall, color = Color.Gray, modifier = Modifier.padding(top = 4.dp))
                            Text("问题：${if (interrupted) "被突发占用，没按计划走" else "原计划没完成，可能拖延或打断"}",
                                style = MaterialTheme.typography.bodySmall, modifier = Modifier.padding(top = 6.dp))
                            Text("调整建议：${vm.adviceFor(p)}",
                                style = MaterialTheme.typography.bodySmall, color = Peach, modifier = Modifier.padding(top = 2.dp))
                        }
                    }
                }
            }

            item {
                Spacer(Modifier.height(8.dp))
                Text("我的备忘", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
            }

            if (memos.isEmpty()) {
                item { Text("还没有备忘，点右下角 + 加一条", style = MaterialTheme.typography.bodySmall, color = Color.Gray) }
            }
            items(memos, key = { it.id }) { m ->
                val lc = when (m.level) {
                    "urgent" -> Color(0xFFE5705B)
                    "warn" -> Color(0xFFC87F33)
                    else -> Color(0xFF9DBF9E)
                }
                OutlinedCard(
                    Modifier.fillMaxWidth(),
                    colors = androidx.compose.material3.CardDefaults.outlinedCardColors(
                        containerColor = if (m.level == "normal") MaterialTheme.colorScheme.surface else lc.copy(alpha = 0.10f)
                    )
                ) {
                    Row(Modifier.padding(12.dp), verticalAlignment = Alignment.Top) {
                        Column(Modifier.weight(1f)) {
                            if (m.level != "normal") {
                                Box(Modifier.clip(RoundedCornerShape(8.dp)).background(lc.copy(alpha = 0.14f)).padding(horizontal = 8.dp, vertical = 2.dp)) {
                                    Text(m.level, style = MaterialTheme.typography.labelSmall, color = lc)
                                }
                                Spacer(Modifier.height(4.dp))
                            }
                            Text(m.title, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.SemiBold)
                            if (m.content.isNotBlank()) Text(m.content, style = MaterialTheme.typography.bodySmall, color = Color.Gray, modifier = Modifier.padding(top = 4.dp))
                        }
                        IconButton(onClick = { vm.deleteMemo(m) }) { Icon(Icons.Filled.Delete, "删除", tint = Color.Gray) }
                    }
                }
            }
            item { Spacer(Modifier.height(8.dp)) }
        }
    }

    if (showAdd) {
        AlertDialog(
            onDismissRequest = { showAdd = false },
            confirmButton = {
                TextButton(onClick = {
                    if (title.isNotBlank()) { vm.addMemo(title, content, level); showAdd = false; title = ""; content = ""; level = "normal" }
                }) { Text("保存") }
            },
            dismissButton = { TextButton(onClick = { showAdd = false }) { Text("取消") } },
            title = { Text("加一条备忘") },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(title, { title = it }, label = { Text("标题") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                    OutlinedTextField(content, { content = it }, label = { Text("内容（可选）") }, modifier = Modifier.fillMaxWidth(), minLines = 3, maxLines = 4)
                    Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                        LevelChip("normal", "普通", level, Color(0xFF9DBF9E)) { level = "normal" }
                        LevelChip("warn", "提醒", level, Color(0xFFC87F33)) { level = "warn" }
                        LevelChip("urgent", "紧急", level, Color(0xFFE5705B)) { level = "urgent" }
                    }
                }
            }
        )
    }
}

@Composable
private fun LevelChip(value: String, label: String, current: String, tint: Color, onClick: () -> Unit) {
    val sel = current == value
    Box(
        Modifier.clip(RoundedCornerShape(10.dp)).background(if (sel) tint else MaterialTheme.colorScheme.surfaceVariant)
            .clickable { onClick() }.padding(horizontal = 12.dp, vertical = 6.dp)
    ) { Text(label, color = if (sel) Color.White else MaterialTheme.colorScheme.onSurface, style = MaterialTheme.typography.labelMedium) }
}
