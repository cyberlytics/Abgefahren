export function auth_api(apiUrl) {

    async function login(user, password) {
        return "api"
    }

    async function logout(authToken) {
    }

    return {
        login,
        logout
    }
}