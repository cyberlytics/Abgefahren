export async function getOpenBets(api_key) {
    return [
        {
            id: 2,
            connectionId: 1,
            betType: 'on_time',
            stake: 10,
        },
        {
            id: 3,
            connectionId: 2,
            betType: 'delayed',
            stake: 5,
        }]
}

export async function getResolvedBets(api_key) {
    return [
        {
            id: 1,
            connectionId: 3,
            betType: 'on_time',
            stake: 10,
            result: 'WON',
        },
        {
            id: 2,
            connectionId: 3,
            betType: 'delayed',
            stake: 5,
            result: 'LOOSE',
        }
    ]
}