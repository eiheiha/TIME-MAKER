package com.timemaker.android.ui.components

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

data class DonutSlice(val label: String, val value: Float, val color: Color)

/** 纯 Canvas 环形图（不依赖第三方图表库） */
@Composable
fun DonutChart(
    slices: List<DonutSlice>,
    modifier: Modifier = Modifier,
    size: Dp = 180.dp,
    thickness: Dp = 26.dp,
    centerText: String = ""
) {
    val total = slices.sumOf { it.value.toDouble() }.toFloat().coerceAtLeast(0.0001f)
    Canvas(modifier = modifier.size(size)) {
        val w = size.toPx()
        val th = thickness.toPx()
        val radius = w / 2f
        val arcSize = Size(w - th, w - th)
        val topLeft = Offset(th / 2f, th / 2f)
        var start = -90f
        if (slices.isEmpty() || total <= 0f) {
            drawArc(Color(0xFFE7DCC8), start, 360f, false, topLeft, arcSize,
                style = androidx.compose.ui.graphics.drawscope.Stroke(th))
            return@Canvas
        }
        for (slice in slices) {
            val sweep = (slice.value / total) * 360f
            drawArc(slice.color, start, sweep, false, topLeft, arcSize,
                style = androidx.compose.ui.graphics.drawscope.Stroke(th))
            start += sweep
        }
    }
}
