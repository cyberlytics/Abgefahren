<script setup>

import BetCard from "@/components/BetCard.vue";
import {useBetStore, useConnectionStore, useUserStore} from "@/main.js";
import {onMounted, reactive, useTemplateRef} from "vue";
import CoinPicker from "@/components/CoinPicker.vue";

const dialog = useTemplateRef('dialog')

const connectionStore = useConnectionStore();
const userStore = useUserStore();
const betStore = useBetStore();

const dialogModel = reactive({
  connection: {},
  bet: {
    type: "",
    amount: 1,
  },
  confirmed: false,
})

function initDialogModel(connection, bet) {
  dialogModel.connection = connection;
  dialogModel.bet.type = bet;
  dialogModel.bet.amount = 1;
  dialogModel.confirmed = false;
}

function onPlacing(connection, bet) {
  console.log(`Placing a bet with ${bet} on`, connection.line);
  initDialogModel(connection, bet)
  dialog.value.showModal();
}

async function onClose() {
  if (dialogModel.confirmed) {
    console.log(`Confirmed bet for ${dialogModel.connection.line} with ${dialogModel.bet.type} and amount ${dialogModel.bet.amount}`);

    await betStore.placeBet(dialogModel.bet, dialogModel.connection.id)

    if (betStore.hasPlacedError) {
      setTimeout(() => betStore.resetPlacedError(), 5000)
    }
  }
  else {
    console.log('Bet not placed');
  }
}

onMounted(async () => {
  await connectionStore.fetchBettableConnections();
  await userStore.fetchCurrent();
})

</script>

<template>
  <h1 class="heading">Place a new bet</h1>

  <div v-if="betStore.hasPlacedError" class="sticky top-[calc(var(--main-margin-top)+1rem)] w-full max-w-104 border bg-error-bg border-error text-error-fg p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>!</span></div>
    <p class="flex-1">{{ betStore.placedError }}</p>
  </div>

  <div v-if="connectionStore.noConnections" class="border bg-warning-bg border-warning text-warning-fg p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>!</span></div>
    <p class="flex-1">No connections available to bet on.</p>
  </div>

  <BetCard v-for="connection in connectionStore.bettableConnections"
           :connection="connection"
           mode="browse"
           @delayed="c => onPlacing(c, 'LATE')"
           @on_time="c => onPlacing(c, 'ON_TIME')"/>

  <dialog ref="dialog" @close="onClose()" class="w-full max-w-md bg-surface text-fg-primary m-auto mb-0 rounded-t-4xl border border-border border-b-0 animate-slide-in backdrop:backdrop-brightness-75">
    <form method="dialog" class="flex flex-col justify-between items-stretch mx-4 mb-10 gap-2">
      <h2 class="-mx-4 py-4 px-6 bg-border uppercase text-lg text-fg-secondary font-bold tracking-wider">Place bet on {{ dialogModel.connection.line }}: {{ dialogModel.bet.type === "ON_TIME" ? "on time" : "delayed"}}</h2>
      <CoinPicker v-model:wager="dialogModel.bet.amount" :maximum="userStore.current.available_coins" />
      <div class="flex items-center mt-4 gap-4 justify-stretch">
        <button class="flex-1 px-3 py-1 bg-success text-fg-primary rounded-xl font-bold disabled:bg-success-bg disabled:font-light cursor-pointer disabled:cursor-default" @click="dialogModel.confirmed = true" :disabled="dialogModel.bet.amount === undefined">Confirm</button>
        <button class="flex-1 px-3 py-1 bg-error text-fg-primary rounded-xl font-bold cursor-pointer">Cancel</button>
      </div>
    </form>
  </dialog>
</template>

<style scoped>

</style>