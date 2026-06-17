import {defineStore} from "pinia";
import {computed, ref} from "vue";

export const createAuthStore = (auth) => defineStore('auth', () => {
    const authToken = ref(localStorage.getItem('auth_token'));
    const isLoggedIn = computed(() => authToken.value !== null)

    async function login(username, password) {
        try {
            const response = await auth.login(username, password);

            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
                return false;
            }

            const data = await response.json();

            if (typeof data.api_key !== "string" || data.api_key.length === 0) {
                console.error(`Response contained no API key: ${data}`);
                return false;
            }

            authToken.value = data.api_key;

            localStorage.setItem('auth_token', authToken.value);
        } catch (error) {
            console.error(error);
            return false;
        }
        return true;
    }

    async function logout() {
        try {
            await auth.logout();
            authToken.value = null;
            localStorage.removeItem('auth_token');
        } catch (error) {
            console.error(error);
            return false;
        }
        return true;
    }

    async function signup(username, password) {
        try {
            const response = await auth.create(username, password);
            console.log('creation response' + response.status)

            if (response.status === 409) {
                return 409
            }

            if (!response.ok) {
                return response.status
            }

            authToken.value = await auth.login(username, password);
            localStorage.setItem('auth_token', authToken.value);
        } catch (error) {
            console.error(error);
            return false;
        }
        return 200;
    }

    return {authToken, isLoggedIn, login, logout, signup}
});