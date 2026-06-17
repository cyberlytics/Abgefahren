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

    async function getOpenBets(api_key) {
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

    async function placeBet(api_key, { bet_type, stake_coins }, connectionId) {
        return await fetch(apiUrl + "/bets", {
            method: "POST",
            headers: {
                'Content-Type': 'application/json',
                'X-API-KEY': api_key,
            },
            body: JSON.stringify({bet_type: bet_type, stake_coins: stake_coins, connection_id: connectionId}),
            signal: AbortSignal.timeout(2000),
        })
            .then(response => {
                if (!response.ok) {
                    console.error(`Response status: ${response.status}`);
                }
                return response.status;
            })
            .catch(error => console.log(error));
    }

    return {
        getResolvedBets,
        getOpenBets,
        placeBet,
    }
}