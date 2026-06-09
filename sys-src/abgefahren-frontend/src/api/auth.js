export function auth_api(apiUrl) {

    async function login(user, password) {
        try {
            const response = await fetch(apiUrl + "/auth/login", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({username: user, password: password }),
            });
            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error(error.message);
        }
    }

    async function logout(authToken) {
        try {
            const response = await fetch(apiUrl + "/auth/logout", {
                method: 'POST',
                headers: {
                    'X-API-KEY': authToken,
                }
            });
            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            return false;
        } catch (error) {
            console.error(error.message);
        }
        return false;
    }

    return {
        login,
        logout
    }
}