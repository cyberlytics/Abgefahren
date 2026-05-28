<script setup>
import { RouterView } from "vue-router";
</script>

<template>
  <RouterView name="header" class="fixed w-full top-0 h-15"/>
  <RouterView class="mt-19 mb-19 sm:mb-23 mx-4"/>
  <RouterView name="footer" class="fixed mb-0 sm:mb-4 w-full -translate-x-1/2 left-1/2 bg-vgn max-w-lg bottom-0 h-15" />
</template>

<style scoped>
</style>