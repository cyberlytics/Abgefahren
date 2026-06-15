export function convertConnections(apiConnection)
{
    const timeOpts =  {hour: '2-digit', minute:'2-digit'};

    return {
        id: apiConnection.connection_id,
        line: apiConnection.line_name,
        from: apiConnection.origin_name,
        to: apiConnection.destination_name,
        departureScheduled: new Date(apiConnection.departure_planned_at).toLocaleTimeString("de-DE", timeOpts),
        departureActual: new Date(apiConnection.departure_actual_at).toLocaleTimeString("de-DE", timeOpts),
        arrivalScheduled: new Date(apiConnection.arrival_planned_at).toLocaleTimeString("de-DE", timeOpts),
        arrivalActual: new Date(apiConnection.arrival_actual_at).toLocaleTimeString("de-DE", timeOpts),
        stops: "XX",
        delayMinutes: apiConnection.arrival_actual_at - apiConnection.arrival_planned_at,
    }
}