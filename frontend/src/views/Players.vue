<template>
  <div class="players">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>人员管理</span>
          <el-button type="primary" @click="openAddDialog">添加人员</el-button>
        </div>
      </template>
      <el-table :data="players" style="width: 100%">
        <el-table-column prop="id" label="人员ID" width="80" />
        <el-table-column prop="name" label="姓名" />
        <el-table-column label="所属部门" width="150">
          <template #default="scope">
            <span>{{ getDepartmentName(scope.row.department_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column label="所属队伍" width="150">
          <template #default="scope">
            <span>{{ getTeamName(scope.row.team_id) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="创建时间" width="200" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deletePlayer(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加人员对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加人员"
      width="600px"
    >
      <el-form :model="form" :rules="rules" ref="formRef">
        <el-form-item label="姓名" prop="name">
          <el-input v-model="form.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="所属部门" prop="department_id">
          <el-select
            v-model="form.department_id"
            placeholder="请选择部门"
            style="width: 100%"
          >
            <el-option
              v-for="dept in departments"
              :key="dept.id"
              :label="dept.name"
              :value="dept.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="所属队伍" prop="team_id">
          <el-select
            v-model="form.team_id"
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
      </el-form>
      <template #footer>
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitForm('formRef')">确定</el-button>
      </template>
    </el-dialog>

    <!-- 编辑人员对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑人员"
      width="600px"
    >
      <el-form :model="editForm" :rules="rules" ref="editFormRef">
        <el-form-item label="姓名" prop="name">
          <el-input v-model="editForm.name" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="所属部门" prop="department_id">
          <el-select
            v-model="editForm.department_id"
            placeholder="请选择部门"
            style="width: 100%"
          >
            <el-option
              v-for="dept in departments"
              :key="dept.id"
              :label="dept.name"
              :value="dept.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="所属队伍" prop="team_id">
          <el-select
            v-model="editForm.team_id"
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

const players = ref<any[]>([])
const departments = ref<any[]>([])
const teams = ref<any[]>([])
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const formRef = ref<FormInstance>()
const editFormRef = ref<FormInstance>()

const form = ref({
  name: '',
  department_id: null,
  team_id: null
})

const editForm = ref({
  id: 0,
  name: '',
  department_id: null,
  team_id: null
})

const rules = {
  name: [
    { required: true, message: '请输入姓名', trigger: 'blur' }
  ]
}

const fetchPlayers = async () => {
  try {
    const response = await axios.get('/api/players')
    if (response.data.success) {
      players.value = response.data.data
    }
  } catch (error) {
    console.error('获取人员列表失败:', error)
    ElMessage.error('获取人员列表失败')
  }
}

const fetchDepartments = async () => {
  try {
    const response = await axios.get('/api/departments')
    if (response.data.success) {
      departments.value = response.data.data
    }
  } catch (error) {
    console.error('获取部门列表失败:', error)
    ElMessage.error('获取部门列表失败')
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

const getDepartmentName = (id: number) => {
  if (!id) return ''
  const dept = departments.value.find(d => d.id === id)
  return dept ? dept.name : id
}

const getTeamName = (id: number) => {
  if (!id) return ''
  const team = teams.value.find(t => t.id === id)
  return team ? team.name : id
}

const openAddDialog = () => {
  form.value.name = ''
  form.value.department_id = null
  form.value.team_id = null
  addDialogVisible.value = true
}

const openEditDialog = (row: any) => {
  editForm.value.id = row.id
  editForm.value.name = row.name
  editForm.value.department_id = row.department_id
  editForm.value.team_id = row.team_id
  editDialogVisible.value = true
}

const submitForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await formRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.post('/api/players', form.value)
        if (response.data.success) {
          ElMessage.success('添加人员成功')
          addDialogVisible.value = false
          fetchPlayers()
        } else {
          ElMessage.error(response.data.message || '添加人员失败')
        }
      } catch (error) {
        console.error('添加人员失败:', error)
        ElMessage.error('添加人员失败')
      }
    }
  })
}

const submitEditForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await editFormRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.put(`/api/players/${editForm.value.id}`, editForm.value)
        if (response.data.success) {
          ElMessage.success('编辑人员成功')
          editDialogVisible.value = false
          fetchPlayers()
        } else {
          ElMessage.error(response.data.message || '编辑人员失败')
        }
      } catch (error) {
        console.error('编辑人员失败:', error)
        ElMessage.error('编辑人员失败')
      }
    }
  })
}

const deletePlayer = async (id: number) => {
  try {
    const response = await axios.delete(`/api/players/${id}`)
    if (response.data.success) {
      ElMessage.success('删除人员成功')
      fetchPlayers()
    } else {
      ElMessage.error(response.data.message || '删除人员失败')
    }
  } catch (error) {
    console.error('删除人员失败:', error)
    ElMessage.error('删除人员失败')
  }
}

onMounted(() => {
  fetchPlayers()
  fetchDepartments()
  fetchTeams()
})
</script>

<style scoped>
.players {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
