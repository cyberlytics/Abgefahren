<script setup>
import BetCardDemo from "@/views/BetCardDemo.vue";
import HeaderBar from "@/components/HeaderBar.vue";
</script>

<template>
  <HeaderBar class="fixed h-12 z-99" :winnings="10" :remaining="40" :logged_in="true" />
  <BetCardDemo class="mx-auto top-12 relative"/>
</template>

<style scoped>
</style>