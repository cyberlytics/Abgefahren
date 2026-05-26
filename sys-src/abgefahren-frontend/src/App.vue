<script setup>
import BetCardDemo from "@/views/BetCardDemo.vue";
import HeaderBar from "@/components/HeaderBar.vue";
import BottomNavBar from "@/components/BottomNavBar.vue";
</script>

<template>
  <HeaderBar :winnings="10"
             :remaining="40"
             :logged_in="true" />
  <main class="top-12 relative">
    <BetCardDemo/>
  </main>
  <div aria-hidden="true" class="h-21 sm:h-25"></div>
  <BottomNavBar />
</template>

<style scoped>
</style>