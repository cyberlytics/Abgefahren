<script setup>
import AbgefahrenLogo from "@/components/AbgefahrenLogo.vue";
import {onLogout} from "@/main.js";

const props = defineProps({
  logged_in: Boolean,
  winnings: Number,
  remaining: Number,
})

</script>

<template>
  <header class="bg-vgn-dark text-fg-primary flex p-4 items-center shadow-lg">
    <AbgefahrenLogo class="flex-1"/>

    <div class="flex collapse sm:visible">
      <p>Remainder: {{ remaining }} Coins / Winnings: {{ winnings }} Coins</p>
    </div>

    <div class="flex-1 flex justify-end">
      <button v-if="logged_in" @click="onLogout(); console.log('logout')" class="px-3 py-1 bg-vgn rounded-lg">Logout</button>
      <RouterLink v-else class="px-3 py-1 bg-vgn rounded-lg" to="/login">Login</RouterLink>
    </div>
  </header>
</template>