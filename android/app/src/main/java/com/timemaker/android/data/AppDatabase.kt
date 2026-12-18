package com.timemaker.android.data

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.room.TypeConverters
import com.timemaker.android.data.model.BehaviorChain
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.ChainStep
import com.timemaker.android.data.model.Event
import com.timemaker.android.data.model.Memo
import com.timemaker.android.data.model.PlanItem

@Database(
    entities = [Event::class, Category::class, BehaviorChain::class, ChainStep::class, PlanItem::class, Memo::class],
    version = 3,
    exportSchema = false
)
@TypeConverters
abstract class AppDatabase : RoomDatabase() {
    abstract fun eventDao(): EventDao
    abstract fun categoryDao(): CategoryDao
    abstract fun chainDao(): ChainDao
    abstract fun planItemDao(): PlanItemDao
    abstract fun memoDao(): MemoDao

    companion object {
        @Volatile
        private var INSTANCE: AppDatabase? = null

        fun get(context: Context): AppDatabase {
            return INSTANCE ?: synchronized(this) {
                val inst = Room.databaseBuilder(
                    context.applicationContext,
                    AppDatabase::class.java,
                    "timemaker.db"
                ).fallbackToDestructiveMigration().build()
                INSTANCE = inst
                inst
            }
        }

        /** 首次安装时写入的默认分类（对标时间日志常用分类）。 */
        fun defaultCategories(): List<Category> = listOf(
            Category(name = "学习", colorHex = "#FF9DBF9E", sortOrder = 1),
            Category(name = "睡眠", colorHex = "#FF7FB5D9", sortOrder = 2),
            Category(name = "生活", colorHex = "#FFFF9E7A", sortOrder = 3),
            Category(name = "运动", colorHex = "#FF9DD9A0", sortOrder = 4),
            Category(name = "工作", colorHex = "#FFC9B6E4", sortOrder = 5),
            Category(name = "娱乐", colorHex = "#FFF6D98A", sortOrder = 6),
            Category(name = "其他", colorHex = "#FFB0A08F", sortOrder = 7)
        )
    }
}
