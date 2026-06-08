const onTimeConnection = {
    id: 1,
    line: 'RE 40 (3567)',
    from: 'Nürnberg HBF',
    to: 'Sulzbach-Rosenberg',
    departureScheduled: '14:43',
    departureActual: null,
    arrivalScheduled: '15:26',
    arrivalActual: null,
    stops: 9,
    delayMinutes: 0,
};

const delayedConnection = {
    id: 2,
    line: 'S 3',
    from: 'Nürnberg HBF',
    to: 'Erlangen',
    departureScheduled: '11:08',
    departureActual: '11:08',
    arrivalScheduled: '11:49',
    arrivalActual: '11:59',
    stops: 4,
    delayMinutes: 10,
};

const resolvedConnection = {
    id: 3,
    line: 'RE 50',
    from: 'Nürnberg HBF',
    to: 'Regensburg',
    departureScheduled: '11:32',
    departureActual: '11:32',
    arrivalScheduled: '13:01',
    arrivalActual: '13:02',
    stops: 5,
    delayMinutes: 1,
}

const connections = [onTimeConnection, delayedConnection, resolvedConnection];

export async function getBettableConnections(api_token) {
    return [onTimeConnection, delayedConnection];
}

export async function getConnectionById(api_token, id) {
    const conn = connections.find(c => c.id === id);
    if (!conn) {
        console.error('No connection with id ' + id);
    }
    return conn;
}