import {defineStore} from "pinia";
import {computed, ref} from "vue";

export const createAuthStore = (auth) => defineStore('auth', () => {
    const authToken = ref(localStorage.getItem('auth_token'));
    const isLoggedIn = computed(() => authToken.value !== null)

    async function login(username, password) {
        try {
            authToken.value = await auth.login(username, password);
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

    return {authToken, isLoggedIn, login, logout}
});