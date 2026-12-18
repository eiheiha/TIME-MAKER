package com.timemaker.android.ui.chain

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.data.AppDatabase
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.BehaviorChain
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.ChainStep
import com.timemaker.android.data.model.Event
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

/** 新建链时一个步骤的输入 */
data class StepInput(
    val categoryId: Long,
    val label: String,
    val minutes: Int
)

/** 正在运行某条链时的界面态 */
data class RunningUi(
    val chain: BehaviorChain,
    val steps: List<ChainStep>,
    val index: Int,
    val stepStartMs: Long
)

class ChainViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)

    val chains: StateFlow<List<BehaviorChain>> =
        repo.chains.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val categories: StateFlow<List<Category>> =
        repo.categories.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    private val _selectedChain = MutableStateFlow<BehaviorChain?>(null)
    val selectedChain: StateFlow<BehaviorChain?> = _selectedChain.asStateFlow()

    private val _selectedSteps = MutableStateFlow<List<ChainStep>>(emptyList())
    val selectedSteps: StateFlow<List<ChainStep>> = _selectedSteps.asStateFlow()

    private val _running = MutableStateFlow<RunningUi?>(null)
    val running: StateFlow<RunningUi?> = _running.asStateFlow()

    fun selectChain(chain: BehaviorChain) {
        _selectedChain.value = chain
        viewModelScope.launch { _selectedSteps.value = repo.stepsOf(chain.id).first() }
    }

    fun clearSelection() {
        _selectedChain.value = null
        _selectedSteps.value = emptyList()
    }

    fun createChain(name: String, steps: List<StepInput>) {
        viewModelScope.launch {
            val chainId = repo.insertChain(BehaviorChain(name = name.trim()))
            val entities = steps.mapIndexed { i, s ->
                ChainStep(
                    chainId = chainId,
                    categoryId = s.categoryId,
                    label = s.label.trim(),
                    estimatedMin = s.minutes.coerceAtLeast(1),
                    position = i
                )
            }
            repo.insertSteps(entities)
        }
    }

    fun deleteChain(chain: BehaviorChain) {
        viewModelScope.launch { repo.deleteChain(chain) }
        if (_selectedChain.value?.id == chain.id) clearSelection()
    }

    /** 加载两条示例链（番茄工作法 / 工作日节奏），方便首次试用。 */
    fun loadExamples() {
        viewModelScope.launch {
            if (repo.chainCount() > 0) return@launch
            val cats = repo.categories.first()
            fun id(name: String) = cats.firstOrNull { it.name == name }?.id ?: 0
            val defs = listOf(
                "🍅 番茄工作法" to listOf(
                    "专注" to (id("学习") to 25),
                    "休息" to (id("生活") to 5),
                    "长休息" to (id("生活") to 15)
                ),
                "🌅 工作日节奏" to listOf(
                    "洗漱早餐" to (id("生活") to 30),
                    "深度学习" to (id("学习") to 120),
                    "短暂休息" to (id("生活") to 10),
                    "运动" to (id("运动") to 40)
                )
            )
            defs.forEach { (name, steps) ->
                val cid = repo.insertChain(BehaviorChain(name = name))
                repo.insertSteps(
                    steps.mapIndexed { i, (label, pair) ->
                        ChainStep(
                            chainId = cid,
                            categoryId = pair.first,
                            label = label,
                            estimatedMin = pair.second,
                            position = i
                        )
                    }
                )
            }
        }
    }

    fun startChain(chain: BehaviorChain, steps: List<ChainStep>) {
        val sorted = steps.sortedBy { it.position }
        if (sorted.isEmpty()) return
        _running.value = RunningUi(chain, sorted, 0, System.currentTimeMillis())
    }

    /** 完成当前步骤：记一笔事件，并自动跳到下一步；最后一步完成后结束整条链。 */
    fun completeCurrent() {
        val r = _running.value ?: return
        val step = r.steps.getOrNull(r.index) ?: run { _running.value = null; return }
        val now = System.currentTimeMillis()
        viewModelScope.launch {
            repo.insertEvent(
                Event(
                    categoryId = step.categoryId,
                    title = step.label,
                    startMs = r.stepStartMs,
                    endMs = now,
                    note = "行为链·${r.chain.name}"
                )
            )
        }
        val next = r.index + 1
        _running.value = if (next < r.steps.size) {
            r.copy(index = next, stepStartMs = now)
        } else {
            null
        }
    }

    fun stopChain() {
        _running.value = null
    }
}
