import {defineStore} from "pinia";
import {ref} from "vue";
import {useAuthStore} from "@/main.js";
import {convertConnections} from "@/utils.js";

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
                const conn = convertConnections(await conn_api.getConnectionById(authStore.authToken, bet.connection_id));

                openBets.value.push({connection: conn, bet: bet})
            }

            const resolved = await bet_api.getResolvedBets(authStore.authToken)
            for (const bet of resolved) {
                const conn = convertConnections(await conn_api.getConnectionById(authStore.authToken, bet.connection_id));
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