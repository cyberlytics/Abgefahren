<script setup>

import LeaderboardItem from "@/components/LeaderboardItem.vue";
import {useLeaderboardStore, useUserStore} from "@/main.js";
import {computed, onMounted} from "vue";

const userStore = useUserStore()
const leaderboardStore = useLeaderboardStore()

const player_name = computed(() => (userStore.current.username), )
const items = computed(() => (leaderboardStore.leaderboard), )

onMounted(async () => {
  await userStore.fetchCurrent();
  await leaderboardStore.fetchLeaderboard();
})

</script>

<template>


  <h1 class="text-xl font-bold text-fg-secondary uppercase">Daily Leaderboard</h1>

  <div>
    <LeaderboardItem v-for="(item, index) in items" :key="index"
        :rank="item.rank"
        :name="item.name"
        :won_bets="item.won_bets"
        :won_coins="item.won_coins"
        :player_name="player_name"
    />
  </div>
</template>

<style scoped>

</style>