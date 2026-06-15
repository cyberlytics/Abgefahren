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
  <h1 class="heading">Open bets</h1>

  <BetCard v-for="open in betStore.openBets"
           :connection="open.connection"
           :bet="{ prediction: open.bet.bet_type, wager: open.bet.stake_coins }"
           mode="placed"/>

  <div v-if="betStore.openBets.length <= 0" class="border bg-surface border-border text-fg-secondary p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>i</span></div>
    <p class="flex-1">No open bets.</p>
  </div>

  <h1 class="heading">Resolved bets</h1>

  <BetCard v-for="resolved in betStore.resolvedBets"
           :connection="resolved.connection"
           :bet="{ prediction: resolved.bet.bet_type, wager: resolved.bet.stake_coins }"
           :winnings="resolved.bet.result === 'WON' ? resolved.bet.stake_coins * 2 : 0"
           mode="resolved"/>

  <div v-if="betStore.resolvedBets.length <= 0" class="border bg-surface border-border text-fg-secondary p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>i</span></div>
    <p class="flex-1">No resolved bets.</p>
  </div>
</template>

<style scoped>

</style>