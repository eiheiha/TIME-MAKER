package com.timemaker.android

import android.app.Application
import com.timemaker.android.data.AppDatabase
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

class TimeMakerApp : Application() {
    override fun onCreate() {
        super.onCreate()
        val db = AppDatabase.get(this)
        // 首次安装写入默认分类
        CoroutineScope(SupervisorJob() + Dispatchers.IO).launch {
            if (db.categoryDao().count() == 0) {
                db.categoryDao().insertAll(AppDatabase.defaultCategories())
            }
        }
    }
}
