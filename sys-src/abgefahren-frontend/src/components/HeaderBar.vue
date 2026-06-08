<script setup>
import AbgefahrenLogo from "@/components/AbgefahrenLogo.vue";
import {useAuthStore, useUserStore} from "@/main.js";
import {reactive} from "vue";
import {useRouter} from "vue-router";

const authStore = useAuthStore();
const router = useRouter();

const userStore = useUserStore();

async function onLogout() {
  const res = await authStore.logout();

  if (res) {
    console.debug("logout successful");
    await router.push("/");
  } else {
    console.debug("logout failed");
  }
}

</script>

<template>
  <header class="bg-vgn-dark text-fg-primary flex p-4 justify-between items-center shadow-lg">
    <AbgefahrenLogo />

    <div class="flex gap-2 items-center">
      <div v-if="authStore.isLoggedIn" class="grid grid-cols-2 rounded-full font-bold text-lg">
        <span class="bg-success rounded-l-full p-1 px-2 pl-3">{{ userStore.current.available_coins }}</span>
        <span class="bg-gold text-gold-bg rounded-r-full p-1 px-2 pr-3">{{ userStore.current.reward_coins }}</span>
      </div>
      <button v-if="authStore.isLoggedIn" @click="onLogout()" class="px-3 py-1 bg-vgn rounded-lg">Logout</button>
      <RouterLink v-else class="px-3 py-1 bg-vgn rounded-lg" to="/login">Login</RouterLink>
    </div>
  </header>
</template>