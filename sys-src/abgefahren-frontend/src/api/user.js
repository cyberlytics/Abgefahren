export function user_api(apiUrl) {

    async function getCurrent(api_key) {
        try {
            const response = await fetch(apiUrl + "/users/index",{
                headers: {
                    'x-API-key': api_key,
                }
            });
            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error(error.message);
        }
    }

    async function getById(api_key, userId) {
        try {
            const response = await fetch(apiUrl + "/users/" + userId,
                {
                    headers: {
                        'x-API-key': api_key,
                    }
                });
            if (!response.ok) {
                console.error(`Response status: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error(error.message);
        }
    }

    return {
        getCurrent,
        getById
    }
}