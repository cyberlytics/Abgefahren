<script setup>

import BetCard from "@/components/BetCard.vue";
import {useBetStore} from "@/main.js";
import {onMounted} from "vue";

const betStore = useBetStore();

onMounted(async () => {
  await betStore.fetchBets();
});

</script>

<template>
  <h1 class="text-xl font-bold text-fg-secondary">Open bets</h1>

  <BetCard v-for="open in betStore.openBets"
           :connection="open.connection"
           :bet="{ prediction: open.bet.betType, wager: open.bet.stake }"
           mode="placed"/>

  <h1 class="text-xl font-bold text-fg-secondary">Resolved bets</h1>

  <BetCard v-for="resolved in betStore.resolvedBets"
           :connection="resolved.connection"
           :bet="{ prediction: resolved.bet.betType, wager: resolved.bet.stake }"
           :winnings="resolved.bet.result === 'WON' ? resolved.bet.stake * 2 : 0"
           mode="resolved"/>
</template>

<style scoped>

</style>