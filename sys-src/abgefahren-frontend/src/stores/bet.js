import {defineStore} from "pinia";
import {computed, ref} from "vue";
import {useAuthStore, useConnectionStore, useUserStore} from "@/main.js";
import {convertConnections} from "@/utils.js";

export const createBetStore = (bet_api, conn_api) => defineStore('bet', () => {
    const authStore = useAuthStore();

    const openBets = ref([])
    const resolvedBets = ref([])
    const placedError = ref("")
    const hasPlacedError = computed(() => placedError.value !== "")

    async function fetchBets() {
        openBets.value = [];
        resolvedBets.value = [];

        try {
            const open = await bet_api.getOpenBets(authStore.authToken)
            for (const bet of open) {
                const conn = convertConnections(await conn_api.getConnectionById(authStore.authToken, bet.connection_id));

                console.log(bet)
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

    async function placeBet(bet, connectionId) {
        resetPlacedError()

        console.log(bet)
        console.log(connectionId)

        const code = await bet_api.placeBet(
            authStore.authToken,
            {
                bet_type: bet.type,
                stake_coins: bet.amount,
            },
            connectionId)

        if (code < 200 || code >= 300) {
            placedError.value = "Failed to place bet!"
        } else {
            const userStore = useUserStore()
            const connectionStore = useConnectionStore()

            connectionStore.dropConnection(connectionId)
            userStore.spendCoins(bet.amount)
        }
    }

    function resetPlacedError() {
        placedError.value = ""
    }

    return {
        openBets,
        resolvedBets,
        placedError,
        hasPlacedError,
        fetchBets,
        placeBet,
        resetPlacedError
    };
});