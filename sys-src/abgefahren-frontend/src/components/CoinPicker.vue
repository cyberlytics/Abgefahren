<script setup>
import {computed, onMounted, watch} from "vue";

  const props = defineProps({
    minimum: {
      type: Number,
      default: 1,
    },
    maximum: {
      type: Number,
      default: 20,
    }
  })

  const wager = defineModel("wager")

  const values = computed(() => [1, 5, 10, 15, 20].filter(n => n >= props.minimum && n <= props.maximum))

function setWagerSafe() {
  wager.value = values.value.length > 0 ? values.value[0] : undefined
}

watch(wager, (value) => {
  if (!values.value.includes(value)) {
    setWagerSafe()
  }
})

onMounted(() => {
  setWagerSafe()
})

</script>

<template>
  <p class="text-center font-bold">Wager</p>
  <div class="flex items-center justify-evenly border border-fg-primary p-2 rounded-full">
    <div v-for="v in values">
      <input type="radio" :checked="v === wager" @click="wager = v" class="hidden peer" :id="v">
      <label  :for="v" class="transition size-10 border border-border hover:border-border-strong bg-surface-raised peer-checked:hover:border-gold peer-checked:border-gold peer-checked:bg-gold peer-checked:font-bold peer-checked:text-gold-bg rounded-full flex items-center justify-center cursor-pointer">
        <span>{{ v }}</span>
      </label>
    </div>
    <div v-if="values.length <= 0" class="text-error-fg bg-error-bg h-10 rounded-full px-4 flex items-center border border-error">
      <p>No wager options available!</p>
    </div>
  </div>

</template>

<style scoped>
</style>