import {defineStore} from "pinia";
import {computed, ref} from "vue";

export const constants = {
    SUCCESS: 200,
    FAILURE: 400,
    CONFLICT: 409,
}

export const createAuthStore = (auth) => defineStore('auth', () => {
    const authToken = ref(localStorage.getItem('auth_token'));
    const isLoggedIn = computed(() => authToken.value !== null)

    async function login(username, password) {
        try {
            const response = await auth.login(username, password);

            if (!response.ok) {
                console.error(`Login: Response status: ${response.status}`);
                return false;
            }

            const data = await response.json();

            if (typeof data.api_key !== "string" || data.api_key.length === 0) {
                console.error(`Login: Response contained no API key: ${data}`);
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

            if (response.status === 409) {
                return constants.CONFLICT;
            }

            if (!response.ok) {
                return response.status
            }

            if (!await login(username, password)) {
                return constants.FAILURE;
            }
        } catch (error) {
            console.error(error);
            return constants.FAILURE;
        }
        return constants.SUCCESS;
    }

    return {authToken, isLoggedIn, login, logout, signup}
});