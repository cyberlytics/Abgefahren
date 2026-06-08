export function leaderboard_api(apiUrl) {

    async function getLeaderboard(api_key) {
        try {
            const response = await fetch(apiUrl + "/leaderboard",{
                headers: {
                    'X-API-KEY': api_key,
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
        getLeaderboard
    }
}