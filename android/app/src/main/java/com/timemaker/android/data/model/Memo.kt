package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * 用户备忘录（团团盯着的未完成提醒 + 手动备忘/节点）。
 * level: urgent(未达成) / warn(中断) / normal
 */
@Entity(tableName = "memos")
data class Memo(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val title: String,
    val content: String = "",
    val level: String = "normal",    // urgent | warn | normal
    val createdMs: Long = System.currentTimeMillis()
)
