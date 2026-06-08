export function bet_api(apiUrl) {

    async function getResolvedBets(api_key) {
        try {
            const response = await fetch(apiUrl + "/bets/completed",{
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

        return []
    }

    async function getOpenBets(api_key, id) {
        try {
            const response = await fetch(apiUrl + "/bets/open",{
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
        getResolvedBets,
        getOpenBets
    }
}