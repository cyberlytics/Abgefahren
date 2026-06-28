import {beforeEach, describe, expect, it, vi} from "vitest";
import {createPinia, setActivePinia} from "pinia";
import * as ldb_api from '../api/leaderboard.js'
import * as users_api from '../api/user'
import { createLeaderBoardStore } from "./leaderboard";
import * as auth_store from "@/stores/auth.js";

describe('leaderboard', () => {
    beforeEach(() => {
        setActivePinia(createPinia())
    })

    it('leaderboard works', async () => {
        // Arrange
        const expectedResult = [
            { rank: 1, name: "Neil Amstrong", won_bets: "-", won_coins: 20, },
            { rank: 2, name: "Valentino Rossi", won_bets: "-", won_coins: 10, },
            { rank: 3, name: "Franz Beckenbauer", won_bets: "-", won_coins: 5, }]

        vi.spyOn(ldb_api, 'leaderboard_api').mockImplementation(() => {
                async function getLeaderboard(api_key) {
                    return [ { rank: 1, user_id: 1, }, { rank: 2, user_id: 3, }, { rank: 3, user_id: 2, } ]
                }

                return {getLeaderboard}
            }
        )

        vi.spyOn(users_api, 'user_api').mockImplementation(() => {
                async function getById(api_key, user_id) {
                    let body = { username: "Neil Amstrong", profile_picture_base64: "", reward_coins: 20 }
                    if (user_id === 2) {
                        body = { username: "Franz Beckenbauer", profile_picture_base64: "", reward_coins: 5 }
                    }
                    if (user_id === 3) {
                        body = { username: "Valentino Rossi", profile_picture_base64: "", reward_coins: 10 }
                    }
                    return body
                }

                return {getById}
            }
        )

        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => { return () => {return {isLoggedIn: true}}})

        const ls = createLeaderBoardStore(ldb_api.leaderboard_api(), users_api.user_api())()

        // Act
        const result = await ls.fetchLeaderboard()

        // Assert
        expect(result).toBe(true)
        expect(expectedResult).toStrictEqual(ls.leaderboard)
    })

    it('leaderboard no auth', async () => {
        // Arrange
        const expectedResult = []
        vi.spyOn(auth_store, 'createAuthStore').mockImplementation(() => { return () => {return {isLoggedIn: false}}})

        const ls = createLeaderBoardStore(null, null)()

        // Act
        const result = await ls.fetchLeaderboard()

        // Assert
        expect(result).toBe(false)
        expect(expectedResult).toStrictEqual(ls.leaderboard)
    })
})
