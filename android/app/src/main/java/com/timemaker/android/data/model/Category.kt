package com.timemaker.android.data.model

import androidx.room.Entity
import androidx.room.PrimaryKey

/**
 * 分类（对标「时间日志」的无限级分类）。
 * MVP 支持两级：parentId=0 为一级分类，非 0 为子分类。
 */
@Entity(tableName = "categories")
data class Category(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val parentId: Long = 0,
    val colorHex: String = "#FFFF9E7A",
    val sortOrder: Int = 0
)
