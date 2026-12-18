package com.timemaker.android.ui.nav

import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.DateRange
import androidx.compose.material.icons.filled.Description
import androidx.compose.material.icons.filled.Edit
import androidx.compose.material.icons.filled.Person
import androidx.compose.ui.graphics.vector.ImageVector

/** 底部导航的四个目的地（日 / 计划 / 备忘 / 我） */
sealed class Screen(val route: String, val label: String, val icon: ImageVector) {
    object Day : Screen("day", "日", Icons.Filled.DateRange)
    object Plan : Screen("plan", "计划", Icons.Filled.Description)
    object Memo : Screen("memo", "备忘", Icons.Filled.Edit)
    object Me : Screen("me", "我", Icons.Filled.Person)
}

val bottomItems = listOf(Screen.Day, Screen.Plan, Screen.Memo, Screen.Me)
