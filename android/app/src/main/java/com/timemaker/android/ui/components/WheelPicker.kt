package com.timemaker.android.ui.components

import androidx.compose.foundation.ExperimentalFoundationApi
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.snapping.rememberSnapFlingBehavior
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.timemaker.android.ui.theme.Peach
import kotlinx.coroutines.flow.drop

@OptIn(ExperimentalFoundationApi::class)
@Composable
fun WheelPicker(
    count: Int,
    selected: Int,
    onSelected: (Int) -> Unit,
    modifier: Modifier = Modifier,
    itemHeight: Dp = 40.dp,
    format: (Int) -> String = { it.toString() }
) {
    val listState = rememberLazyListState(initialFirstVisibleItemIndex = selected.coerceIn(0, count - 1))
    val snap = rememberSnapFlingBehavior(lazyListState = listState)

    LaunchedEffect(listState) {
        snapshotFlow { listState.isScrollInProgress }
            .drop(1)
            .collect { scrolling ->
                if (!scrolling) {
                    val idx = listState.firstVisibleItemIndex.coerceIn(0, count - 1)
                    onSelected(idx)
                }
            }
    }

    Box(modifier = modifier.height(itemHeight * 3), contentAlignment = Alignment.Center) {
        Box(
            Modifier.fillMaxWidth().height(itemHeight)
                .clip(RoundedCornerShape(10.dp))
                .background(Peach.copy(alpha = 0.18f))
        )
        LazyColumn(
            state = listState,
            modifier = Modifier.fillMaxWidth().height(itemHeight * 3),
            horizontalAlignment = Alignment.CenterHorizontally,
            flingBehavior = snap
        ) {
            // top padding
            item { EmptyWheelItem(itemHeight) }
            items(count) { i ->
                Box(Modifier.height(itemHeight), contentAlignment = Alignment.Center) {
                    Text(
                        text = format(i),
                        style = MaterialTheme.typography.titleMedium,
                        textAlign = TextAlign.Center
                    )
                }
            }
            // bottom padding
            item { EmptyWheelItem(itemHeight) }
        }
    }
}

@Composable
private fun EmptyWheelItem(height: Dp) {
    Box(Modifier.fillMaxWidth().height(height))
}
