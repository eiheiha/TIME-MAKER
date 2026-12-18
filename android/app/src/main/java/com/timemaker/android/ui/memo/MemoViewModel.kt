package com.timemaker.android.ui.memo

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Memo
import com.timemaker.android.data.model.PlanItem
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class MemoViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)

    val memos: StateFlow<List<Memo>> =
        repo.allMemos.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    val unfinished: StateFlow<List<PlanItem>> =
        repo.unfinishedPlans(System.currentTimeMillis())
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    private val _generating = MutableStateFlow(false)
    val generating: StateFlow<Boolean> = _generating.asStateFlow()

    private val _lastDeleted = MutableStateFlow<Memo?>(null)
    val lastDeleted: StateFlow<Memo?> = _lastDeleted.asStateFlow()

    fun addMemo(title: String, content: String, level: String) {
        viewModelScope.launch {
            repo.insertMemo(Memo(title = title.trim(), content = content.trim(), level = level))
        }
    }

    fun deleteMemo(memo: Memo) {
        viewModelScope.launch {
            _lastDeleted.value = memo
            repo.deleteMemo(memo)
        }
    }

    fun undoDelete() {
        viewModelScope.launch {
            _lastDeleted.value?.let { repo.insertMemo(it); _lastDeleted.value = null }
        }
    }

    fun clearDeleted() { _lastDeleted.value = null }

    /** 给一条未完成的计划项生成「问题 + 调整建议」 */
    fun adviceFor(p: PlanItem): String {
        val hour = (p.planStartMs / 3_600_000L % 24).toInt()
        return when {
            p.source == "adj" -> "这段被突发占用过，建议今晚择时补回，或顺延到明天同时间段。"
            hour in 12..18 -> "下午段未完成，可能被打断。建议：拆成两个 25 分钟块，或挪到精力更好的晚上。"
            else -> "原计划未完成。建议：今天补做，或降低单次时长、拆分任务，避免连续落空。"
        }
    }
}
