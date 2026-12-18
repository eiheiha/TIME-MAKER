package com.timemaker.android.ui.chain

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
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.IconButton
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavHostController
import com.timemaker.android.data.model.Category
import kotlinx.coroutines.delay

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ChainScreen(nav: NavHostController? = null) {
    val vm: ChainViewModel = viewModel()
    val chains by vm.chains.collectAsState()
    val categories by vm.categories.collectAsState()
    val selected by vm.selectedChain.collectAsState()
    val selSteps by vm.selectedSteps.collectAsState()
    val running by vm.running.collectAsState()

    var showCreate by remember { mutableStateOf(false) }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("行为链") },
                actions = {
                    if (chains.isEmpty()) {
                        TextButton(onClick = { vm.loadExamples() }) { Text("加载示例") }
                    }
                }
            )
        },
        floatingActionButton = {
            if (running == null) {
                FloatingActionButton(onClick = { showCreate = true }) { Text("＋") }
            }
        }
    ) { padding ->
        Box(Modifier.fillMaxSize().padding(padding)) {
            when {
                running != null -> RunningView(running!!, categories, vm)
                chains.isEmpty() -> EmptyChains(
                    onLoad = { vm.loadExamples() },
                    onCreate = { showCreate = true }
                )
                else -> LazyColumn(
                    contentPadding = androidx.compose.foundation.layout.PaddingValues(16.dp),
                    verticalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    items(chains) { chain ->
                        ChainCard(
                            chain = chain,
                            categories = categories,
                            isSelected = selected?.id == chain.id,
                            steps = if (selected?.id == chain.id) selSteps else emptyList(),
                            onExpand = { vm.selectChain(chain) },
                            onCollapse = { vm.clearSelection() },
                            onStart = { vm.startChain(chain, selSteps) },
                            onDelete = { vm.deleteChain(chain) }
                        )
                    }
                }
            }
        }
    }

    if (showCreate) {
        CreateChainDialog(
            categories = categories,
            onDismiss = { showCreate = false }
        ) { name, steps ->
            vm.createChain(name, steps)
            showCreate = false
        }
    }
}

@Composable
fun ChainCard(
    chain: com.timemaker.android.data.model.BehaviorChain,
    categories: List<Category>,
    isSelected: Boolean,
    steps: List<com.timemaker.android.data.model.ChainStep>,
    onExpand: () -> Unit,
    onCollapse: () -> Unit,
    onStart: () -> Unit,
    onDelete: () -> Unit
) {
    OutlinedCard(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(chain.name, style = androidx.compose.material3.MaterialTheme.typography.titleMedium, modifier = Modifier.weight(1f))
                TextButton(onClick = if (isSelected) onCollapse else onExpand) {
                    Text(if (isSelected) "收起" else "展开")
                }
            }
            if (isSelected) {
                Spacer(Modifier.height(8.dp))
                if (steps.isEmpty()) {
                    Text("（暂无步骤）", style = androidx.compose.material3.MaterialTheme.typography.labelSmall)
                }
                steps.forEachIndexed { i, s ->
                    val cat = categories.firstOrNull { it.id == s.categoryId }
                    Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.padding(vertical = 4.dp)) {
                        Box(Modifier.size(10.dp).background(hexToColor(cat?.colorHex ?: "#FFB0A08F"), CircleShape))
                        Spacer(Modifier.width(8.dp))
                        Text("${i + 1}. ${s.label} · ${s.estimatedMin}min", style = androidx.compose.material3.MaterialTheme.typography.bodyMedium)
                    }
                }
                Spacer(Modifier.height(10.dp))
                Row {
                    Button(onClick = onStart, modifier = Modifier.weight(1f)) { Text("▶ 启动计时") }
                    Spacer(Modifier.width(8.dp))
                    OutlinedButton(onClick = onDelete) { Text("删除") }
                }
            } else {
                Text("点开查看步骤", style = androidx.compose.material3.MaterialTheme.typography.labelSmall)
            }
        }
    }
}

@Composable
fun RunningView(running: RunningUi, categories: List<Category>, vm: ChainViewModel) {
    val step = running.steps.getOrNull(running.index) ?: return
    val cat = categories.firstOrNull { it.id == step.categoryId }
    var elapsed by remember { mutableLongStateOf(0L) }
    LaunchedEffect(running.stepStartMs) {
        while (true) {
            delay(1000)
            elapsed = System.currentTimeMillis() - running.stepStartMs
        }
    }
    val isLast = running.index == running.steps.size - 1
    Column(
        Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text(running.chain.name, style = androidx.compose.material3.MaterialTheme.typography.titleLarge)
        Text("第 ${running.index + 1} / ${running.steps.size} 步", style = androidx.compose.material3.MaterialTheme.typography.labelMedium)
        Spacer(Modifier.height(20.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(14.dp).background(hexToColor(cat?.colorHex ?: "#FFB0A08F"), CircleShape))
            Spacer(Modifier.width(10.dp))
            Text(step.label, style = androidx.compose.material3.MaterialTheme.typography.headlineSmall)
        }
        Spacer(Modifier.height(6.dp))
        Text("预计 ${step.estimatedMin} 分钟", style = androidx.compose.material3.MaterialTheme.typography.bodyMedium)
        Text(formatElapsed(elapsed), style = androidx.compose.material3.MaterialTheme.typography.headlineMedium, fontSize = 40.sp)
        Spacer(Modifier.height(28.dp))
        Button(onClick = { vm.completeCurrent() }, modifier = Modifier.fillMaxWidth()) {
            Text(if (isLast) "完成并结束" else "完成这一步 →")
        }
        Spacer(Modifier.height(10.dp))
        OutlinedButton(onClick = { vm.stopChain() }, modifier = Modifier.fillMaxWidth()) {
            Text("放弃")
        }
    }
}

@Composable
fun EmptyChains(onLoad: () -> Unit, onCreate: () -> Unit) {
    Column(
        Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("还没有行为链", style = androidx.compose.material3.MaterialTheme.typography.titleMedium)
        Text(
            "把固定节奏存成链，一键启动自动计时（番茄钟 / 工作日节奏），省去一步步手调时间。",
            style = androidx.compose.material3.MaterialTheme.typography.bodyMedium
        )
        Spacer(Modifier.height(16.dp))
        Button(onClick = onLoad) { Text("加载示例链") }
        Spacer(Modifier.height(8.dp))
        OutlinedButton(onClick = onCreate) { Text("自己新建") }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun CreateChainDialog(
    categories: List<Category>,
    onDismiss: () -> Unit,
    onSave: (String, List<StepInput>) -> Unit
) {
    var name by remember { mutableStateOf("") }
    var steps by remember { mutableStateOf(listOf(StepDraft(categories.firstOrNull()?.id ?: 0, "", 25))) }

    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = {
            TextButton(onClick = {
                val valid = steps.filter { it.label.isNotBlank() }
                if (name.isNotBlank() && valid.isNotEmpty()) {
                    onSave(name, valid.map { StepInput(it.categoryId, it.label, it.minutes) })
                }
            }) { Text("保存") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } },
        title = { Text("新建行为链") },
        text = {
            LazyColumn(Modifier.fillMaxWidth().heightIn(max = 420.dp)) {
                item {
                    OutlinedTextField(
                        value = name, onValueChange = { name = it },
                        label = { Text("链名称") }, singleLine = true, modifier = Modifier.fillMaxWidth()
                    )
                }
                item { Spacer(Modifier.height(8.dp)) }
                items(steps.size) { i ->
                    StepEditor(
                        draft = steps[i],
                        categories = categories,
                        onCategory = { id -> steps = steps.toMutableList().also { it[i] = it[i].copy(categoryId = id) } },
                        onLabel = { label -> steps = steps.toMutableList().also { it[i] = it[i].copy(label = label) } },
                        onMin = { min -> steps = steps.toMutableList().also { it[i] = it[i].copy(minutes = min) } },
                        onRemove = { if (steps.size > 1) steps = steps.toMutableList().also { it.removeAt(i) } }
                    )
                    Spacer(Modifier.height(8.dp))
                }
                item {
                    TextButton(onClick = { steps = steps + StepDraft(categories.firstOrNull()?.id ?: 0, "", 25) }) {
                        Text("＋ 添加步骤")
                    }
                }
            }
        }
    )
}

data class StepDraft(val categoryId: Long, val label: String, val minutes: Int)

@Composable
fun StepEditor(
    draft: StepDraft,
    categories: List<Category>,
    onCategory: (Long) -> Unit,
    onLabel: (String) -> Unit,
    onMin: (Int) -> Unit,
    onRemove: () -> Unit
) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(10.dp)) {
            OutlinedTextField(
                value = draft.label, onValueChange = onLabel,
                label = { Text("步骤名（如 专注）") }, singleLine = true, modifier = Modifier.fillMaxWidth()
            )
            Spacer(Modifier.height(6.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                CategoryPicker(categories, draft.categoryId, onCategory)
                Spacer(Modifier.width(8.dp))
                OutlinedTextField(
                    value = draft.minutes.toString(),
                    onValueChange = { v -> onMin(v.toIntOrNull() ?: 0) },
                    label = { Text("分钟") }, singleLine = true,
                    modifier = Modifier.width(90.dp),
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number)
                )
                Spacer(Modifier.width(8.dp))
                IconButton(onClick = onRemove) { Text("🗑") }
            }
        }
    }
}

@Composable
fun CategoryPicker(categories: List<Category>, selectedId: Long, onSelect: (Long) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    val sel = categories.firstOrNull { it.id == selectedId }
    Box {
        OutlinedButton(onClick = { expanded = true }) { Text(sel?.name ?: "分类") }
        DropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
            categories.forEach { c ->
                DropdownMenuItem(text = { Text(c.name) }, onClick = { onSelect(c.id); expanded = false })
            }
        }
    }
}

fun hexToColor(hex: String): Color = try {
    Color(hex.removePrefix("#").toLong(16))
} catch (_: Exception) {
    Color(0xFFB0A08F)
}

fun formatElapsed(ms: Long): String {
    val s = (ms / 1000).toInt().coerceAtLeast(0)
    val m = s / 60
    val r = s % 60
    return "%02d:%02d".format(m, r)
}
