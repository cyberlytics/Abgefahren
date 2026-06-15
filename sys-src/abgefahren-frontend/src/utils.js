function convertUtcString(utc) {
    if (utc) {
        const timeOpts =  {hour: '2-digit', minute:'2-digit'};
        const date =  new Date(utc)
        const str = date.toLocaleString("de-DE", timeOpts)
        return {
            date,
            str
        }
    } else {
        console.error(utc)
        return {
            date: undefined,
            str: undefined,
        };
    }
}

export function convertConnections(apiConnection)
{
    const arrivalScheduled = convertUtcString(apiConnection.arrival_planned_at);
    const arrivalActual = convertUtcString(apiConnection.arrival_actual_at);

    const millisPerMinute = 60_000
    const delay = arrivalActual.date ? (arrivalActual.date - arrivalScheduled.date) / millisPerMinute : 0;

    return {
        id: apiConnection.connection_id,
        line: apiConnection.line_name,
        from: apiConnection.origin_name,
        to: apiConnection.destination_name,
        departureScheduled: convertUtcString(apiConnection.departure_planned_at).str,
        departureActual: convertUtcString(apiConnection.departure_actual_at).str,
        arrivalScheduled: arrivalScheduled.str,
        arrivalActual: arrivalActual.str,
        stops: "XX",
        delayMinutes: delay,
    }
}