package com.timemaker.android.ui.plan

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
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Bolt
import androidx.compose.material.icons.filled.Send
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import com.timemaker.android.ui.components.RecordSheet
import com.timemaker.android.ui.theme.Peach
import com.timemaker.android.ui.theme.colorFromHex

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PlanScreen() {
    val vm: PlanViewModel = viewModel()
    val context = LocalContext.current
    val subjects = ExamPlan.subjects
    val plans by vm.plans.collectAsStateWithLifecycle()
    val categories by vm.categories.collectAsStateWithLifecycle()
    val lastAdjust by vm.lastAdjust.collectAsStateWithLifecycle()

    var showRecord by remember { mutableStateOf(false) }
    var aiText by remember { mutableStateOf("") }
    var burstText by remember { mutableStateOf("") }

    // 导入计划：选脚本生成的 .json
    val importLauncher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        uri ?: return@rememberLauncherForActivityResult
        try {
            context.contentResolver.openInputStream(uri)?.use { ins ->
                val text = ins.bufferedReader().readText()
                vm.importPlans(text)
            }
        } catch (e: Exception) {
            vm.clearAdjust()
        }
    }
    var editingIdx by remember { mutableStateOf<Int?>(null) }
    var editName by remember { mutableStateOf("") }
    var editTeacher by remember { mutableStateOf("") }
    var editMeta by remember { mutableStateOf("") }
    var editQuota by remember { mutableStateOf("") }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("计划") },
                actions = {
                    TextButton(onClick = { importLauncher.launch(arrayOf("application/json", "text/plain")) }) {
                        Text("导入计划", color = Peach, fontWeight = FontWeight.SemiBold)
                    }
                }
            )
        },
        floatingActionButton = {
            FloatingActionButton(onClick = { showRecord = true }) {
                Icon(Icons.Filled.Add, "记一笔")
            }
        }
    ) { padding ->
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(padding).padding(horizontal = 16.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            item {
                Spacer(Modifier.height(4.dp))
                // 团团欢迎
                Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.padding(vertical = 4.dp)) {
                    Box(
                        Modifier.size(34.dp).clip(CircleShape).background(Peach),
                        contentAlignment = Alignment.Center
                    ) { Text("团", color = Color.White, fontWeight = FontWeight.Bold) }
                    Column(Modifier.padding(start = 10.dp)) {
                        Text("团团", style = MaterialTheme.typography.titleMedium)
                        Text("你的备考搭子", style = MaterialTheme.typography.labelSmall, color = Color.Gray)
                    }
                }
                OutlinedCard(Modifier.fillMaxWidth()) {
                    Text(
                        "你说「我要考公」，我按 6 科做好了参考方案。今天排了 6 段，已完成 ${plans.count { it.done }} 段～",
                        modifier = Modifier.padding(12.dp),
                        style = MaterialTheme.typography.bodyMedium
                    )
                }
            }

            // 跟 AI 一句话
            item {
                Row(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp))
                        .background(MaterialTheme.colorScheme.surfaceVariant).padding(8.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    BasicTextField(
                        value = aiText,
                        onValueChange = { aiText = it },
                        modifier = Modifier.weight(1f).padding(horizontal = 8.dp),
                        singleLine = true,
                        decorationBox = { inner ->
                            if (aiText.isEmpty()) Text("跟 AI 说一句话，生成 / 调整计划", color = Color.Gray)
                            inner()
                        }
                    )
                    IconButton(onClick = {
                        if (aiText.isNotBlank()) { vm.handleAiCommand(aiText); aiText = "" }
                    }) {
                        Icon(Icons.Filled.Send, "发送")
                    }
                }
            }

            // 参考方案
            item { Text("考公 6 科参考方案", style = MaterialTheme.typography.titleSmall, modifier = Modifier.padding(top = 4.dp)) }
            itemsIndexed(subjects, key = { _, s -> s.name }) { idx, s ->
                OutlinedCard(
                    Modifier.fillMaxWidth().clickable {
                        editingIdx = idx
                        editName = s.name
                        editTeacher = s.teacher
                        editMeta = s.meta
                        editQuota = s.quota
                    }
                ) {
                    Column(Modifier.padding(12.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(s.name, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
                            Spacer(Modifier.width(8.dp))
                            Box(
                                Modifier.clip(RoundedCornerShape(8.dp)).background(Peach.copy(alpha = 0.18f)).padding(horizontal = 8.dp, vertical = 2.dp)
                            ) { Text(s.teacher, style = MaterialTheme.typography.labelSmall, color = Peach, maxLines = 1, overflow = TextOverflow.Ellipsis) }
                        }
                        Text(s.meta, style = MaterialTheme.typography.bodySmall, color = Color.Gray, modifier = Modifier.padding(top = 4.dp))
                        Text(s.quota, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.tertiary, modifier = Modifier.padding(top = 2.dp))
                    }
                }
            }

            // 生成今日计划
            item {
                Box(
                    Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(Peach)
                        .clickable { vm.generateToday() }.padding(12.dp),
                    contentAlignment = Alignment.Center
                ) { Text("依据此方案，团团自动生成今日计划 →", color = Color.White, fontWeight = FontWeight.SemiBold) }
            }

            // 突发：说具体时间 + 事情
            item {
                OutlinedCard(Modifier.fillMaxWidth()) {
                    Row(
                        Modifier.fillMaxWidth().padding(12.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Icon(Icons.Filled.Bolt, "突发", tint = Peach, modifier = Modifier.padding(end = 8.dp))
                        Column(Modifier.weight(1f)) {
                            Text("今日有突发？说具体时间 + 事情", style = MaterialTheme.typography.bodyMedium, fontWeight = FontWeight.SemiBold)
                            BasicTextField(
                                value = burstText,
                                onValueChange = { burstText = it },
                                modifier = Modifier.fillMaxWidth().padding(top = 4.dp),
                                singleLine = true,
                                decorationBox = { inner ->
                                    if (burstText.isEmpty()) Text("例：下午3点去医院挂号，占用1小时", color = Color.Gray, style = MaterialTheme.typography.labelSmall)
                                    inner()
                                }
                            )
                        }
                        IconButton(onClick = {
                            if (burstText.isNotBlank()) { vm.burstPlan(burstText); burstText = "" }
                        }) {
                            Icon(Icons.Filled.Send, "发送")
                        }
                    }
                }
            }

            // 突发已生效提示
            if (lastAdjust != null) {
                item {
                    OutlinedCard(Modifier.fillMaxWidth()) {
                        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
                            Icon(Icons.Filled.Bolt, "已调整", tint = Peach)
                            Text(lastAdjust ?: "", Modifier.padding(start = 8.dp).weight(1f))
                            Text("知道了", color = Peach, modifier = Modifier.clickable { vm.clearAdjust() })
                        }
                    }
                }
            }

            item { Spacer(Modifier.height(8.dp)) }
        }
    }

    if (showRecord) {
        RecordSheet(
            categories = categories,
            onSave = { vm.saveEvent(it); showRecord = false },
            onDismiss = { showRecord = false }
        )
    }

    val idx = editingIdx
    if (idx != null) {
        AlertDialog(
            onDismissRequest = { editingIdx = null },
            title = { Text("编辑参考方案") },
            text = {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(value = editName, onValueChange = { editName = it }, label = { Text("科目") }, singleLine = true)
                    OutlinedTextField(value = editTeacher, onValueChange = { editTeacher = it }, label = { Text("老师") }, singleLine = true)
                    OutlinedTextField(value = editMeta, onValueChange = { editMeta = it }, label = { Text("内容") }, singleLine = true)
                    OutlinedTextField(value = editQuota, onValueChange = { editQuota = it }, label = { Text("今日配额") }, singleLine = true)
                }
            },
            confirmButton = {
                TextButton(onClick = {
                    vm.updateSubject(idx, SubjectPlan(editName, editTeacher, editMeta, editQuota))
                    editingIdx = null
                }) { Text("保存") }
            },
            dismissButton = {
                TextButton(onClick = { editingIdx = null }) { Text("取消") }
            }
        )
    }
}
