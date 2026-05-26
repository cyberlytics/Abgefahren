<script setup>
const props = defineProps({
  logged_in: Boolean,
  winnings: Number,
  remaining: Number,
})

const emit = defineEmits(['login', 'logout'])
</script>

<template>
  <header class="bg-vgn-dark text-fg-primary flex p-2 items-center fixed h-12 z-99 w-full shadow-lg">
    <div class="flex items-center gap-1 flex-1">
      <h1 class="text-2xl tracking font-extrabold italic">Abgefahren</h1>
      <img class="size-8 border-fg-primary" alt="logo-train" src="@/assets/train.svg" />
    </div>

    <div class="flex collapse sm:visible">
      <p>Remainder: {{ remaining }} Coins / Winnings: {{ winnings }} Coins</p>
    </div>

    <div class="flex-1 flex justify-end">
      <button v-if="logged_in" @click="emit('logout')" class="px-3 py-1 bg-vgn rounded-lg">Logout</button>
      <button v-else @click="emit('login')" class="px-3 py-1 bg-vgn rounded-lg">Login</button>
    </div>
  </header>
</template>