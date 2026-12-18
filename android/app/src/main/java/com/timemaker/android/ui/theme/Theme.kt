package com.timemaker.android.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

private val LightColors = lightColorScheme(
    primary = Peach,
    onPrimary = Color.White,
    secondary = Lavender,
    tertiary = Sage,
    background = Cream,
    surface = Color.White,
    surfaceVariant = Cream,
    onBackground = Ink,
    onSurface = Ink,
    onSurfaceVariant = Ink,
    outline = Line
)

private val DarkColors = darkColorScheme(
    primary = Peach,
    onPrimary = Color(0xFF3A2A1E),
    secondary = Lavender,
    tertiary = Sage,
    background = Color(0xFF241F1A),
    surface = Color(0xFF2E2820),
    surfaceVariant = Color(0xFF2E2820),
    onBackground = Cream,
    onSurface = Cream,
    onSurfaceVariant = Cream,
    outline = Color(0xFF4A4238)
)

@Composable
fun TimeMakerTheme(
    dark: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    MaterialTheme(
        colorScheme = if (dark) DarkColors else LightColors,
        typography = AppTypography,
        content = content
    )
}
