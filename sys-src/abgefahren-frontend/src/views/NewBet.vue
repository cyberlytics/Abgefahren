<script setup>

import BetCard from "@/components/BetCard.vue";
import {useConnectionStore, useUserStore} from "@/main.js";
import {onMounted, reactive, useTemplateRef} from "vue";

const dialog = useTemplateRef('dialog')

const connectionStore = useConnectionStore();
const userStore = useUserStore();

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

function onClose() {
  if (dialogModel.confirmed) {
    console.log(`Confirmed bet for ${dialogModel.connection.line} with ${dialogModel.bet.type} and amount ${dialogModel.bet.amount}`);
    connectionStore.dropConnection(dialogModel.connection);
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
  <h1 class="text-xl font-bold text-fg-secondary">Place a new bet</h1>

  <div v-if="connectionStore.noConnections" class="border bg-warning-bg border-warning text-warning-fg p-4 rounded-xl flex items-center gap-4">
    <div class="rounded-full border size-10 flex justify-center items-center font-mono text-xl font-black"><span>!</span></div>
    <p class="flex-1">No connections available to bet on.</p>
  </div>

  <BetCard v-for="connection in connectionStore.bettableConnections"
           :connection="connection"
           mode="browse"
           @delayed="c => onPlacing(c, 'delayed')"
           @on_time="c => onPlacing(c, 'on_time')"/>

  <dialog ref="dialog" @close="onClose()" class="w-full max-w-md bg-surface text-fg-primary m-auto mb-0 rounded-t-4xl border border-border animate-slide-in">
    <form method="dialog" class="flex justify-evenly items-center my-10">
      <button @click="dialogModel.confirmed = true">Confirm</button>
      <button>Cancel</button>
    </form>
  </dialog>
</template>

<style scoped>

</style>