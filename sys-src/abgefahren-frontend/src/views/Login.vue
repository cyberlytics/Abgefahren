<script setup>

import {reactive, ref} from "vue";
import {useAuthStore} from "@/main.js";
import {useRouter} from "vue-router";

const authStore = useAuthStore();
const router = useRouter();

const model = reactive({
  username: "",
  password: "",
})

const hasTriedLogin = ref(false);

async function onLogin(event) {
  event.preventDefault();
  console.debug(`logging in with username=${model.username}, password=${model.password}`);

  await authStore.login(model.username, model.password)
  hasTriedLogin.value = true;
  if (authStore.isLoggedIn) {
    console.debug("login successful");
    await router.push("/new-bet");
  } else {
    console.debug("login failed");
  }
}

</script>

<template>
  <div class="flex flex-col justify-center flex-1">
    <form method="dialog" class="flex flex-col gap-4" @submit="onLogin" @submit.prevent>
      <input class="border rounded-xl p-3 border-border"
            placeholder="Username"
            autocomplete="on"
            v-model="model.username"/>
      <input class="border rounded-xl p-3 border-border"
             placeholder="Password"
             type="password"
             v-model="model.password"/>
      <span v-if="!authStore.isLoggedIn && hasTriedLogin"
            class="text-error self-center">
          Invalid username or password
      </span>
      <button class="border rounded-xl py-3 px-10 bg-surface border-border hover:border-border-strong min-w-1/2 self-center font-bold" type="submit">Login</button>
      <RouterLink class="text-fg-muted underline self-center" to="/createaccount">or Sign up</RouterLink>
    </form>
  </div>
</template>

<style scoped>

</style>