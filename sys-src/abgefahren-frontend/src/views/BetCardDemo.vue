<script setup>
import BetCard from '@/components/BetCard.vue'

// ── Shared connection fixtures ──────────────────────────────

const onTimeConnection = {
  line: 'RE 40 (3567)',
  from: 'Nürnberg HBF',
  to: 'Sulzbach-Rosenberg',
  departureScheduled: '14:43',
  departureActual: null,
  arrivalScheduled: '15:26',
  arrivalActual: null,
  stops: 9,
  delayMinutes: 0,
}

const delayedConnection = {
  line: 'S 3',
  from: 'Nürnberg HBF',
  to: 'Erlangen',
  departureScheduled: '11:08',
  departureActual: '11:08',
  arrivalScheduled: '11:49',
  arrivalActual: '11:59',
  stops: 4,
  delayMinutes: 10,
}

const resolvedConnection = {
  line: 'RE 50',
  from: 'Nürnberg HBF',
  to: 'Regensburg',
  departureScheduled: '11:32',
  departureActual: '11:32',
  arrivalScheduled: '13:01',
  arrivalActual: '13:02',
  stops: 5,
  delayMinutes: 1,
}

// ── Handlers ───────────────────────────────────────────────

function onPlaceBet(connection) {
  alert(`Opening bet dialog for ${connection.line}`)
}

function onDoubt(payload) {
  alert(`Doubting ${payload.counter.playerName}'s bet on ${payload.connection.line}`)
}
</script>

<template>
  <div style="margin: 0 auto; padding: 1.5rem 1rem;">

    <h2 style="font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.1em;
                color: #6A6A5E; margin-bottom: 1rem;">
      Browse - connection picker
    </h2>

    <BetCard
      mode="browse"
      :connection="onTimeConnection"
      @place-bet="onPlaceBet"
    />

    <BetCard
      mode="browse"
      :connection="delayedConnection"
      @place-bet="onPlaceBet"
    />

    <div style="border-top: 1px solid #2E3830; margin: 1.5rem 0;" />

    <h2 style="font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.1em;
                color: #6A6A5E; margin-bottom: 1rem;">
      Bets - placed bet
    </h2>

    <BetCard
      mode="placed"
      :connection="onTimeConnection"
      :bet="{ wager: 5, prediction: 'delayed' }"
    />

    <BetCard
      mode="placed"
      :connection="delayedConnection"
      :bet="{ wager: 5, prediction: 'on_time' }"
    />

    <div style="border-top: 1px solid #2E3830; margin: 1.5rem 0;" />

    <h2 style="font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.1em;
                color: #6A6A5E; margin-bottom: 1rem;">
      Bets — resolved
    </h2>

    <BetCard
      mode="resolved"
      :connection="resolvedConnection"
      :bet="{ wager: 5, prediction: 'on_time' }"
      :winnings="10"
    />

    <BetCard
        mode="resolved"
        :connection="resolvedConnection"
        :bet="{ wager: 5, prediction: 'on_time' }"
        :winnings="0"
    />

  </div>
</template>
