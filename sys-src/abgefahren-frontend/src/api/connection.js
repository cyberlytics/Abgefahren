export function connection_api(apiUrl) {

    async function getBettableConnections(api_key) {
        try {
            const response = await fetch(apiUrl + "/connections/betable",{
                method: 'GET',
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

    async function getConnectionById(api_key, id) {
        try {
            const response = await fetch(apiUrl + "/connections/" + id,{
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
        getConnectionById,
        getBettableConnections
    }
}