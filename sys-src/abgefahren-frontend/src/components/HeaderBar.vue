<script setup>
import AbgefahrenLogo from "@/components/AbgefahrenLogo.vue";

const props = defineProps({
  logged_in: Boolean,
  winnings: Number,
  remaining: Number,
})

const emit = defineEmits(['login', 'logout'])
</script>

<template>
  <header class="bg-vgn-dark text-fg-primary flex p-4 items-center fixed h-15 z-99 w-full shadow-lg">
    <AbgefahrenLogo class="flex-1"/>

    <div class="flex collapse sm:visible">
      <p>Remainder: {{ remaining }} Coins / Winnings: {{ winnings }} Coins</p>
    </div>

    <div class="flex-1 flex justify-end">
      <button v-if="logged_in" @click="emit('logout')" class="px-3 py-1 bg-vgn rounded-lg">Logout</button>
      <button v-else @click="emit('login')" class="px-3 py-1 bg-vgn rounded-lg">Login</button>
    </div>
  </header>
</template>