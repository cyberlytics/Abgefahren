<script setup>
import {computed} from "vue";
import {useRoute} from "vue-router";
import {headerProps} from "@/main.js"; // for fun, remove later

const route = useRoute();

const routes = [
    '/bets',
    '/new-counter-bet',
    '/new-bet',
    '/leaderboard',
    '/profile',
]

const positionClass = computed(() => ({
  "left-1/10": route.path === routes[0],
  "left-3/10":  route.path === routes[1],
  "left-1/2":  route.path === routes[2],
  "left-7/10":  route.path === routes[3],
  "left-9/10":  route.path === routes[4],
  "hidden":          !routes.includes(route.path),
}))
</script>

<template>
<nav class="shadow-2xl rounded-full">
  <div class="fixed top-0 left-0 grid grid-cols-5 w-full">
    <div class="w-10 h-1 bg-white absolute top-0 -translate-x-1/2 rounded-b-full transition-all duration-300 ease-out" :class="positionClass"/>
  </div>
  <div class="grid grid-cols-5 items-stretch h-full">
    <RouterLink class="button left" to="/bets">
      <img alt="my-bets" src="@/assets/cards-svgrepo-com.svg" class="size-9">
    </RouterLink>
    <RouterLink class="button" to="/new-counter-bet">
      <img alt="counter-bets" src="@/assets/lightning-svgrepo-com.svg" class="size-9">
    </RouterLink>
    <RouterLink class="button new" to="/new-bet" @click="headerProps.winnings++">
      <img alt="new-bet" src="@/assets/plus-svgrepo-com.svg" class="size-12">
    </RouterLink>
    <RouterLink class="button" to="/leaderboard">
      <img alt="leaderboard" src="@/assets/leaderboard-svgrepo-com.svg" class="size-12">
    </RouterLink>
    <RouterLink class="button right" to="/profile">
      <img alt="profile" src="@/assets/profile-round-1342-svgrepo-com.svg" class="size-8" />
    </RouterLink>
  </div>
</nav>
</template>

<style scoped>
@reference "@/main.css";

nav .button {
  @apply flex flex-col items-center justify-center bg-vgn hover:bg-vgn-dark transition;
}

nav .button.left {
  @apply sm:rounded-l-full;
}

nav .button.new {
  @apply bg-gold hover:bg-gold-dim;
}

nav .button.right {
  @apply sm:rounded-r-full;
}
</style>