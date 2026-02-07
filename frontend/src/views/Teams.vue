<template>
  <div class="teams">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>队伍管理</span>
          <el-button type="primary" @click="openAddDialog">添加队伍</el-button>
        </div>
      </template>
      <el-table :data="teams" style="width: 100%">
        <el-table-column prop="id" label="队伍ID" width="80" />
        <el-table-column prop="name" label="队伍名称" />
        <el-table-column prop="type" label="组队类型" width="120" />
        <el-table-column label="组成部门" width="200">
          <template #default="scope">
            <span>{{ formatDepartments(scope.row.departments) }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="创建时间" width="200" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteTeam(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加队伍对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加队伍"
      width="600px"
    >
      <el-form :model="form" :rules="rules" ref="formRef">
        <el-form-item label="队伍名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入队伍名称" />
        </el-form-item>
        <el-form-item label="组队类型" prop="type">
          <el-radio-group v-model="form.type">
            <el-radio label="单部门">单部门</el-radio>
            <el-radio label="联合">联合</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="组成部门" prop="departments">
          <el-select
            v-model="form.departments"
            multiple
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
      </el-form>
      <template #footer>
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitForm('formRef')">确定</el-button>
      </template>
    </el-dialog>

    <!-- 编辑队伍对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑队伍"
      width="600px"
    >
      <el-form :model="editForm" :rules="rules" ref="editFormRef">
        <el-form-item label="队伍名称" prop="name">
          <el-input v-model="editForm.name" placeholder="请输入队伍名称" />
        </el-form-item>
        <el-form-item label="组队类型" prop="type">
          <el-radio-group v-model="editForm.type">
            <el-radio label="单部门">单部门</el-radio>
            <el-radio label="联合">联合</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="组成部门" prop="departments">
          <el-select
            v-model="editForm.departments"
            multiple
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

const teams = ref<any[]>([])
const departments = ref<any[]>([])
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const formRef = ref<FormInstance>()
const editFormRef = ref<FormInstance>()

const form = ref({
  name: '',
  type: '单部门',
  departments: []
})

const editForm = ref({
  id: 0,
  name: '',
  type: '单部门',
  departments: []
})

const rules = {
  name: [
    { required: true, message: '请输入队伍名称', trigger: 'blur' }
  ],
  type: [
    { required: true, message: '请选择组队类型', trigger: 'change' }
  ],
  departments: [
    { required: true, message: '请选择组成部门', trigger: 'change' }
  ]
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

const formatDepartments = (departmentsStr: string) => {
  try {
    const deptIds = JSON.parse(departmentsStr)
    const deptNames = deptIds.map((id: number) => {
      const dept = departments.value.find(d => d.id === id)
      return dept ? dept.name : id
    })
    return deptNames.join(', ')
  } catch {
    return departmentsStr
  }
}

const openAddDialog = () => {
  form.value.name = ''
  form.value.type = '单部门'
  form.value.departments = []
  addDialogVisible.value = true
}

const openEditDialog = (row: any) => {
  editForm.value.id = row.id
  editForm.value.name = row.name
  editForm.value.type = row.type
  try {
    editForm.value.departments = JSON.parse(row.departments)
  } catch {
    editForm.value.departments = []
  }
  editDialogVisible.value = true
}

const submitForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await formRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.post('/api/teams', {
          name: form.value.name,
          type: form.value.type,
          departments: form.value.departments
        })
        if (response.data.success) {
          ElMessage.success('添加队伍成功')
          addDialogVisible.value = false
          fetchTeams()
        } else {
          ElMessage.error(response.data.message || '添加队伍失败')
        }
      } catch (error) {
        console.error('添加队伍失败:', error)
        ElMessage.error('添加队伍失败')
      }
    }
  })
}

const submitEditForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await editFormRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.put(`/api/teams/${editForm.value.id}`, {
          name: editForm.value.name,
          type: editForm.value.type,
          departments: editForm.value.departments
        })
        if (response.data.success) {
          ElMessage.success('编辑队伍成功')
          editDialogVisible.value = false
          fetchTeams()
        } else {
          ElMessage.error(response.data.message || '编辑队伍失败')
        }
      } catch (error) {
        console.error('编辑队伍失败:', error)
        ElMessage.error('编辑队伍失败')
      }
    }
  })
}

const deleteTeam = async (id: number) => {
  try {
    const response = await axios.delete(`/api/teams/${id}`)
    if (response.data.success) {
      ElMessage.success('删除队伍成功')
      fetchTeams()
    } else {
      ElMessage.error(response.data.message || '删除队伍失败')
    }
  } catch (error) {
    console.error('删除队伍失败:', error)
    ElMessage.error('删除队伍失败')
  }
}

onMounted(() => {
  fetchTeams()
  fetchDepartments()
})
</script>

<style scoped>
.teams {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
