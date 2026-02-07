<template>
  <div class="ranking">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>成绩统计</span>
          <el-select v-model="selectedEvent" placeholder="选择比赛项目" @change="fetchScores">
            <el-option
              v-for="event in events"
              :key="event.id"
              :label="event.name"
              :value="event.id"
            />
          </el-select>
        </div>
      </template>
      <el-table :data="scores" style="width: 100%">
        <el-table-column prop="ranking" label="排名" width="80">
          <template #default="scope">
            <div class="ranking-number">
              <span v-if="scope.row.ranking === 1" class="gold">{{ scope.row.ranking }}</span>
              <span v-else-if="scope.row.ranking === 2" class="silver">{{ scope.row.ranking }}</span>
              <span v-else-if="scope.row.ranking === 3" class="bronze">{{ scope.row.ranking }}</span>
              <span v-else>{{ scope.row.ranking }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="队伍名称" width="200">
          <template #default="scope">
            <span>{{ getTeamName(scope.row.team_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="points" label="积分" width="100" />
        <el-table-column prop="update_time" label="更新时间" width="200" />
      </el-table>
      <div v-if="scores.length === 0" class="empty-state">
        <el-empty description="暂无积分数据" />
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const scores = ref<any[]>([])
const events = ref<any[]>([])
const teams = ref<any[]>([])
const selectedEvent = ref<number | null>(null)

const fetchScores = async () => {
  try {
    const params = selectedEvent.value ? { event_id: selectedEvent.value } : {}
    const response = await axios.get('/api/scores', { params })
    if (response.data.success) {
      scores.value = response.data.data
    }
  } catch (error) {
    console.error('获取积分排名失败:', error)
    ElMessage.error('获取积分排名失败')
  }
}

const fetchEvents = async () => {
  try {
    const response = await axios.get('/api/events')
    if (response.data.success) {
      events.value = response.data.data
      if (events.value.length > 0 && !selectedEvent.value) {
        selectedEvent.value = events.value[0].id
        fetchScores()
      }
    }
  } catch (error) {
    console.error('获取比赛项目失败:', error)
    ElMessage.error('获取比赛项目失败')
  }
}

const fetchTeams = async () => {
  try {
    const response = await axios.get('/api/teams')
    if (response.data.success) {
      teams.value = response.data.data
    }
  } catch (error) {
    console.error('获取队伍列表失败:', error)
    ElMessage.error('获取队伍列表失败')
  }
}

const getTeamName = (id: number) => {
  if (!id) return ''
  const team = teams.value.find(t => t.id === id)
  return team ? team.name : id
}

onMounted(() => {
  fetchEvents()
  fetchTeams()
})
</script>

<style scoped>
.ranking {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.ranking-number {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  font-weight: bold;
}

.gold {
  background-color: #FFD700;
  color: #fff;
}

.silver {
  background-color: #C0C0C0;
  color: #fff;
}

.bronze {
  background-color: #CD7F32;
  color: #fff;
}

.empty-state {
  margin-top: 50px;
  text-align: center;
}
</style>
