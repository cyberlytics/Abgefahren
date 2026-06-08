<script setup>

import LeaderboardItem from "@/components/LeaderboardItem.vue";

const items = [
  { rank: 1, name: "Neil Amstrong", won_bets: 100, won_coins: 500, },
  { rank: 2, name: "Karel z Luxembursky", won_bets: 100, won_coins: 500, },
  { rank: 3, name: "Mykos Mausos", won_bets: 100, won_coins: 500, },
  { rank: 4, name: "Kaiser Franz Josef der zweite von Habsburg", won_bets: 100, won_coins: 500, },
  { rank: 5, name: "Valentino Rossi", won_bets: 100, won_coins: 500, },
  { rank: 6, name: "Horatio Nelson", won_bets: 100, won_coins: 500,},
  { rank: 7, name: "Queen Elizabeth II", won_bets: 100, won_coins: 500, },
  { rank: 8, name: "Angela Merkel", won_bets: 100, won_coins: 500, },
  { rank: 9, name: "Winston Churchill", won_bets: 100, won_coins: 500, },
  { rank: 10, name: "Rutger Bregman", won_bets: 100, won_coins: 500, },
  { rank: 11, name: "Jan Žižka", won_bets: 100, won_coins: 500, },
  { rank: 12, name: "Rayan Winklapur", won_bets: 100, won_coins: 500, },
  { rank: 13, name: "This very long name which hopefully has to be broken multiple times", won_bets: 100, won_coins: 500, },
]

const player_name = "Valentino Rossi"
</script>

<template>

  <h2 class="text-fg-primary mb-4 uppercase text-sm tracking-widest" >
    Daily Leaderboard
  </h2>
  <div v-for="(item, index) in items" :key="index">
    <LeaderboardItem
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