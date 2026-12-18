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
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.timemaker.android.ui.theme.Peach
import com.timemaker.android.ui.theme.colorFromHex
import java.util.Calendar

/** 一天的分钟数 */
private const val MINUTES_DAY = 24 * 60

@Composable
fun <T> DayTimeline(
    items: List<T>,
    modifier: Modifier = Modifier,
    hourHeight: Dp = 56.dp,
    colorFor: (T) -> Color,
    startMs: (T) -> Long,
    endMs: (T) -> Long,
    title: (T) -> String
) {
    val totalHeight = hourHeight * 24
    Column(modifier.fillMaxWidth()) {
        Text("今日时间轴", style = MaterialTheme.typography.titleSmall, fontWeight = androidx.compose.ui.text.font.FontWeight.SemiBold)
        Spacer(Modifier.height(8.dp))
        Box(Modifier.fillMaxWidth().height(totalHeight)) {
            // 小时刻度和横线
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
            // 时间块
            val leftPad = 28.dp
            items.forEach { item ->
                val s = startMs(item)
                val e = endMs(item)
                val top = minutesFromMidnight(s).toFloat() / MINUTES_DAY * totalHeight.value
                val bottom = minutesFromMidnight(e).toFloat() / MINUTES_DAY * totalHeight.value
                val heightDp = (bottom - top).coerceAtLeast(24f).dp
                val yOffset = top.dp
                Box(
                    Modifier
                        .padding(start = leftPad)
                        .fillMaxWidth()
                        .height(heightDp)
                        .offset(y = yOffset)
                        .padding(end = 8.dp)
                        .clip(RoundedCornerShape(8.dp))
                        .background(colorFor(item))
                        .padding(horizontal = 8.dp, vertical = 4.dp)
                ) {
                    Text(
                        title(item),
                        color = Color.White,
                        style = MaterialTheme.typography.labelMedium,
                        maxLines = 2,
                        overflow = TextOverflow.Ellipsis
                    )
                }
            }
            // 当前时间线
            CurrentTimeIndicator(totalHeight)
        }
    }
}

@Composable
private fun CurrentTimeIndicator(totalHeight: androidx.compose.ui.unit.Dp) {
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

private fun minutesFromMidnight(ms: Long): Int {
    val c = Calendar.getInstance().apply { timeInMillis = ms }
    return c.get(Calendar.HOUR_OF_DAY) * 60 + c.get(Calendar.MINUTE)
}
