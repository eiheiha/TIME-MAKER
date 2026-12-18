package com.timemaker.android.data

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import com.timemaker.android.data.model.PlanItem
import kotlinx.coroutines.flow.Flow

@Dao
interface PlanItemDao {
    @Query("SELECT * FROM plan_items WHERE dayStartMs = :day ORDER BY planStartMs ASC")
    fun ofDay(day: Long): Flow<List<PlanItem>>

    @Query("SELECT * FROM plan_items WHERE done = 0 AND planEndMs < :now ORDER BY planEndMs ASC")
    fun unfinishedPast(now: Long): Flow<List<PlanItem>>

    @Query("SELECT * FROM plan_items WHERE dayStartMs = :day ORDER BY planStartMs ASC")
    suspend fun ofDayOnce(day: Long): List<PlanItem>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(item: PlanItem): Long

    @Update
    suspend fun update(item: PlanItem)

    @Delete
    suspend fun delete(item: PlanItem)
}
