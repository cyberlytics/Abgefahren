<script setup>
import BetCardDemo from "@/views/BetCardDemo.vue";
import HeaderBar from "@/components/HeaderBar.vue";
import BottomNavBar from "@/components/BottomNavBar.vue";
</script>

<template>
  <HeaderBar :winnings="10"
             :remaining="40"
             :logged_in="true" />
  <main class="top-15 relative flex flex-col justify-center mb-24 sm:mb-28">
    <RouterView />
  </main>
  <BottomNavBar />
</template>

<style scoped>
</style>