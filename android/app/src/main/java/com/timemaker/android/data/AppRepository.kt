package com.timemaker.android.data

import com.timemaker.android.data.model.BehaviorChain
import com.timemaker.android.data.model.Category
import com.timemaker.android.data.model.ChainStep
import com.timemaker.android.data.model.Event
import com.timemaker.android.data.model.Memo
import com.timemaker.android.data.model.PlanItem
import kotlinx.coroutines.flow.Flow

/**
 * 统一数据访问入口，ViewModel 只依赖它。
 */
class AppRepository(
    private val eventDao: EventDao,
    private val categoryDao: CategoryDao,
    private val chainDao: ChainDao,
    private val planItemDao: PlanItemDao,
    private val memoDao: MemoDao
) {
    val categories: Flow<List<Category>> = categoryDao.allCategories()
    val allEvents: Flow<List<Event>> = eventDao.allEvents()

    suspend fun insertEvent(event: Event): Long = eventDao.insert(event)
    suspend fun updateEvent(event: Event) = eventDao.update(event)
    suspend fun deleteEvent(event: Event) = eventDao.delete(event)

    suspend fun insertCategory(category: Category): Long = categoryDao.insert(category)
    suspend fun updateCategory(category: Category) = categoryDao.update(category)
    suspend fun deleteCategory(category: Category) = categoryDao.delete(category)

    suspend fun getCategoryByName(name: String): Category? = categoryDao.byName(name)
    suspend fun countCategories(): Int = categoryDao.count()
    suspend fun insertCategories(list: List<Category>) = categoryDao.insertAll(list)

    // ---- 行为链 ----
    val chains: Flow<List<BehaviorChain>> = chainDao.allChains()
    fun stepsOf(chainId: Long): Flow<List<ChainStep>> = chainDao.stepsOf(chainId)
    suspend fun chainCount(): Int = chainDao.count()
    suspend fun insertChain(chain: BehaviorChain): Long = chainDao.insertChain(chain)
    suspend fun insertSteps(steps: List<ChainStep>) = chainDao.insertSteps(steps)
    suspend fun deleteChain(chain: BehaviorChain) = chainDao.deleteChainCascade(chain)

    // ---- 计划项 ----
    fun planOfDay(day: Long): Flow<List<PlanItem>> = planItemDao.ofDay(day)
    fun unfinishedPlans(now: Long): Flow<List<PlanItem>> = planItemDao.unfinishedPast(now)
    suspend fun planOfDayOnce(day: Long): List<PlanItem> = planItemDao.ofDayOnce(day)
    suspend fun insertPlan(item: PlanItem): Long = planItemDao.insert(item)
    suspend fun updatePlan(item: PlanItem) = planItemDao.update(item)
    suspend fun deletePlan(item: PlanItem) = planItemDao.delete(item)

    // ---- 备忘录 ----
    val allMemos: Flow<List<Memo>> = memoDao.allMemos()
    suspend fun insertMemo(memo: Memo): Long = memoDao.insert(memo)
    suspend fun updateMemo(memo: Memo) = memoDao.update(memo)
    suspend fun deleteMemo(memo: Memo) = memoDao.delete(memo)

    companion object {
        fun of(context: android.content.Context): AppRepository {
            val db = AppDatabase.get(context)
            return AppRepository(
                db.eventDao(), db.categoryDao(), db.chainDao(),
                db.planItemDao(), db.memoDao()
            )
        }
    }
}
