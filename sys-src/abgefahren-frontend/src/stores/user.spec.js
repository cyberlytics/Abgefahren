import {beforeEach, describe, expect, it, vi} from "vitest";
import {createPinia, setActivePinia} from "pinia";
import * as users_api from '../api/user'
import { createUserStore } from "./user";
import * as auth_store from "@/stores/auth.js";

describe('user', () => {
    beforeEach(() => {
        setActivePinia(createPinia())
    })

    it('user fetches current', async () => {
        // Arrange
        const expectedResult = { username: "Vale Rossi", available_coins: 25, reward_coins: 30, counter_bets_spend_coins: 10, }


        vi.spyOn(users_api, 'user_api').mockImplementation(() => {
                async function getCurrent(api_key) {
                    return expectedResult
                }

                return {getCurrent}
            }
        )

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => {
            return {isLoggedIn: true}
        })

        const us = createUserStore(users_api.user_api())()

        // Act
        const result = await us.fetchCurrent()

        // Assert
        expect(result).toBe(true)
        expect(expectedResult).toStrictEqual(us.current)
    })

    it('user fails login', async () => {
        // Arrange
        const expectedResult = { username: "", available_coins: 0, reward_coins: 0, counter_bets_spend_coins: 0, }

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => {
            return {isLoggedIn: false}
        })

        const us = createUserStore(null)()

        // Act
        const result = await us.fetchCurrent()

        // Assert
        expect(result).toBe(false)
        expect(expectedResult).toStrictEqual(us.current)
    })

    it('user spends coins', async () => {
        // Arrange
        const startCoins = 60
        const subCoins = 10

        const us = createUserStore(null)()

        us.current.available_coins = startCoins
        // Act
        us.spendCoins(subCoins)

        // Assert
        expect(startCoins-subCoins).toBe(us.current.available_coins)
    })

    it('user spends coins has min at zero', async () => {
        // Arrange
        const startCoins = 20
        const subCoins = 30

        const us = createUserStore(null)()

        us.current.available_coins = startCoins
        // Act
        us.spendCoins(subCoins)

        // Assert
        expect(0).toBe(us.current.available_coins)
    })
})