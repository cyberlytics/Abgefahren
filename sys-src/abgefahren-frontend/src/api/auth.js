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

            const data = await response.json();

            if (typeof data.api_key !== "string" || data.api_key.length === 0) {
                throw new Error("Login response does not contain an API key.");
            }

            return data.api_key;
        } catch (error) {
            console.error(error.message);
        }
    }

    async function logout(api_key) {
        try {
            const response = await fetch(apiUrl + "/auth/logout", {
                method: 'POST',
                headers: {
                    'X-API-KEY': api_key,
                }
            });
            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            const data = await response.json();

            return data.ok;
        } catch (error) {
            console.error(error.message);
        }
        return false;
    }

    async function create(username, password) {
        try {
            const response = await fetch(apiUrl + "/users", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({username: username, password: password }),
            });

            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            return response;
        } catch (error) {
            console.error(error.message);
        }
    }

    return {
        login,
        logout,
        create
    }
}