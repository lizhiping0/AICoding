<template>
  <div class="home">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>赛事概览</span>
        </div>
      </template>
      <div class="home-content">
        <el-row :gutter="20">
          <el-col :span="6">
            <el-card class="stat-card" shadow="hover">
              <div class="stat-content">
                <div class="stat-number">{{ departmentCount }}</div>
                <div class="stat-label">参赛部门</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card" shadow="hover">
              <div class="stat-content">
                <div class="stat-number">{{ teamCount }}</div>
                <div class="stat-label">参赛队伍</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card" shadow="hover">
              <div class="stat-content">
                <div class="stat-number">{{ playerCount }}</div>
                <div class="stat-label">参赛人员</div>
              </div>
            </el-card>
          </el-col>
          <el-col :span="6">
            <el-card class="stat-card" shadow="hover">
              <div class="stat-content">
                <div class="stat-number">{{ eventCount }}</div>
                <div class="stat-label">比赛项目</div>
              </div>
            </el-card>
          </el-col>
        </el-row>
        
        <div class="recent-matches">
          <h3>近期比赛</h3>
          <el-table :data="recentMatches" style="width: 100%">
            <el-table-column prop="id" label="比赛ID" width="80" />
            <el-table-column prop="event" label="比赛项目" width="120" />
            <el-table-column prop="teams" label="对阵队伍" />
            <el-table-column prop="time" label="比赛时间" width="180" />
            <el-table-column prop="status" label="状态" width="100" />
          </el-table>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const departmentCount = ref(0)
const teamCount = ref(0)
const playerCount = ref(0)
const eventCount = ref(0)
const recentMatches = ref([])

const fetchStatistics = async () => {
  try {
    // 获取部门数量
    const deptRes = await axios.get('/api/departments')
    if (deptRes.data.success) {
      departmentCount.value = deptRes.data.data.length
    }
    
    // 获取队伍数量
    const teamRes = await axios.get('/api/teams')
    if (teamRes.data.success) {
      teamCount.value = teamRes.data.data.length
    }
    
    // 获取人员数量
    const playerRes = await axios.get('/api/players')
    if (playerRes.data.success) {
      playerCount.value = playerRes.data.data.length
    }
    
    // 获取比赛项目数量
    const eventRes = await axios.get('/api/events')
    if (eventRes.data.success) {
      eventCount.value = eventRes.data.data.length
    }
    
    // 获取近期比赛
    const scheduleRes = await axios.get('/api/schedules')
    if (scheduleRes.data.success) {
      recentMatches.value = scheduleRes.data.data.slice(0, 5).map((item: any) => ({
        id: item.id,
        event: '比赛项目', // 这里需要根据event_id获取具体项目名称
        teams: `队伍${item.team1_id} vs 队伍${item.team2_id}`,
        time: item.match_time || '未设置',
        status: item.status
      }))
    }
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

onMounted(() => {
  fetchStatistics()
})
</script>

<style scoped>
.home {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.home-content {
  margin-top: 20px;
}

.stat-card {
  height: 120px;
}

.stat-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
}

.stat-number {
  font-size: 32px;
  font-weight: bold;
  color: #409EFF;
}

.stat-label {
  font-size: 14px;
  color: #606266;
  margin-top: 8px;
}

.recent-matches {
  margin-top: 30px;
}

.recent-matches h3 {
  margin-bottom: 15px;
  color: #303133;
}
</style>
