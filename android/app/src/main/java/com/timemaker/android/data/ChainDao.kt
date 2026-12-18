package com.timemaker.android.data

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Transaction
import com.timemaker.android.data.model.BehaviorChain
import com.timemaker.android.data.model.ChainStep
import kotlinx.coroutines.flow.Flow

@Dao
interface ChainDao {
    @Query("SELECT * FROM behavior_chains ORDER BY createdAt DESC")
    fun allChains(): Flow<List<BehaviorChain>>

    @Query("SELECT * FROM chain_steps WHERE chainId = :chainId ORDER BY position ASC")
    fun stepsOf(chainId: Long): Flow<List<ChainStep>>

    @Query("SELECT COUNT(*) FROM behavior_chains")
    suspend fun count(): Int

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertChain(chain: BehaviorChain): Long

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertSteps(steps: List<ChainStep>)

    @Delete
    suspend fun deleteChain(chain: BehaviorChain)

    @Query("DELETE FROM chain_steps WHERE chainId = :chainId")
    suspend fun deleteSteps(chainId: Long)

    @Transaction
    suspend fun deleteChainCascade(chain: BehaviorChain) {
        deleteSteps(chain.id)
        deleteChain(chain)
    }
}
