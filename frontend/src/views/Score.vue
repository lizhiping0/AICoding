<template>
  <div class="score">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>比分记录</span>
          <el-button type="primary" @click="openAddDialog">添加比赛记录</el-button>
        </div>
      </template>
      <el-table :data="matchRecords" style="width: 100%">
        <el-table-column prop="id" label="记录ID" width="80" />
        <el-table-column label="赛程信息" width="400">
          <template #default="scope">
            <div>
              <div>{{ getScheduleInfo(scope.row.schedule_id) }}</div>
              <div style="font-size: 12px; color: #909399; margin-top: 4px;">
                第1局: {{ scope.row.game1_team1 }} - {{ scope.row.game1_team2 }} | 
                第2局: {{ scope.row.game2_team1 }} - {{ scope.row.game2_team2 }} | 
                第3局: {{ scope.row.game3_team1 }} - {{ scope.row.game3_team2 }}
              </div>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="获胜队伍" width="150">
          <template #default="scope">
            <span>{{ getTeamName(scope.row.winner_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="记录时间" width="200" />
      </el-table>
    </el-card>

    <!-- 添加比赛记录对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加比赛记录"
      width="700px"
    >
      <el-form :model="form" :rules="rules" ref="formRef">
        <el-form-item label="选择赛程" prop="schedule_id">
          <el-select
            v-model="form.schedule_id"
            placeholder="请选择赛程"
            style="width: 100%"
            @change="handleScheduleChange"
          >
            <el-option
              v-for="schedule in schedules"
              :key="schedule.id"
              :label="`${getEventName(schedule.event_id)}: ${getTeamName(schedule.team1_id)} vs ${getTeamName(schedule.team2_id)}`"
              :value="schedule.id"
            />
          </el-select>
        </el-form-item>
        <div v-if="selectedSchedule" class="match-info">
          <h4>比赛信息</h4>
          <p>{{ getEventName(selectedSchedule.event_id) }}: {{ getTeamName(selectedSchedule.team1_id) }} vs {{ getTeamName(selectedSchedule.team2_id) }}</p>
        </div>
        <el-form-item label="第1局比分">
          <el-row :gutter="20">
            <el-col :span="10">
              <el-input-number v-model="form.game1_team1" :min="0" :max="30" placeholder="队伍1得分" />
            </el-col>
            <el-col :span="4" style="text-align: center; line-height: 32px;">
              <span>:</span>
            </el-col>
            <el-col :span="10">
              <el-input-number v-model="form.game1_team2" :min="0" :max="30" placeholder="队伍2得分" />
            </el-col>
          </el-row>
        </el-form-item>
        <el-form-item label="第2局比分">
          <el-row :gutter="20">
            <el-col :span="10">
              <el-input-number v-model="form.game2_team1" :min="0" :max="30" placeholder="队伍1得分" />
            </el-col>
            <el-col :span="4" style="text-align: center; line-height: 32px;">
              <span>:</span>
            </el-col>
            <el-col :span="10">
              <el-input-number v-model="form.game2_team2" :min="0" :max="30" placeholder="队伍2得分" />
            </el-col>
          </el-row>
        </el-form-item>
        <el-form-item label="第3局比分" v-if="needThirdGame">
          <el-row :gutter="20">
            <el-col :span="10">
              <el-input-number v-model="form.game3_team1" :min="0" :max="30" placeholder="队伍1得分" />
            </el-col>
            <el-col :span="4" style="text-align: center; line-height: 32px;">
              <span>:</span>
            </el-col>
            <el-col :span="10">
              <el-input-number v-model="form.game3_team2" :min="0" :max="30" placeholder="队伍2得分" />
            </el-col>
          </el-row>
        </el-form-item>
        <el-form-item label="获胜队伍" prop="winner_id">
          <el-select
            v-model="form.winner_id"
            placeholder="请选择获胜队伍"
            style="width: 100%"
          >
            <el-option
              v-for="team in matchTeams"
              :key="team.id"
              :label="team.name"
              :value="team.id"
            />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitForm('formRef')">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const matchRecords = ref<any[]>([])
const schedules = ref<any[]>([])
const events = ref<any[]>([])
const teams = ref<any[]>([])
const addDialogVisible = ref(false)
const formRef = ref<FormInstance>()
const selectedSchedule = ref<any>(null)

const form = ref({
  schedule_id: null,
  game1_team1: 0,
  game1_team2: 0,
  game2_team1: 0,
  game2_team2: 0,
  game3_team1: 0,
  game3_team2: 0,
  winner_id: null
})

const rules = {
  schedule_id: [
    { required: true, message: '请选择赛程', trigger: 'change' }
  ],
  winner_id: [
    { required: true, message: '请选择获胜队伍', trigger: 'change' }
  ]
}

const needThirdGame = computed(() => {
  const game1Winner = form.value.game1_team1 > form.value.game1_team2
  const game2Winner = form.value.game2_team1 > form.value.game2_team2
  return game1Winner !== game2Winner
})

const matchTeams = computed(() => {
  if (!selectedSchedule.value) return []
  return teams.value.filter(team => 
    team.id === selectedSchedule.value.team1_id || team.id === selectedSchedule.value.team2_id
  )
})

const fetchMatchRecords = async () => {
  try {
    const response = await axios.get('/api/match_records')
    if (response.data.success) {
      matchRecords.value = response.data.data
    }
  } catch (error) {
    console.error('获取比赛记录失败:', error)
    ElMessage.error('获取比赛记录失败')
  }
}

const fetchSchedules = async () => {
  try {
    const response = await axios.get('/api/schedules')
    if (response.data.success) {
      schedules.value = response.data.data
    }
  } catch (error) {
    console.error('获取赛程列表失败:', error)
    ElMessage.error('获取赛程列表失败')
  }
}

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

const getScheduleInfo = (scheduleId: number) => {
  const schedule = schedules.value.find(s => s.id === scheduleId)
  if (!schedule) return `赛程 ${scheduleId}`
  return `${getEventName(schedule.event_id)}: ${getTeamName(schedule.team1_id)} vs ${getTeamName(schedule.team2_id)}`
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

const handleScheduleChange = (scheduleId: number) => {
  selectedSchedule.value = schedules.value.find(s => s.id === scheduleId)
  form.value.winner_id = null
}

const openAddDialog = () => {
  form.value.schedule_id = null
  form.value.game1_team1 = 0
  form.value.game1_team2 = 0
  form.value.game2_team1 = 0
  form.value.game2_team2 = 0
  form.value.game3_team1 = 0
  form.value.game3_team2 = 0
  form.value.winner_id = null
  selectedSchedule.value = null
  addDialogVisible.value = true
}

const submitForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await formRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.post('/api/match_records', form.value)
        if (response.data.success) {
          ElMessage.success('添加比赛记录成功')
          addDialogVisible.value = false
          fetchMatchRecords()
          // 刷新赛程状态
          fetchSchedules()
        } else {
          ElMessage.error(response.data.message || '添加比赛记录失败')
        }
      } catch (error) {
        console.error('添加比赛记录失败:', error)
        ElMessage.error('添加比赛记录失败')
      }
    }
  })
}

onMounted(() => {
  fetchMatchRecords()
  fetchSchedules()
  fetchEvents()
  fetchTeams()
})
</script>

<style scoped>
.score {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.match-info {
  margin: 20px 0;
  padding: 10px;
  background-color: #f5f7fa;
  border-radius: 4px;
}

.match-info h4 {
  margin: 0 0 10px 0;
  color: #303133;
}

.match-info p {
  margin: 0;
  color: #606266;
}
</style>
