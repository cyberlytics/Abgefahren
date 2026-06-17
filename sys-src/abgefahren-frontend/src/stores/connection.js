import {defineStore} from "pinia";
import {computed, ref} from "vue";
import {convertConnections} from "@/utils.js";
import {createAuthStore} from "@/stores/auth.js";

export const createConnectionStore = (api, auth_api) => defineStore('connection', () => {
    const authStore = createAuthStore(auth_api)()

    console.log(api)

    const bettableConnections = ref([]);

    const noConnections = computed(() => bettableConnections.value.length <= 0);

    async function fetchBettableConnections() {
        try {
            bettableConnections.value =  [];
            let bcs = await api.getBettableConnections(authStore.authToken);

            for (const bc of bcs) {
                bettableConnections.value.push(convertConnections(bc));
            }

        } catch (error) {
            console.error(error);
            return false;
        }
        return true;
    }

    function dropConnection(connectionId) {
        bettableConnections.value = bettableConnections.value.filter(c => c.id !== connectionId);
    }

    return {
        bettableConnections,
        noConnections,
        fetchBettableConnections,
        dropConnection};
})