export function leaderboard_api(apiUrl) {

    async function getLeaderboard(apiKey) {
        try {
            const response = await fetch(apiUrl + "/leaderboard",);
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