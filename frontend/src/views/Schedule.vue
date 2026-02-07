<template>
  <div class="schedule">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>赛程安排</span>
          <el-button type="primary" @click="openAddDialog">添加赛程</el-button>
        </div>
      </template>
      <el-table :data="schedules" style="width: 100%">
        <el-table-column prop="id" label="赛程ID" width="80" />
        <el-table-column label="比赛项目" width="120">
          <template #default="scope">
            <span>{{ getEventName(scope.row.event_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column label="对阵队伍" width="300">
          <template #default="scope">
            <span>{{ getTeamName(scope.row.team1_id) }} vs {{ getTeamName(scope.row.team2_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="match_time" label="比赛时间" width="200" />
        <el-table-column prop="status" label="状态" width="100" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteSchedule(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加赛程对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加赛程"
      width="600px"
    >
      <el-form :model="form" :rules="rules" ref="formRef">
        <el-form-item label="比赛项目" prop="event_id">
          <el-select
            v-model="form.event_id"
            placeholder="请选择比赛项目"
            style="width: 100%"
          >
            <el-option
              v-for="event in events"
              :key="event.id"
              :label="event.name"
              :value="event.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="队伍1" prop="team1_id">
          <el-select
            v-model="form.team1_id"
            placeholder="请选择队伍"
            style="width: 100%"
          >
            <el-option
              v-for="team in teams"
              :key="team.id"
              :label="team.name"
              :value="team.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="队伍2" prop="team2_id">
          <el-select
            v-model="form.team2_id"
            placeholder="请选择队伍"
            style="width: 100%"
          >
            <el-option
              v-for="team in teams"
              :key="team.id"
              :label="team.name"
              :value="team.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="比赛时间" prop="match_time">
          <el-date-picker
            v-model="form.match_time"
            type="datetime"
            placeholder="请选择比赛时间"
            style="width: 100%"
            format="YYYY-MM-DD HH:mm"
            value-format="YYYY-MM-DD HH:mm:ss"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitForm('formRef')">确定</el-button>
      </template>
    </el-dialog>

    <!-- 编辑赛程对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑赛程"
      width="600px"
    >
      <el-form :model="editForm" :rules="rules" ref="editFormRef">
        <el-form-item label="比赛项目" prop="event_id">
          <el-select
            v-model="editForm.event_id"
            placeholder="请选择比赛项目"
            style="width: 100%"
          >
            <el-option
              v-for="event in events"
              :key="event.id"
              :label="event.name"
              :value="event.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="队伍1" prop="team1_id">
          <el-select
            v-model="editForm.team1_id"
            placeholder="请选择队伍"
            style="width: 100%"
          >
            <el-option
              v-for="team in teams"
              :key="team.id"
              :label="team.name"
              :value="team.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="队伍2" prop="team2_id">
          <el-select
            v-model="editForm.team2_id"
            placeholder="请选择队伍"
            style="width: 100%"
          >
            <el-option
              v-for="team in teams"
              :key="team.id"
              :label="team.name"
              :value="team.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="比赛时间" prop="match_time">
          <el-date-picker
            v-model="editForm.match_time"
            type="datetime"
            placeholder="请选择比赛时间"
            style="width: 100%"
            format="YYYY-MM-DD HH:mm"
            value-format="YYYY-MM-DD HH:mm:ss"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select
            v-model="editForm.status"
            placeholder="请选择状态"
            style="width: 100%"
          >
            <el-option label="未开始" value="未开始" />
            <el-option label="进行中" value="进行中" />
            <el-option label="已结束" value="已结束" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitEditForm('editFormRef')">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'
import type { FormInstance } from 'element-plus'

const schedules = ref<any[]>([])
const events = ref<any[]>([])
const teams = ref<any[]>([])
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const formRef = ref<FormInstance>()
const editFormRef = ref<FormInstance>()

const form = ref({
  event_id: null,
  team1_id: null,
  team2_id: null,
  match_time: ''
})

const editForm = ref({
  id: 0,
  event_id: null,
  team1_id: null,
  team2_id: null,
  match_time: '',
  status: '未开始'
})

const rules = {
  event_id: [
    { required: true, message: '请选择比赛项目', trigger: 'change' }
  ],
  team1_id: [
    { required: true, message: '请选择队伍1', trigger: 'change' }
  ],
  team2_id: [
    { required: true, message: '请选择队伍2', trigger: 'change' }
  ],
  match_time: [
    { required: true, message: '请选择比赛时间', trigger: 'change' }
  ]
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

const openAddDialog = () => {
  form.value.event_id = null
  form.value.team1_id = null
  form.value.team2_id = null
  form.value.match_time = ''
  addDialogVisible.value = true
}

const openEditDialog = (row: any) => {
  editForm.value.id = row.id
  editForm.value.event_id = row.event_id
  editForm.value.team1_id = row.team1_id
  editForm.value.team2_id = row.team2_id
  editForm.value.match_time = row.match_time
  editForm.value.status = row.status
  editDialogVisible.value = true
}

const submitForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await formRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.post('/api/schedules', form.value)
        if (response.data.success) {
          ElMessage.success('添加赛程成功')
          addDialogVisible.value = false
          fetchSchedules()
        } else {
          ElMessage.error(response.data.message || '添加赛程失败')
        }
      } catch (error) {
        console.error('添加赛程失败:', error)
        ElMessage.error('添加赛程失败')
      }
    }
  })
}

const submitEditForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await editFormRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.put(`/api/schedules/${editForm.value.id}`, {
          event_id: editForm.value.event_id,
          team1_id: editForm.value.team1_id,
          team2_id: editForm.value.team2_id,
          match_time: editForm.value.match_time,
          status: editForm.value.status
        })
        if (response.data.success) {
          ElMessage.success('编辑赛程成功')
          editDialogVisible.value = false
          fetchSchedules()
        } else {
          ElMessage.error(response.data.message || '编辑赛程失败')
        }
      } catch (error) {
        console.error('编辑赛程失败:', error)
        ElMessage.error('编辑赛程失败')
      }
    }
  })
}

const deleteSchedule = async (id: number) => {
  try {
    const response = await axios.delete(`/api/schedules/${id}`)
    if (response.data.success) {
      ElMessage.success('删除赛程成功')
      fetchSchedules()
    } else {
      ElMessage.error(response.data.message || '删除赛程失败')
    }
  } catch (error) {
    console.error('删除赛程失败:', error)
    ElMessage.error('删除赛程失败')
  }
}

onMounted(() => {
  fetchSchedules()
  fetchEvents()
  fetchTeams()
})
</script>

<style scoped>
.schedule {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
