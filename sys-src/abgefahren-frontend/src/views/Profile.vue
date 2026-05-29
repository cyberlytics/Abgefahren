<template>
  <div>
    <div class="min-w-75 flex gap-4 items-center border rounded-xl p-3 bg-surface border-border hover:border-border-strong" >
      <img src="@/assets/profile-round-1342-svgrepo-com.svg" class="border-3 border-border-strong rounded-full size-18" alt="Profile Picture">
      <div>
        <h2 class="font-bold" style="font-size: 1.2em">{{ profile.name }} </h2>
        <span class="font-mono" style="font-size: 0.69em">#{{ profile.handle }}</span>
      </div>
    </div>


    <div class="pt-4">
      <div class="stat-subtitle pl-4 pt-2 pb-2 font-bold">General</div>
      <div>
        <div class="stat-row">
          <span>Bets Won</span>
          <span class="stat-num">{{ profile.betsWon }}</span>
        </div>
        <div class="stat-row">
          <span>Wager placed</span>
          <span class="stat-num">{{ profile.wagerPlaced }}coins</span>
        </div>
        <div class="stat-row">
          <span>Coins won</span>
          <span class="stat-num">{{ profile.coinsWon }}coins</span>
        </div>
        <div class="stat-row">
          <span>Winrate</span>
          <span class="stat-num">{{ profile.winrate }}%</span>
        </div>
        <div class="stat-row">
          <span>Profit</span>
          <span class="stat-num" :class="profile.profit >= 0 ? 'positive' : 'negative'">
            {{ profile.profit >= 0 ? '+' : '' }}{{ profile.profit }}coins
          </span>
        </div>
      </div>
      <div class="stat-subtitle pl-4 pt-2 pb-2 font-bold">Counterbets</div>

      <div class="stats-grid">
        <div class="stat-row">
          <span>Counterbets placed</span>
          <span class="stat-num">{{ profile.counterbetsPlaced }}</span>
        </div>
        <div class="stat-row">
          <span>Counterbets against you</span>
          <span class="stat-num">{{ profile.counterbetsAgainst }}</span>
        </div>
        <div class="stat-row">
          <span>Total</span>
          <span class="stat-num">{{ profile.counterbetsPlaced + profile.counterbetsAgainst }}</span>
        </div>
        <div class="stat-row">
          <span>Won (rate additionally)</span>
          <span class="stat-num">{{ profile.wonRateAdditional }}</span>
        </div>
        <div class="stat-row" style="color: var(--color-success-fg)">
          <span>Worst Nemesis</span>
          <span class="stat-num">{{ profile.worstNemesis }}</span>
        </div>
        <div class="stat-row" style="color: var(--color-error-fg)">
          <span>Worst Victim</span>
          <span class="stat-num">{{ profile.worstVictim }}</span>
        </div>
      </div>

    </div>

  </div>
</template>

<style scoped>

.stat-subtitle {
  font-size: 0.8rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
}

.stat-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 14px;
  font-size: 0.75rem;
  color: var(--text-muted);
  border-bottom: 1px solid var(--color-border);
  transition: background 0.1s;
}
.stat-row:hover { background: rgba(255,255,255,0.02); }

.stat-row:last-child { border-bottom: none; }

.stat-num {
  font-family: var(--mono);
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text);
}
</style>

<script setup>
const profile = {
  name: 'Neil Amstrong',
  handle: '4821',
  betsWon: 100,
  wagerPlaced: 500,
  coinsWon: 512,
  winrate: 60,
  profit: 12,
  counterbetsPlaced: 50,
  counterbetsAgainst: 10,
  wonRateAdditional: 20,
  worstNemesis: 'Rainer Ernst',
  worstVictim: 'Mykos Mausos',
}
</script>
