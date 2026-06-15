<script setup>
import { RouterView } from "vue-router";
import {useUserStore} from "@/main.js";
import {onMounted} from "vue";

const userStore = useUserStore();

onMounted(async () => {
  await userStore.fetchCurrent()
})
</script>

<template>
  <RouterView name="header" class="fixed w-full z-50 top-0 h-15"/>
  <main class="mt-(--main-margin-top) mb-(--main-margin-bottom) sm:mb-(--main-margin-bottom-sm) p-4 w-full max-w-md flex flex-col flex-1 gap-4">
    <RouterView />
  </main>
  <RouterView name="footer" class="fixed z-40 mb-0 sm:mb-4 w-full -translate-x-1/2 left-1/2 bg-vgn max-w-lg bottom-0 h-15" />
</template>

<style scoped>
</style>