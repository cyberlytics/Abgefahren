<script setup>

</script>

<template>
  <p>New Bet.</p>

  <button @click="$refs.dialog.showModal()">Show Dialog</button>

  <dialog ref="dialog" class="w-full max-w-md bg-surface text-fg-primary m-auto mb-0 rounded-t-4xl border border-border animate-slide-in">
    <form method="dialog" class="flex justify-center items-center h-50">
      <button type="submit">Close</button>
    </form>
  </dialog>
</template>

<style scoped>

</style>