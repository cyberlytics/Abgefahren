<template>
  <h1 class="heading">Profile</h1>

  <div class="w-full flex gap-4 items-center border rounded-xl p-3 bg-surface border-border hover:border-border-strong" >
    <img src="@/assets/profile-round-1342-svgrepo-com.svg" class="border-3 border-border-strong rounded-full size-15 p-2" alt="Profile Picture">
    <div>
      <h2 class="font-bold" style="font-size: 1.2em">{{ profile.name }} </h2>
      <span class="font-mono" style="font-size: 0.69em">#{{ profile.handle }}</span>
    </div>
  </div>

  <h2 class="my-4 stat-section pl-4 py-2 font-bold">General</h2>

  <table class="w-full">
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

  <table class="w-full">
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
  color: var(--color-fg-muted);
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
import {useUserStore} from "@/main.js";
import {computed, onMounted} from "vue";

const general_items = [
  { label: 'Bets won', value: 100 },
  { label: 'Wager placed', value: '500 coins' },
  { label: 'Coins won', value: '512 coins' },
  { label: 'Winrate', value: '60%' },
  { label: 'Profit', value: '+5 coins' }
]
const counterbet_items = [
  { label: 'Counterbets placed', value: 50 },
  { label: 'Counterbets against', value: 10 },
  { label: 'Total', value: 60 },
  { label: 'Winrate', value: '45%' },
  { label: 'Worst Nemesis', value: 'rainer.ernst' },
  { label: 'Worst Victim', value: 'mykos.mausos'}
]

const userStore = useUserStore()

const profile = computed(() => ({
  name: userStore.current.username,
  handle: 4821,
}), )

onMounted(async () => {
  await userStore.fetchCurrent();
})
</script>
