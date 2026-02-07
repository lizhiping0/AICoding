<template>
  <div class="departments">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>部门管理</span>
          <el-button type="primary" @click="openAddDialog">添加部门</el-button>
        </div>
      </template>
      <el-table :data="departments" style="width: 100%">
        <el-table-column prop="id" label="部门ID" width="80" />
        <el-table-column prop="name" label="部门名称" />
        <el-table-column prop="create_time" label="创建时间" width="200" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="scope">
            <el-button type="primary" size="small" @click="openEditDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteDepartment(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 添加部门对话框 -->
    <el-dialog
      v-model="addDialogVisible"
      title="添加部门"
      width="500px"
    >
      <el-form :model="form" :rules="rules" ref="formRef">
        <el-form-item label="部门名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入部门名称" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="addDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitForm('formRef')">确定</el-button>
      </template>
    </el-dialog>

    <!-- 编辑部门对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑部门"
      width="500px"
    >
      <el-form :model="editForm" :rules="rules" ref="editFormRef">
        <el-form-item label="部门名称" prop="name">
          <el-input v-model="editForm.name" placeholder="请输入部门名称" />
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

const departments = ref<any[]>([])
const addDialogVisible = ref(false)
const editDialogVisible = ref(false)
const formRef = ref<FormInstance>()
const editFormRef = ref<FormInstance>()

const form = ref({
  name: ''
})

const editForm = ref({
  id: 0,
  name: ''
})

const rules = {
  name: [
    { required: true, message: '请输入部门名称', trigger: 'blur' }
  ]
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

const openAddDialog = () => {
  form.value.name = ''
  addDialogVisible.value = true
}

const openEditDialog = (row: any) => {
  editForm.value.id = row.id
  editForm.value.name = row.name
  editDialogVisible.value = true
}

const submitForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await formRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.post('/api/departments', form.value)
        if (response.data.success) {
          ElMessage.success('添加部门成功')
          addDialogVisible.value = false
          fetchDepartments()
        } else {
          ElMessage.error(response.data.message || '添加部门失败')
        }
      } catch (error) {
        console.error('添加部门失败:', error)
        ElMessage.error('添加部门失败')
      }
    }
  })
}

const submitEditForm = async (formEl: FormInstance | string) => {
  if (!formEl) return
  await editFormRef.value?.validate(async (valid, fields) => {
    if (valid) {
      try {
        const response = await axios.put(`/api/departments/${editForm.value.id}`, {
          name: editForm.value.name
        })
        if (response.data.success) {
          ElMessage.success('编辑部门成功')
          editDialogVisible.value = false
          fetchDepartments()
        } else {
          ElMessage.error(response.data.message || '编辑部门失败')
        }
      } catch (error) {
        console.error('编辑部门失败:', error)
        ElMessage.error('编辑部门失败')
      }
    }
  })
}

const deleteDepartment = async (id: number) => {
  try {
    const response = await axios.delete(`/api/departments/${id}`)
    if (response.data.success) {
      ElMessage.success('删除部门成功')
      fetchDepartments()
    } else {
      ElMessage.error(response.data.message || '删除部门失败')
    }
  } catch (error) {
    console.error('删除部门失败:', error)
    ElMessage.error('删除部门失败')
  }
}

onMounted(() => {
  fetchDepartments()
})
</script>

<style scoped>
.departments {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
