package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

/**
 * 行为链的一个步骤。按 position 排序，依次执行。
 * categoryId 指向事件计入的分类；estimatedMin 为预估时长（分钟）。
 */
@Entity(
    tableName = "chain_steps",
    foreignKeys = [ForeignKey(
        entity = BehaviorChain::class,
        parentColumns = ["id"],
        childColumns = ["chainId"],
        onDelete = ForeignKey.CASCADE
    )],
    indices = [Index("chainId")]
)
data class ChainStep(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val chainId: Long,
    val categoryId: Long,
    val label: String,
    val estimatedMin: Int,
    val position: Int
)
