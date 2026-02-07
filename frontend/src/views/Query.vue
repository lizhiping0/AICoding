<template>
  <div class="query">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>数据查询</span>
        </div>
      </template>
      <el-tabs v-model="activeTab">
        <el-tab-pane label="按比赛项目查询" name="byEvent">
          <div class="query-section">
            <el-form :model="eventQueryForm" :inline="true" class="demo-form-inline">
              <el-form-item label="比赛项目">
                <el-select v-model="eventQueryForm.event_id" placeholder="请选择比赛项目">
                  <el-option
                    v-for="event in events"
                    :key="event.id"
                    :label="event.name"
                    :value="event.id"
                  />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="queryByEvent">查询</el-button>
              </el-form-item>
            </el-form>
            
            <div v-if="eventQueryResult" class="query-result">
              <h4>赛程安排</h4>
              <el-table :data="eventQueryResult.schedules" style="width: 100%; margin-bottom: 20px;">
                <el-table-column prop="id" label="赛程ID" width="80" />
                <el-table-column label="对阵队伍" width="300">
                  <template #default="scope">
                    <span>{{ getTeamName(scope.row.team1_id) }} vs {{ getTeamName(scope.row.team2_id) }}</span>
                  </template>
                </el-table-column>
                <el-table-column prop="match_time" label="比赛时间" width="200" />
                <el-table-column prop="status" label="状态" width="100" />
              </el-table>
              
              <h4>积分排名</h4>
              <el-table :data="eventQueryResult.scores" style="width: 100%;">
                <el-table-column prop="ranking" label="排名" width="80" />
                <el-table-column label="队伍名称" width="200">
                  <template #default="scope">
                    <span>{{ getTeamName(scope.row.team_id) }}</span>
                  </template>
                </el-table-column>
                <el-table-column prop="points" label="积分" width="100" />
              </el-table>
            </div>
          </div>
        </el-tab-pane>
        
        <el-tab-pane label="按队伍查询" name="byTeam">
          <div class="query-section">
            <el-form :model="teamQueryForm" :inline="true" class="demo-form-inline">
              <el-form-item label="队伍">
                <el-select v-model="teamQueryForm.team_id" placeholder="请选择队伍">
                  <el-option
                    v-for="team in teams"
                    :key="team.id"
                    :label="team.name"
                    :value="team.id"
                  />
                </el-select>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="queryByTeam">查询</el-button>
              </el-form-item>
            </el-form>
            
            <div v-if="teamQueryResult" class="query-result">
              <h4>参赛赛程</h4>
              <el-table :data="teamQueryResult.schedules" style="width: 100%; margin-bottom: 20px;">
                <el-table-column prop="id" label="赛程ID" width="80" />
                <el-table-column label="比赛项目" width="120">
                  <template #default="scope">
                    <span>{{ getEventName(scope.row.event_id) }}</span>
                  </template>
                </el-table-column>
                <el-table-column label="对阵队伍" width="300">
                  <template #default="scope">
                    <span>
                      {{ scope.row.team1_id === teamQueryForm.team_id ? 
                        `vs ${getTeamName(scope.row.team2_id)}` : 
                        `${getTeamName(scope.row.team1_id)} vs` 
                      }}
                    </span>
                  </template>
                </el-table-column>
                <el-table-column prop="match_time" label="比赛时间" width="200" />
                <el-table-column prop="status" label="状态" width="100" />
              </el-table>
              
              <h4>积分情况</h4>
              <el-table :data="teamQueryResult.scores" style="width: 100%;">
                <el-table-column label="比赛项目" width="150">
                  <template #default="scope">
                    <span>{{ getEventName(scope.row.event_id) }}</span>
                  </template>
                </el-table-column>
                <el-table-column prop="points" label="积分" width="100" />
                <el-table-column prop="ranking" label="排名" width="100" />
              </el-table>
            </div>
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const activeTab = ref('byEvent')
const events = ref<any[]>([])
const teams = ref<any[]>([])
const eventQueryForm = ref({ event_id: null })
const teamQueryForm = ref({ team_id: null })
const eventQueryResult = ref<any>(null)
const teamQueryResult = ref<any>(null)

const fetchEvents = async () => {
  try {
    const response = await axios.get('/api/events')
    if (response.data.success) {
      events.value = response.data.data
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

const queryByEvent = async () => {
  if (!eventQueryForm.value.event_id) {
    ElMessage.warning('请选择比赛项目')
    return
  }
  
  try {
    const response = await axios.get(`/api/query/by_event/${eventQueryForm.value.event_id}`)
    if (response.data.success) {
      eventQueryResult.value = response.data.data
    } else {
      ElMessage.error(response.data.message || '查询失败')
    }
  } catch (error) {
    console.error('查询失败:', error)
    ElMessage.error('查询失败')
  }
}

const queryByTeam = async () => {
  if (!teamQueryForm.value.team_id) {
    ElMessage.warning('请选择队伍')
    return
  }
  
  try {
    const response = await axios.get(`/api/query/by_team/${teamQueryForm.value.team_id}`)
    if (response.data.success) {
      teamQueryResult.value = response.data.data
    } else {
      ElMessage.error(response.data.message || '查询失败')
    }
  } catch (error) {
    console.error('查询失败:', error)
    ElMessage.error('查询失败')
  }
}

const getEventName = (id: number) => {
  if (!id) return ''
  const event = events.value.find(e => e.id === id)
  return event ? event.name : id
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
.query {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.query-section {
  margin-top: 20px;
}

.demo-form-inline {
  margin-bottom: 20px;
}

.query-result {
  margin-top: 20px;
}

.query-result h4 {
  margin: 0 0 15px 0;
  color: #303133;
}
</style>
