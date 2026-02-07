<template>
  <div class="app">
    <el-container style="height: 100vh;">
      <el-header style="background-color: #409EFF; color: white; text-align: center; line-height: 60px;">
        <h1>羽毛球团体赛管理系统</h1>
      </el-header>
      <el-container>
        <el-aside width="200px" style="background-color: #f0f2f5;">
          <el-menu
            :default-active="activeMenu"
            class="el-menu-vertical-demo"
            @select="handleMenuSelect"
          >
            <el-menu-item index="home">
              <template #title>
                <span>首页</span>
              </template>
            </el-menu-item>
            <el-sub-menu index="team">
              <template #title>
                <span>参赛队伍管理</span>
              </template>
              <el-menu-item index="departments">部门管理</el-menu-item>
              <el-menu-item index="teams">队伍管理</el-menu-item>
              <el-menu-item index="players">人员管理</el-menu-item>
            </el-sub-menu>
            <el-menu-item index="schedule">
              <template #title>
                <span>赛程安排</span>
              </template>
            </el-menu-item>
            <el-menu-item index="score">
              <template #title>
                <span>比分记录</span>
              </template>
            </el-menu-item>
            <el-menu-item index="ranking">
              <template #title>
                <span>成绩统计</span>
              </template>
            </el-menu-item>
            <el-menu-item index="query">
              <template #title>
                <span>数据查询</span>
              </template>
            </el-menu-item>
          </el-menu>
        </el-aside>
        <el-main style="background-color: #fafafa;">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const activeMenu = ref('home')

const handleMenuSelect = (key: string) => {
  activeMenu.value = key
  switch (key) {
    case 'home':
      router.push('/')
      break
    case 'departments':
      router.push('/departments')
      break
    case 'teams':
      router.push('/teams')
      break
    case 'players':
      router.push('/players')
      break
    case 'schedule':
      router.push('/schedule')
      break
    case 'score':
      router.push('/score')
      break
    case 'ranking':
      router.push('/ranking')
      break
    case 'query':
      router.push('/query')
      break
  }
}

onMounted(() => {
  const path = route.path
  if (path === '/') {
    activeMenu.value = 'home'
  } else if (path === '/departments') {
    activeMenu.value = 'departments'
  } else if (path === '/teams') {
    activeMenu.value = 'teams'
  } else if (path === '/players') {
    activeMenu.value = 'players'
  } else if (path === '/schedule') {
    activeMenu.value = 'schedule'
  } else if (path === '/score') {
    activeMenu.value = 'score'
  } else if (path === '/ranking') {
    activeMenu.value = 'ranking'
  } else if (path === '/query') {
    activeMenu.value = 'query'
  }
})
</script>

<style scoped>
.app {
  font-family: Arial, sans-serif;
}
</style>
