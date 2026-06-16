import {beforeEach, describe, expect, it, vi} from "vitest";
import {createPinia, setActivePinia} from "pinia";
import * as connection_api from '../api/connection'
import { createConnectionStore } from "./connection";
import * as auth_store from "@/stores/auth.js";

describe('connection', () => {
    beforeEach(() => {
        setActivePinia(createPinia())
    })

    it('connection fetches bettable', async () => {
        // Arrange
        const t = new Date(Date.now()).toUTCString()
        const te = convertTimeString(t)
        const expectedResult = [
            { id: 1, line: "VALEN", from: "TINO", to: "ROSSI",
                departureScheduled: te, departureActual: te, arrivalScheduled: te, arrivalActual: te,
                stops: "XX", delayMinutes: 0,},
            { id: 2, line: "FRANZ", from: "BECKEN", to: "BAUER",
                departureScheduled: te, departureActual: te, arrivalScheduled: te, arrivalActual: te,
                stops: "XX", delayMinutes: 0,},
        ]


        vi.spyOn(connection_api, 'connection_api').mockImplementation(() => {
                async function getBettableConnections(api_key) {
                    return [
                        { connection_id: 1, line_name: "VALEN", origin_name: "TINO", destination_name: "ROSSI",
                            departure_planned_at: t, departure_actual_at: t, arrival_planned_at: t, arrival_actual_at: t,
                            stops: "XX", delayMinutes: 0,},
                        { connection_id: 2, line_name: "FRANZ", origin_name: "BECKEN", destination_name: "BAUER",
                            departure_planned_at: t, departure_actual_at: t, arrival_planned_at: t, arrival_actual_at: t,
                            stops: "XX", delayMinutes: 0,},
                    ]
                }

                return {getBettableConnections}
            }
        )

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => {
            return {isLoggedIn: true}
        })

        const cs = createConnectionStore(connection_api.connection_api())()

        // Act
        const result = await cs.fetchBettableConnections()

        // Assert
        expect(result).toBe(true)
        expect(cs.noConnections).toBe(false)
        expect(expectedResult).toStrictEqual(cs.bettableConnections)
    })

    it('connection drops connection', async () => {
        // Arrange
        const t = new Date(Date.now()).toUTCString()
        const te = convertTimeString(t)
        const expectedResult = [
            { id: 1, line: "VALEN", from: "TINO", to: "ROSSI",
                departureScheduled: te, departureActual: te, arrivalScheduled: te, arrivalActual: te,
                stops: "XX", delayMinutes: 0,},
        ]

        const secondCon = { id: 2, line: "FRANZ", from: "BECKEN", to: "BAUER",
            departureScheduled: te, departureActual: te, arrivalScheduled: te, arrivalActual: te,
            stops: "XX", delayMinutes: 0,}

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => {
            return {isLoggedIn: true}
        })

        const cs = createConnectionStore(connection_api.connection_api())()
        cs.bettableConnections.push(expectedResult[0])
        cs.bettableConnections.push(secondCon)

        // Act
        cs.dropConnection(secondCon.id)

        // Assert
        expect(cs.noConnections).toBe(false)
        expect(expectedResult).toStrictEqual(cs.bettableConnections)
    })

    it('connection no connections', async () => {
        // Arrange
        const expectedResult = []

        vi.spyOn(connection_api, 'connection_api').mockImplementation(() => {
                async function getBettableConnections(api_key) {
                    return []
                }

                return {getBettableConnections}
            }
        )

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => {
            return {isLoggedIn: true}
        })

        const cs = createConnectionStore(connection_api.connection_api())()

        // Act
        const result = cs.fetchBettableConnections()

        // Assert
        expect(cs.noConnections).toBe(true)
        expect(expectedResult).toStrictEqual(cs.bettableConnections)
        expect(cs.noConnections).toBe(true)
    })
})

function convertTimeString(utcString) {
    const date = new Date(utcString)
    return date.toLocaleString("de-DE",  {hour: '2-digit', minute:'2-digit'})
}