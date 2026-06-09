import {defineStore} from "pinia";
import {ref} from "vue";
import {useAuthStore} from "@/main.js";

export const createUserStore = (user_api) => defineStore('user', () => {
    const authStore = useAuthStore();

    console.log(user_api)

    const current = ref({
        username: "",
        available_coins: 0,
        reward_coins: 0,
        counter_bets_spend_coins: 0,
    })

    async function fetchCurrent() {
        if (!authStore.isLoggedIn) {
            return false;
        }

        try {
            current.value = await user_api.getCurrent(authStore.authToken);
        } catch (error) {
            console.error("Error fetching current user:", error);
            return false;
        }

        return true;
    }

    return {
        current,
        fetchCurrent,
    }
})