package com.timemaker.android

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.navigation.NavDestination.Companion.hierarchy
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import com.timemaker.android.ui.category.CategoryScreen
import com.timemaker.android.ui.chain.ChainScreen
import com.timemaker.android.ui.day.TimelineScreen
import com.timemaker.android.ui.me.MeScreen
import com.timemaker.android.ui.memo.MemoScreen
import com.timemaker.android.ui.nav.Screen
import com.timemaker.android.ui.nav.bottomItems
import com.timemaker.android.ui.plan.PlanScreen
import com.timemaker.android.ui.stats.StatsScreen
import com.timemaker.android.ui.theme.TimeMakerTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            TimeMakerTheme {
                AppRoot()
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AppRoot() {
    val nav = rememberNavController()
    val items = bottomItems

    Scaffold(
        bottomBar = {
            NavigationBar {
                val navBack by nav.currentBackStackEntryAsState()
                val current = navBack?.destination
                items.forEach { screen ->
                    NavigationBarItem(
                        selected = current?.hierarchy?.any { it.route == screen.route } == true,
                        onClick = {
                            nav.navigate(screen.route) {
                                popUpTo(nav.graph.findStartDestination().id) {
                                    saveState = true
                                }
                                launchSingleTop = true
                                restoreState = true
                            }
                        },
                        icon = { Icon(screen.icon, contentDescription = screen.label) },
                        label = { Text(screen.label) }
                    )
                }
            }
        }
    ) { padding ->
        NavHost(
            navController = nav,
            startDestination = Screen.Day.route,
            modifier = Modifier.fillMaxSize().padding(padding)
        ) {
            composable(Screen.Day.route) { TimelineScreen() }
            composable(Screen.Me.route) { MeScreen(nav) }
            composable("chain") { ChainScreen(nav) }
            composable(Screen.Plan.route) { PlanScreen() }
            composable(Screen.Memo.route) { MemoScreen() }
        }
    }
}
