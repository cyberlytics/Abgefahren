import {defineStore} from "pinia";
import {ref} from "vue";
import {useAuthStore} from "@/main.js";

export const createBetStore = (bet_api, conn_api) => defineStore('bet', () => {
    const authStore = useAuthStore();

    const openBets = ref([])
    const resolvedBets = ref([])

    async function fetchBets() {
        openBets.value = [];
        resolvedBets.value = [];

        try {
            const open = await bet_api.getOpenBets(authStore.authToken)
            for (const bet of open) {
                const conn = await conn_api.getConnectionById(authStore.authToken, bet.connectionId);
                openBets.value.push({connection: conn, bet: bet})
            }

            const resolved = await bet_api.getResolvedBets(authStore.authToken)
            for (const bet of resolved) {
                const conn = await conn_api.getConnectionById(authStore.authToken, bet.connectionId);
                resolvedBets.value.push({connection: conn, bet: bet})
            }
        } catch (error) {
            console.error(error);
            return false;
        }
        return true;
    }

    return {
        openBets,
        resolvedBets,
        fetchBets
    };
});