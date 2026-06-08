import {defineStore} from "pinia";
import {computed, ref} from "vue";
import {useAuthStore} from "@/main.js";

export const createConnectionStore = (api) => defineStore('connection', () => {
    const authStore = useAuthStore()

    console.log(api)

    const bettableConnections = ref([]);

    const noConnections = computed(() => bettableConnections.value.length <= 0);

    async function fetchBettableConnections() {
        try {
            bettableConnections.value = await api.getBettableConnections(authStore.authToken);
        } catch (error) {
            console.error(error);
            return false;
        }
        return true;
    }

    function dropConnection(connection) {
        bettableConnections.value = bettableConnections.value.filter(c => c.id !== connection.id);
    }

    return {
        bettableConnections,
        noConnections,
        fetchBettableConnections,
        dropConnection};
})