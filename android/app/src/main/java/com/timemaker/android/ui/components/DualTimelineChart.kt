package com.timemaker.android.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.timemaker.android.data.model.Event
import com.timemaker.android.data.model.PlanItem
import com.timemaker.android.ui.theme.Peach
import com.timemaker.android.ui.theme.colorFromHex
import java.util.Calendar

private const val MINUTES_DAY = 24 * 60

@Composable
fun DualDayTimeline(
    plans: List<PlanItem>,
    events: List<Event>,
    categories: List<com.timemaker.android.data.model.Category>,
    modifier: Modifier = Modifier,
    hourHeight: Dp = 56.dp
) {
    val totalHeight = hourHeight * 24
    val catColor: (Long) -> Color = { id ->
        categories.find { it.id == id }?.let { colorFromHex(it.colorHex) } ?: Peach
    }

    Column(modifier.fillMaxWidth()) {
        Row(Modifier.fillMaxWidth().padding(bottom = 8.dp)) {
            Text(
                "预计计划",
                Modifier.weight(1f),
                style = MaterialTheme.typography.labelSmall,
                color = MaterialTheme.colorScheme.primary,
                fontWeight = FontWeight.SemiBold
            )
            Text(
                "实际完成",
                Modifier.weight(1f),
                style = MaterialTheme.typography.labelSmall,
                color = Peach,
                fontWeight = FontWeight.SemiBold
            )
        }
        Box(Modifier.fillMaxWidth().height(totalHeight)) {
            // 小时横线
            Column(Modifier.fillMaxSize()) {
                repeat(24) { h ->
                    Row(Modifier.fillMaxWidth().height(hourHeight), verticalAlignment = Alignment.Top) {
                        Text(
                            "$h",
                            style = MaterialTheme.typography.labelSmall,
                            color = MaterialTheme.colorScheme.outline,
                            modifier = Modifier.width(24.dp)
                        )
                        Box(Modifier.fillMaxWidth().height(1.dp).background(MaterialTheme.colorScheme.outline.copy(alpha = 0.15f)))
                    }
                }
            }
            // 左右分割线
            Box(
                Modifier.fillMaxHeight().width(1.dp)
                    .background(MaterialTheme.colorScheme.outline.copy(alpha = 0.25f))
                    .align(Alignment.TopCenter)
            )

            val leftPad = 28.dp
            val laneGap = 8.dp
            val laneWidth = (androidx.compose.ui.platform.LocalConfiguration.current.screenWidthDp.dp - leftPad - laneGap * 2) / 2
            // Plan blocks (left lane)
            plans.forEach { p ->
                val top = minutes(p.planStartMs).toFloat() / MINUTES_DAY * totalHeight.value
                val h = (minutes(p.planEndMs) - minutes(p.planStartMs)).toFloat() / MINUTES_DAY * totalHeight.value
                val hDp = h.coerceAtLeast(20f).dp
                Box(
                    Modifier
                        .padding(start = leftPad)
                        .width(laneWidth)
                        .height(hDp)
                        .offset(y = top.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(catColor(p.categoryId).copy(alpha = 0.25f))
                        .padding(horizontal = 6.dp, vertical = 4.dp)
                ) {
                    Text(
                        p.title,
                        color = MaterialTheme.colorScheme.onSurface,
                        style = MaterialTheme.typography.labelSmall,
                        maxLines = 2, overflow = TextOverflow.Ellipsis
                    )
                }
            }
            // Actual blocks (right lane)
            events.forEach { e ->
                val top = minutes(e.startMs).toFloat() / MINUTES_DAY * totalHeight.value
                val h = (minutes(e.endMs) - minutes(e.startMs)).toFloat() / MINUTES_DAY * totalHeight.value
                val hDp = h.coerceAtLeast(20f).dp
                Box(
                    Modifier
                        .padding(start = leftPad + laneWidth + laneGap)
                        .width(laneWidth)
                        .height(hDp)
                        .offset(y = top.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(catColor(e.categoryId))
                        .padding(horizontal = 6.dp, vertical = 4.dp)
                ) {
                    Text(
                        e.title,
                        color = Color.White,
                        style = MaterialTheme.typography.labelSmall,
                        maxLines = 2, overflow = TextOverflow.Ellipsis
                    )
                }
            }
            // current time
            CurrentTimeLine(totalHeight)
        }
    }
}

@Composable
private fun CurrentTimeLine(totalHeight: Dp) {
    val now = Calendar.getInstance()
    val minutes = now.get(Calendar.HOUR_OF_DAY) * 60 + now.get(Calendar.MINUTE)
    val y = minutes.toFloat() / MINUTES_DAY * totalHeight.value
    Row(
        Modifier.fillMaxWidth().offset(y = y.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(Modifier.width(8.dp).height(8.dp).clip(RoundedCornerShape(50)).background(Peach))
        Box(Modifier.fillMaxWidth().height(2.dp).background(Peach))
    }
}

private fun minutes(ms: Long): Int {
    val c = Calendar.getInstance().apply { timeInMillis = ms }
    return c.get(Calendar.HOUR_OF_DAY) * 60 + c.get(Calendar.MINUTE)
}
