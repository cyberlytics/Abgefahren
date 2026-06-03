<template>
  <div class="max-w-100 flex gap-4 items-center border rounded-xl p-3 bg-surface border-border hover:border-border-strong" >
    <img src="@/assets/profile-round-1342-svgrepo-com.svg" class="border-3 border-border-strong rounded-full size-18" alt="Profile Picture">
    <div>
      <h2 class="font-bold" style="font-size: 1.2em">{{ profile.name }} </h2>
      <span class="font-mono" style="font-size: 0.69em">#{{ profile.handle }}</span>
    </div>
    <div class="w-20"></div>
  </div>

  <h2 class="my-4 stat-section pl-4 py-2 font-bold">General</h2>

  <table class="min-w-full">
    <tbody>
    <tr v-for="item in general_items" :key="item.label">
      <th
          scope="row"
          class="w-1/3 stat-row text-left"
      >
        {{ item.label }}
      </th>
      <td class="stat-row text-right font-semibold">
        {{ item.value }}
      </td>
    </tr>
    </tbody>
  </table>


  <h2 class="my-4 stat-section pl-4 py-2 font-bold">Counterbets</h2>

  <table class="min-w-full">
    <tbody>
    <tr v-for="item in counterbet_items" :key="item.label">
      <th
          scope="row"
          class="stat-row text-left"
      >
        {{ item.label }}
      </th>
      <td class="stat-row text-right font-semibold">
        {{ item.value }}
      </td>
    </tr>
    </tbody>
  </table>
</template>

<style scoped>

.stat-section {
  font-size: 0.8rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
}

.stat-row {
  align-items: center;
  padding: 8px 14px;
  font-size: 0.75rem;
  color: var(--text-muted);
  border-bottom: 1px solid var(--color-border);
  transition: background 0.1s;
  padding-top: 0.5rem;
  padding-bottom: 0.5rem;
  padding-left: 1rem;
  padding-right: 0.5rem;
}
.stat-row:hover { background: rgba(255,255,255,0.02); }
</style>

<script setup>
const general_items = [
  { label: 'Bets won', value: 100 },
  { label: 'Wager placed', value: '500 coins' },
  { label: 'Coins won', value: '512 coins' },
  { label: 'Winrate', value: '60%' },
  { label: 'Profit', value: '+12 coins' }
]
const counterbet_items = [
  { label: 'Counterbets placed', value: 50 },
  { label: 'Counterbets against', value: 10 },
  { label: 'Total', value: 60 },
  { label: 'Winrate', value: '45%' },
  { label: 'Worst Nemesis', value: 'Rainer Ernst' },
  { label: 'Worst Victim', value: 'Mykos Mausos'}
]
const profile = {
  name: 'Neil Amstrong',
  handle: '4821',
}
</script>
