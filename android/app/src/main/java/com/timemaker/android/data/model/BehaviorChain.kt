package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * 行为链：把一系列固定顺序的事件预设为一个链条（对标「时间日志」的行为链）。
 * 例：番茄工作法 = 专注25min → 休息5min → 长休息15min。
 */
@Entity(tableName = "behavior_chains")
data class BehaviorChain(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val createdAt: Long = System.currentTimeMillis()
)
