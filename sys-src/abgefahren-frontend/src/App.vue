<script setup>
import BetCardDemo from "@/views/BetCardDemo.vue";
import HeaderBar from "@/components/HeaderBar.vue";
</script>

<template>
  <HeaderBar class="fixed h-12 z-99 w-full"
             :winnings="10"
             :remaining="40"
             :logged_in="true" />
  <main class="top-12 relative">
    <BetCardDemo/>
  </main>
</template>

<style scoped>
</style>