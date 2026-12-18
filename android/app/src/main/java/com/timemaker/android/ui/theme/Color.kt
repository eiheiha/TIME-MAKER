package com.timemaker.android.ui.theme

import androidx.compose.ui.graphics.Color
import android.graphics.Color as AndroidColor

// 团团品牌配色（杏桃橙 / 奶油 / 淡紫 / 鼠尾草绿 / 奶油黄）
val Peach = Color(0xFFFF9E7A)
val Cream = Color(0xFFFBF3E4)
val Lavender = Color(0xFFC9B6E4)
val Sage = Color(0xFF9DBF9E)
val Yellow = Color(0xFFF6D98A)
val Ink = Color(0xFF4A3F35)
val Line = Color(0xFFE7DCC8)

/** 分类可选色板 */
val CategoryPalette = listOf(
    0xFFFF9E7A, 0xFFC9B6E4, 0xFF9DBF9E, 0xFFF6D98A,
    0xFF7FB5D9, 0xFFE59CAE, 0xFFB0A08F, 0xFF9DD9A0
).map { Color(it) }

/** "#AARRGGBB" / "#RRGGBB" -> Compose Color */
fun colorFromHex(hex: String): Color = try {
    Color(AndroidColor.parseColor(hex))
} catch (_: Exception) {
    Peach
}
