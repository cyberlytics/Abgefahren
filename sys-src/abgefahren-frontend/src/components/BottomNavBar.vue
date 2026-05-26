<script setup>

</script>

<template>
<nav class="fixed mb-0 sm:mb-4 w-full -translate-x-1/2 left-1/2 max-w-lg self-stretch bg-vgn sm:rounded-full bottom-0 h-15 shadow-2xl grid grid-cols-5 uppercase">
  <button>
    <img alt="my-bets" src="@/assets/cards-svgrepo-com.svg" class="size-9">
  </button>
  <button>
    <img alt="counter-bets" src="@/assets/lightning-svgrepo-com.svg" class="size-10">
  </button>
  <button>
    <img alt="new-bet" src="@/assets/plus-svgrepo-com.svg" class="size-12">
  </button>
  <button>
    <img alt="leaderboard" src="@/assets/leaderboard-svgrepo-com.svg" class="size-12">
  </button>
  <button>
    <img alt="profile" src="@/assets/profile-round-1342-svgrepo-com.svg" class="size-8" />
  </button>
</nav>
</template>

<style scoped>
@reference "@/main.css";

nav button {
  @apply flex flex-col items-center justify-center hover:bg-vgn-dark;
}

nav button:first-child {
  @apply sm:rounded-l-full;
}

nav button:nth-child(3) {
  @apply bg-gold hover:bg-gold-dim;
}

nav button:last-child {
  @apply sm:rounded-r-full;
}
</style>