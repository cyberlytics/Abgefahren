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

    <div class="border-2 flex items-stretch sticky top-[calc(var(--main-margin-top))] bg-surface mb-5">
      <div class="border-r-2 p-2 sm:w-[85px] w-[56px] flex justify-end items-center">Rank</div>
      <div class="border-r-2 p-2 w-full sm:max-w-[calc(100vw-90px*2-85px-32px)] max-w-[calc(100vw-60px*2-56px-32px)] items-center">Name</div>
      <div class="border-r-2 p-2 sm:w-[90px] w-[60px] flex justify-end items-center">Wins</div>
      <div class="p-2 sm:w-[90px] w-[60px] flex justify-end items-center">Coins</div>
    </div>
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