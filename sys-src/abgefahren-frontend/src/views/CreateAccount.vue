<script setup>

import {reactive} from "vue";
import {useAuthStore} from "@/main.js";
import {useRouter} from "vue-router";

const authStore = useAuthStore();
const router = useRouter();

const model = reactive({
  username: "",
  password: "",
  password_repeat: "",
})

async function onSignUp(event) {
  event.preventDefault();

  if (model.password.length < 1)
  {
    console.error("Password must be at least 1 character long");
    return false;
  }

  if (model.password !== model.password_repeat) {
    console.error("Passwords do not match");
    return false;
  }

  model.username = model.username.trim()

  console.debug(`trying to create account with username=${model.username}, password=${model.password}`);

  const response = await authStore.signup(model.username, model.password)

  if (response === 409)
  {
    alert("Username already exists");
    return false;
  }

  if (response !== 200)
  {
    alert("Something went wrong");
    return false;
  }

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
    <form method="dialog" class="flex flex-col gap-4" @submit="onSignUp" @submit.prevent>
      <input class="border rounded-xl p-3 border-border"
             placeholder="Username"
             autocomplete="on"
             v-model="model.username"/>
      <input class="border rounded-xl p-3 border-border"
             placeholder="Password"
             type="password"
             v-model="model.password"/>
      <input class="border rounded-xl p-3 border-border"
             placeholder="Repeat Password"
             type="password"
             v-model="model.password_repeat"/>
      <span v-if="model.password_repeat && model.password !== model.password_repeat"
            class="text-error self-center">
          Passwords do not match
      </span>
      <button
          v-if="model.username && model.password && model.password_repeat && model.password === model.password_repeat"
          class="border rounded-xl py-3 px-10 bg-surface border-border hover:border-border-strong min-w-1/2 self-center font-bold"
          type="submit">Sign Up</button>
      <div
          v-else
          class="text-center border rounded-xl py-3 px-10 text-fg-muted bg-surface border-border hover:border-border-strong min-w-1/2 self-center font-bold"
          >Sign Up</div>
      <RouterLink class="text-fg-muted underline self-center" to="/login">or Login</RouterLink>
    </form>
  </div>
</template>

<style scoped>

</style>