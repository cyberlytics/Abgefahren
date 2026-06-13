<script setup>

import { computed } from 'vue'

const props = defineProps({
  rank: Number,
  name: String,
  won_bets: Number,
  won_coins: Number,
  player_name: String,
})

const border_win = computed(() => {
  if (props.rank == 1) return 'border-[var(--color-gold-dim)]'
  else if (props.rank == 2) return 'border-[var(--color-silver)]'
  else if (props.rank == 3) return 'border-[var(--color-bronze)]'
  else if (props.player_name === props.name) return 'border-fg-primary'
  else return 'border-border mb-[-2px]'
})

const bg_player = computed(() => {
  if (props.player_name === props.name) return 'bg-(--color-background) sticky top-[calc(var(--main-margin-top)+42px)]  bottom-[calc(var(--main-margin-bottom)+1rem)] sm:bottom-[calc(var(--main-margin-bottom-sm)+1rem)]'
  else return 'bg-surface'
})

const border_r_win = computed(() => {
  if (props.rank == 1) return 'border-r-[var(--color-gold-dim)]'
  else if (props.rank == 2) return 'border-r-[var(--color-silver)]'
  else if (props.rank == 3) return 'border-r-[var(--color-bronze)]'
  else return 'border-r-border'
})
</script>

<template>
  <div class="border-2 flex items-stretch" :class="bg_player, border_win">
    <div class="border-r-2 p-2 font-mono sm:w-[85px] w-[56px] flex justify-end items-center" :class="border_r_win">#{{rank}}</div>
    <div class="border-r-2 p-2 w-full sm:max-w-[calc(100vw-90px*2-85px-32px) max-w-[calc(100vw-60px*2-56px-32px)] items-center break-words" :class="border_r_win">{{name}}</div>
    <div class="border-r-2 p-2 sm:w-[90px] w-[60px] flex justify-end items-center" :class="border_r_win">{{won_bets}}</div>
    <div class="p-2 sm:w-[90px] w-[60px] flex justify-end items-center">{{won_coins}}</div>
  </div>
</template>

<style scoped>
div {
  font-size: var(--text-sm);
}

</style>