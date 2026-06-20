import {beforeEach, describe, expect, it, vi} from "vitest";
import {createPinia, setActivePinia} from "pinia";
import * as bet_api from '../api/bet'
import * as connection_api from '../api/connection.js'
import * as connection_store from './connection.js'
import * as user_store from './user.js'
import { createBetStore } from "./bet";
import * as auth_store from "@/stores/auth.js";
import * as utils from "@/utils"
import * as user_api from "@/api/user.js";

describe('bet', () => {
    beforeEach(() => {
        setActivePinia(createPinia())
    })

    it('bet fetches bets', async () => {
        // Arrange
        const expectedResultResolved = [
            {connection: "Valentino Rossi", bet: {connection_id: 1, name: "Franz"}},
            {connection: "Valentino Rossi", bet: {connection_id: 2, name: "Beckenbauer"}}
        ]
        const expectedResultOpen = [
            {connection: "Valentino Rossi", bet: {connection_id: 3, name: "Jan"}},
            {connection: "Valentino Rossi", bet: {connection_id: 4, name: "Hus"}}
        ]

        vi.spyOn(bet_api, 'bet_api').mockImplementation(() => {
            async function getResolvedBets(api_key) {
                return [{connection_id: 1, name: "Franz"},{connection_id: 2, name: "Beckenbauer"}]
            }
            async function getOpenBets(api_key) {
                return [{connection_id: 3, name: "Jan"},{connection_id: 4, name: "Hus"}]
            }
            return {getResolvedBets, getOpenBets}
        })

        vi.spyOn(connection_api, 'connection_api').mockImplementation(() => {
                async function getConnectionById(api_key, id) {
                    return "Valentino Rossi"
                }
                return {getConnectionById}
        })

        vi.spyOn(utils, 'convertConnections').mockImplementation((a) => {
            return "Valentino Rossi"
        })

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => { return () => {return {isLoggedIn: true}}})

        const bs = createBetStore(bet_api.bet_api(), connection_api.connection_api())()

        // Act
        const result = await bs.fetchBets()

        // Assert
        expect(result).toBe(true)
        expect(expectedResultOpen).toStrictEqual(bs.openBets)
        expect(expectedResultResolved).toStrictEqual(bs.resolvedBets)
    })

    it('bet places bets', async () => {
        // Arrange
        const expectedBet = {type: 1, amount: 1}
        const expectedId = 1337

        vi.spyOn(bet_api, 'bet_api').mockImplementation(() => {
            async function placeBet(a,b,c) {
                return 200
            }
            return {placeBet}
        })

        const dropConnection = vi.fn()
        vi.spyOn(connection_store, 'createConnectionStore').mockImplementation(() => {
            return () => {return {dropConnection}}
        })

        const spendCoins = vi.fn()
        vi.spyOn(user_store, 'createUserStore').mockImplementation((a) => {
            return () => {return {spendCoins}}
        })

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => { return () => {return {isLoggedIn: true}}})

        const bs = createBetStore(bet_api.bet_api(), connection_api.connection_api(), user_api.user_api())()

        // Act
        await bs.placeBet(expectedBet, expectedId)

        // Assert
        expect(spendCoins).toHaveBeenCalledWith(expectedBet.amount)
        expect(dropConnection).toHaveBeenCalledWith(expectedId)
        expect(spendCoins).toHaveBeenCalledTimes(1)
        expect(dropConnection).toHaveBeenCalledTimes(1)
        expect(bs.hasPlacedError).toBe(false)
        expect(bs.placedError).toBe("")
    })

    it('bet places error', async () => {
        // Arrange
        const bet = {type: 1, amount: 1}
        const id = 1337

        vi.spyOn(bet_api, 'bet_api').mockImplementation(() => {
            async function placeBet(a,b,c) {
                return 400
            }
            return {placeBet}
        })

        const dropConnection = vi.fn()
        vi.spyOn(connection_store, 'createConnectionStore').mockImplementation(() => {
            return {dropConnection}
        })

        const spendCoins = vi.fn()
        vi.spyOn(user_store, 'createUserStore').mockImplementation((a) => {
            return {spendCoins}
        })

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => { return () => {return {isLoggedIn: true}}})

        const bs = createBetStore(bet_api.bet_api(), connection_api.connection_api(), user_api.user_api())()

        // Act
        await bs.placeBet(bet, id)

        // Assert
        expect(spendCoins).toHaveBeenCalledTimes(0)
        expect(dropConnection).toHaveBeenCalledTimes(0)
        expect(bs.hasPlacedError).toBe(true)
        expect(bs.placedError).toBe("Failed to place bet!")
    })
})