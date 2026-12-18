package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * 一条时间记录（事件）。
 * startMs/endMs 为毫秒时间戳；tags 以逗号分隔存储。
 */
@Entity(tableName = "events")
data class Event(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val categoryId: Long,
    val title: String,
    val startMs: Long,
    val endMs: Long,
    val note: String = "",
    val tags: String = ""   // 逗号分隔，如 "高效,备考"
) {
    val durationMs: Long get() = (endMs - startMs).coerceAtLeast(0)
}
