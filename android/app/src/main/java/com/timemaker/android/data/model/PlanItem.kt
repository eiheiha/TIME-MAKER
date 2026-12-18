package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * 一天的「预计计划」项（由考公方案 / AI / 手动生成）。
 * 完成后实际用时写入 done=true 并关联 actualEventId。
 */
@Entity(tableName = "plan_items")
data class PlanItem(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val dayStartMs: Long,        // 所属日期 0 点（毫秒）
    val categoryId: Long,        // 关联分类
    val title: String,
    val planStartMs: Long,       // 预计开始
    val planEndMs: Long,         // 预计结束
    val done: Boolean = false,   // 是否已完成（有实际记录）
    val actualEventId: Long? = null,
    val note: String = "",
    val source: String = "ai"    // ai | manual | adj（突发调整后）
)
