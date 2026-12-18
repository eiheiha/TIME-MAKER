package com.timemaker.android.data

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import com.timemaker.android.data.model.Event
import kotlinx.coroutines.flow.Flow

@Dao
interface EventDao {
    @Query("SELECT * FROM events ORDER BY startMs DESC")
    fun allEvents(): Flow<List<Event>>

    @Query("SELECT * FROM events WHERE startMs BETWEEN :dayStart AND :dayEnd ORDER BY startMs ASC")
    fun eventsOfDay(dayStart: Long, dayEnd: Long): Flow<List<Event>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(event: Event): Long

    @Update
    suspend fun update(event: Event)

    @Delete
    suspend fun delete(event: Event)
}
