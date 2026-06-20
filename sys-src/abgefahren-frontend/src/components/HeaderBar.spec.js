import HeaderBar from "./HeaderBar.vue";
import { expect, describe, it, vi, afterEach } from "vitest";
import {mount, RouterLinkStub} from "@vue/test-utils";

let isLoggedIn = true;
let returnLogout = true;
const logout = vi.fn(() => { return returnLogout })
const uR = vi.fn()
const a_coins = 5, r_coins = 6;

vi.mock(import('@/main.js'), () => {
    function useAuthStore() {
        return { isLoggedIn: isLoggedIn, logout: logout }
    }

    function useUserStore() {
        return { current: { available_coins: a_coins, reward_coins: r_coins } }
    }

    return { useAuthStore, useUserStore }
})

vi.mock(import('vue-router'), () => ({
    useRouter: () => ({
        push: uR
    })
}))

describe("HeaderBar.vue", () => {
    afterEach(() => {
        vi.clearAllMocks();
        vi.resetAllMocks();
    });

    it.each([
        [true, ['Logout', a_coins, r_coins], ['Login']],
        [false,  ['Login'], ['Logout']],
    ])
    ('HeaderBar is logged in', async(loggedIn, expectedText, unexpectedTest) => {
        // Arrange
        isLoggedIn = loggedIn;
        // Act
        const wrapper = mount(HeaderBar)

        // Assert
        for (let i = 0; i < expectedText.length; i++) {
            expect(wrapper.text()).toContain(expectedText[i]);
        }
        for (let i = 0; i < unexpectedTest.length; i++) {
            expect(wrapper.text()).not.toContain(unexpectedTest[i]);
        }
    })

    it("logs out", async () => {
        isLoggedIn = true;
        returnLogout = true;
        // Act
        const wrapper = mount(HeaderBar)
        await wrapper.get("button").trigger("click")
        // Assert
        expect(logout).toHaveBeenCalled()
        expect(uR).toHaveBeenCalled()
    })

    it("logs out failed", async () => {
        isLoggedIn = true;
        returnLogout = false;
        // Act
        const wrapper = mount(HeaderBar)
        await wrapper.get("button").trigger("click")
        // Assert
        expect(logout).toHaveBeenCalled()
        expect(uR).not.toHaveBeenCalled()
    })
})
