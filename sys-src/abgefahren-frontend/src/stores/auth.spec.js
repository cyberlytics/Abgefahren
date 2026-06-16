import { setActivePinia, createPinia } from 'pinia'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { createAuthStore, constants } from './auth'
import * as auth_api from '../api/auth'

function mockLocalStorage() {
    let store = {}

    return {
        getItem: vi.fn((key) =>
            {
                return store[key] ?? null
            }),
        setItem: vi.fn((key, value) => {
            store[key] = value.toString()
        }),
        removeItem: vi.fn((key) => {
            delete store[key]
        }),
        clear: vi.fn(() => {
            store = {}
        }),
    }
}
vi.stubGlobal('localStorage', mockLocalStorage())

describe('auth', () => {
    beforeEach(() => {
        localStorage.clear()
        setActivePinia(createPinia())
    })

    it('logs in', async () => {
        // Arrange
        const expectedApiKey = '1337'
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {
                async function login(user, password) {
                    const options = { status: 200, statusText: 'OK' }
                    return new Response(JSON.stringify({ api_key: expectedApiKey }), options)
                }

                return { login }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result = await as.login('test', 'test')

        // Assert
        expect(result).toBe(true)
        expect(as.authToken).toBe(expectedApiKey)
        expect(as.isLoggedIn).toBe(true)
    })

    it('logs not in', async () => {
        // Arrange
        const expectedApiKey = null
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {
                async function login(user, password) {
                    const options = { status: 401, statusText: 'Error: Unauthorized' }
                    return new Response(JSON.stringify({ detail: 'Invalid attributes or request parameters' }), options)
                }

                return { login }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.login('test', 'test')

        // Assert
        expect(result).toBe(false)
        expect(as.authToken).toBe(null)
        expect(as.isLoggedIn).toBe(false)
    })

    it('logs out', async () => {
        // Arrange
        const expectedApiKey = null
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {
                async function logout() {
                    const options = { status: 200, statusText: 'Success' }
                    return new Response(null, options)
                }

                return { logout }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.logout()

        // Assert
        expect(result).toBe(true)
        expect(as.authToken).toBe(null)
        expect(as.isLoggedIn).toBe(false)
    })

    it('signs up', async () => {
        // Arrange
        const expectedApiKey = '1337'
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {
                async function login(user, password) {
                    const options = { status: 200, statusText: 'OK' }
                    return new Response(JSON.stringify({ api_key: expectedApiKey }), options)
                }

                async function create(user, password) {
                    const options = { status: 200, statusText: 'OK' }
                    return new Response(null, options)
                }

                return { login, create }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.signup('test', 'test')

        // Assert
        expect(result).toBe(constants.SUCCESS)
        expect(as.authToken).toBe(expectedApiKey)
        expect(as.isLoggedIn).toBe(true)
    })

    it('signs not up with conflict', async () => {
        // Arrange
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {

                async function create(user, password) {
                    const options = { status: 409, statusText: 'conflict' }
                    return new Response(null, options)
                }

                return { create }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.signup('test', 'test')

        // Assert
        expect(result).toBe(constants.CONFLICT)
        expect(as.authToken).toBe(null)
        expect(as.isLoggedIn).toBe(false)
    })

    it('signs not up with login failure', async () => {
        // Arrange
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {

                async function create(user, password) {
                    const options = { status: 200, statusText: 'OK' }
                    return new Response(null, options)
                }

                async function login(user, password) {
                    const options = { status: 400, statusText: 'error' }
                    return new Response(JSON.stringify({detail: 'Invalid attributes or request parameters'}), options)
                }

                return { login, create }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.signup('test', 'test')

        // Assert
        expect(result).toBe(constants.FAILURE)
        expect(as.authToken).toBe(null)
        expect(as.isLoggedIn).toBe(false)
    })

    it('signs not up with response not ok', async () => {
        // Arrange
        vi.spyOn(auth_api, 'auth_api').mockImplementation(() =>
            {
                async function create(user, password) {
                    const options = { status: 404, statusText: 'Not Found' }
                    return new Response(null, options)
                }

                return { create }
            }
        )

        const as= createAuthStore(auth_api.auth_api())()

        // Act
        const result= await as.signup('test', 'test')

        // Assert
        expect(result).toBe(404)
        expect(as.authToken).toBe(null)
        expect(as.isLoggedIn).toBe(false)
    })
})