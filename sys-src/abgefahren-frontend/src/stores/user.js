import {defineStore} from "pinia";
import {ref} from "vue";
import {createAuthStore} from "@/stores/auth.js";

export const createUserStore = (user_api, auth_api) => defineStore('user', () => {
    const authStore = createAuthStore(auth_api)();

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

    function spendCoins(wager) {
        const updated = current.value.available_coins - wager;

        if (updated < 0) {
            current.value.available_coins = 0;
        } else {
            current.value.available_coins = updated;
        }
    }

    return {
        current,
        fetchCurrent,
        spendCoins,
    }
})