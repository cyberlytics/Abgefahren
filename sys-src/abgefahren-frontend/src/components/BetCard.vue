<script setup>
/**
 * BetCard - central betting card component
 *
 * Props:
 *   mode: 'browse' | 'placed' | 'resolved'
 *
 *   connection: {
 *     line: string          - e.g. 'RE 40 (3567)'
 *     from: string          - departure station
 *     to: string            - arrival station
 *     departureScheduled: string   - 'HH:MM'
 *     departureActual: string|null - 'HH:MM', null if on time
 *     arrivalScheduled: string
 *     arrivalActual: string|null
 *     stops: number
 *     delayMinutes: number  - [0,6) = on time
 *   }
 *
 *   bet (required for modes placed | counter | result): {
 *     wager: number         - coins wagered
 *     prediction: 'on_time' | 'delayed'
 *   }
 *
 *   winnings: number      - coins won (winnings == 0: lost)
 *
 * Events:
 *   @on_time - player chose 'On Time'
 *   @delayed - player chose 'Delayed'
 */

import { computed } from 'vue'

const props = defineProps({
  mode: {
    type: String,
    default: 'browse',
    validator: v => ['browse', 'placed', 'resolved'].includes(v),
  },
  connection: {
    type: Object,
    required: true,
  },
  bet: {
    type: Object,
    default: null,
  },
  winnings: {
    type: Number,
    default: null,
  },
})

const emit = defineEmits(['on_time', 'delayed'])

const isDelayed = computed(() => props.connection.delayMinutes >= 6)

const isActualTimeValid = computed(() => {
  return props.connection.departureActual && props.connection.arrivalActual;
})

const isBrowse = computed(() => props.mode === 'browse')

const isPlaced = computed(() => props.mode === 'placed')

const isResolved = computed(() => props.mode === 'resolved')

const hasWon = computed(() => props.winnings > 0)

const isSuccess = computed(() => {
  if (isResolved.value) {
    return hasWon.value;
  }
  else return !isDelayed.value;
})

const delayLabel = computed(() => {
  const d = props.connection.delayMinutes
  if (d <= 0) return null
  return `+${d} min`
})

const tagLabel = computed(() => {
  if (isResolved.value &&  hasWon.value) return 'you won'
  if (isResolved.value && !hasWon.value) return 'lost'
  if (isDelayed.value)          return delayLabel.value
  else                          return 'on time'
})

const tagClass = computed(() => ({
  'bg-success-bg text-success-fg border-success':     isSuccess.value,
  'bg-error-bg text-error-fg border-error':        !isSuccess.value,
}))

const cardClass = computed(() => ({
  'bg-surface border-border hover:border-border-strong':       !isResolved.value,
  'bg-success-bg border-success':     isResolved.value &&  hasWon.value,
  'bg-error-bg border-error':       isResolved.value && !hasWon.value,
}))

const predictionLabel = computed(() => {
  if (!props.bet) return null
  return props.bet.prediction === 'ON_TIME' ? 'on time' : 'delayed'
})
</script>

<template>
  <div class="border rounded-xl p-3 max-w-md flex flex-col gap-2 transition" :class="cardClass" role="region" :aria-label="`${connection.line} — ${connection.from} to ${connection.to}`">

    <!-- Header row: line ID + optional tags ── -->
    <div class="flex items-center uppercase font-semibold text-fg-muted">
      <span class="flex-1 text-sm">{{ connection.line }}</span>
      <span v-if="!isBrowse" class="px-3 py-1 rounded-full text-xs border" :class="tagClass">{{ tagLabel }}</span>
    </div>

    <!-- Route row ── -->
    <div class="flex items-end">

      <!-- Departure -->
      <div class="flex-1 max-w-28 font-bold">
        <h1 class="tracking-wide mb-1">{{ connection.from }}</h1>
        <h2 class="text-xl font-mono tracking-tighter">{{ connection.departureScheduled }}</h2>
        <h2 v-if="isActualTimeValid && !isBrowse" class="text-xl font-mono tracking-tighter -mt-2" :class="isDelayed ? 'text-error' : 'text-success'">{{ connection.departureActual }}</h2>
      </div>

      <!-- Arrow + meta -->
      <div class="grow mx-2 flex flex-col text-sm text-fg-muted self-center">
        <p class="self-center">{{ connection.stops }} stop{{ connection.stops !== 1 ? 's' : '' }}</p>
        <hr class="border-fg-muted" aria-hidden="true" />
      </div>

      <!-- Arrival -->
      <div class="flex-1 max-w-28 font-bold text-right">
        <h1 class="tracking-wide mb-1">{{ connection.to }}</h1>
        <h2 class="text-xl font-mono tracking-tighter">{{ connection.arrivalScheduled }}</h2>
        <h2 v-if="isActualTimeValid && !isBrowse" class="text-xl font-mono tracking-tighter -mt-2" :class="isDelayed ? 'text-error' : 'text-success'">{{ connection.arrivalActual }}</h2>
      </div>

    </div>

    <!-- Divider -->
    <hr class="border-fg-muted" />

    <!-- Buttons ── -->
    <span v-if="isBrowse" class="flex gap-2 self-end">
      <button class="px-3 py-1 bg-success text-fg-primary rounded-lg font-bold cursor-pointer" @click="emit('on_time', connection)">
        On Time
      </button>
      <button class="px-3 py-1 bg-error text-fg-primary rounded-lg font-bold cursor-pointer" @click="emit('delayed', connection)">
        Delayed
      </button>
    </span>

    <!-- Placed bet summary -->
    <div v-if="!isBrowse && bet" class="flex gap-2 items-center">
      <!-- Profile picture -->
      <div class="bg-surface-raised border border-border size-12 shrink-0 rounded-full flex items-center justify-center">
        <span class="text-4xl font-extrabold text-fg-muted">P</span>
      </div>
      <p><strong>You</strong> bet <strong class="text-gold">{{ bet.wager }} Coin{{ bet.wager !== 1 ? 's' : '' }}</strong> that this train
        arrives <strong :class="bet.prediction === 'ON_TIME' ? 'text-success' : 'text-error'">{{ predictionLabel }}</strong></p>
      <span v-if="isResolved && hasWon" class="text-2xl font-black tracking-wider text-gold">+{{ winnings }}</span>
    </div>

  </div>
</template>
