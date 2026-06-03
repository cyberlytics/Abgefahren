<script setup>
</script>

<template>
  <div class="flex flex-col justify-center
    h-[calc(100vh-(var(--main-margin-top))-(var(--main-margin-bottom)))]
    sm:h-[calc(100vh-(var(--main-margin-top))-(var(--main-margin-bottom-sm)))]">
    <input class="border rounded-xl p-3 mt-10 mb-4 block"
         placeholder="Username"
         autocomplete="on"/>
    <button class="items-center border rounded-xl p-3 bg-surface border-border hover:border-border-strong w-full">Login</button>
  </div>
</template>

<style scoped>

</style>