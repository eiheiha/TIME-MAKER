package com.timemaker.android.ui.category

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.timemaker.android.data.AppDatabase
import com.timemaker.android.data.AppRepository
import com.timemaker.android.data.model.Category
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class CategoryViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = AppRepository.of(app)

    val categories: StateFlow<List<Category>> =
        repo.categories.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5000), emptyList())

    fun add(name: String, colorHex: String) {
        viewModelScope.launch {
            repo.insertCategory(Category(name = name, colorHex = colorHex, sortOrder = Int.MAX_VALUE))
        }
    }

    fun update(category: Category) {
        viewModelScope.launch { repo.updateCategory(category) }
    }

    fun delete(category: Category) {
        viewModelScope.launch { repo.deleteCategory(category) }
    }
}
