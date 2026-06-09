<script setup>

import {useUserStore} from "@/main.js";
import {onMounted} from "vue";

const userStore = useUserStore()

onMounted(async () => {
  await userStore.fetchCurrent();
})

</script>

<template>

  <h1 class="text-xl font-bold text-fg-secondary">Place a new <span class="underline decoration-2 decoration-gold">counter</span> bet</h1>

  <div class="border bg-success-bg border-success p-4 rounded-xl flex items-center gap-4 sticky top-19">
    <div class="rounded-full border text-success-fg size-10 flex justify-center items-center font-mono text-xl font-black"><span>c</span></div>
    <p class="flex-1">Spent on counter bets</p>
    <span class="text-lg font-mono">{{ userStore.current.counter_bets_spend_coins }}/20</span>
  </div>

  <div class="border bg-warning-bg border-warning text-warning-fg p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>!</span></div>
    <p class="flex-1">No bets available to counter bet on.</p>
  </div>
</template>

<style scoped>

</style>