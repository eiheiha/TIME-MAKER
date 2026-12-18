package com.timemaker.android.ui.me

import android.app.Application
import android.widget.Toast
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedCard
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.NavHostController
import com.timemaker.android.data.AppDatabase
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.Event
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.io.File

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MeScreen(nav: NavHostController? = null) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val repo = remember { AppRepository.of(ctx) }
    val appVersion = remember {
        try {
            ctx.packageManager.getPackageInfo(ctx.packageName, 0).versionName ?: "1.0.0"
        } catch (_: Exception) { "1.0.0" }
    }

    fun toast(msg: String) = Toast.makeText(ctx, msg, Toast.LENGTH_LONG).show()

    fun exportBackup() {
        scope.launch(Dispatchers.IO) {
            try {
                val events = repo.allEvents.first()
                val cats = repo.categories.first()
                val root = JSONObject().apply {
                    put("version", 1)
                    put("events", JSONArray(events.map { e ->
                        JSONObject().apply {
                            put("id", e.id); put("categoryId", e.categoryId); put("title", e.title)
                            put("startMs", e.startMs); put("endMs", e.endMs)
                            put("note", e.note); put("tags", e.tags)
                        }
                    }))
                    put("categories", JSONArray(cats.map { c ->
                        JSONObject().apply {
                            put("id", c.id); put("name", c.name); put("parentId", c.parentId)
                            put("colorHex", c.colorHex); put("sortOrder", c.sortOrder)
                        }
                    }))
                }
                val dir = ctx.getExternalFilesDir(null)
                if (dir != null) {
                    val file = File(dir, "timemaker-backup.json")
                    file.writeText(root.toString(2))
                    withContext(Dispatchers.Main) { toast("已导出：${file.absolutePath}") }
                } else {
                    withContext(Dispatchers.Main) { toast("导出失败：存储不可用") }
                }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) { toast("导出失败：${e.message}") }
            }
        }
    }

    fun importBackup() {
        scope.launch(Dispatchers.IO) {
            try {
                val dir = ctx.getExternalFilesDir(null)
                val file = File(dir, "timemaker-backup.json")
                if (!file.exists()) {
                    withContext(Dispatchers.Main) { toast("未找到备份文件") }
                    return@launch
                }
                val root = JSONObject(file.readText())
                val cats = root.optJSONArray("categories")
                if (cats != null) {
                    for (i in 0 until cats.length()) {
                        val o = cats.getJSONObject(i)
                        repo.insertCategory(
                            Category(
                                id = o.optLong("id", 0), name = o.getString("name"),
                                parentId = o.optLong("parentId", 0),
                                colorHex = o.optString("colorHex", "#FFFF9E7A"),
                                sortOrder = o.optInt("sortOrder", 0)
                            )
                        )
                    }
                }
                val evs = root.optJSONArray("events")
                if (evs != null) {
                    for (i in 0 until evs.length()) {
                        val o = evs.getJSONObject(i)
                        repo.insertEvent(
                            Event(
                                id = o.optLong("id", 0), categoryId = o.getLong("categoryId"),
                                title = o.getString("title"), startMs = o.getLong("startMs"),
                                endMs = o.getLong("endMs"), note = o.optString("note", ""),
                                tags = o.optString("tags", "")
                            )
                        )
                    }
                }
                withContext(Dispatchers.Main) { toast("导入完成") }
            } catch (e: Exception) {
                withContext(Dispatchers.Main) { toast("导入失败：${e.message}") }
            }
        }
    }

    Scaffold(
        topBar = { TopAppBar(title = { Text("我") }) }
    ) { padding ->
        Column(
            modifier = Modifier.fillMaxSize().padding(padding).padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            OutlinedCard(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp)) {
                    Text("🐼 时间创作家", style = MaterialTheme.typography.titleLarge)
                    Text("版本 $appVersion　·　对标「时间日志」的私人时间记录 App", style = MaterialTheme.typography.labelMedium)
                    Text(
                        "用团团 AI 把记录变省事：一句话就能记一笔，自动识别分类/时长/标签。",
                        style = MaterialTheme.typography.bodyMedium,
                        modifier = Modifier.padding(top = 6.dp)
                    )
                }
            }

            OutlinedCard(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text("数据", style = MaterialTheme.typography.titleMedium)
                    Button(onClick = { exportBackup() }, modifier = Modifier.fillMaxWidth()) {
                        Text("导出备份（JSON）")
                    }
                    Button(onClick = { importBackup() }, modifier = Modifier.fillMaxWidth()) {
                        Text("导入备份")
                    }
                    Text("备份文件保存在应用私有目录 timemaker-backup.json，可复制到电脑留存。", style = MaterialTheme.typography.labelSmall)
                }
            }

            OutlinedCard(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp)) {
                    Text("AI 设置", style = MaterialTheme.typography.titleMedium)
                    Text(
                        "后续版本将支持填入自备 API Key（DeepSeek / 通义千问），让团团联网帮你规划与复盘。" +
                            "当前 MVP 使用本地解析，离线也能记。",
                        style = MaterialTheme.typography.bodyMedium
                    )
                }
            }

            OutlinedCard(
                Modifier.fillMaxWidth().then(
                    if (nav != null) Modifier.clickable { nav.navigate("chain") } else Modifier
                )
            ) {
                Column(Modifier.padding(16.dp)) {
                    Text("🧩 行为链", style = MaterialTheme.typography.titleMedium)
                    Text(
                        "把固定节奏存成链，一键启动自动计时（番茄钟 / 工作日节奏），每步完成自动跳下一步、自动记时间，省去手调时间。",
                        style = MaterialTheme.typography.bodyMedium
                    )
                }
            }
        }
    }
}
