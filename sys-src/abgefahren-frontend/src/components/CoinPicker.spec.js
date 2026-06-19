import CoinPicker from "@/components/CoinPicker.vue";
import { expect, describe, it } from "vitest";
import { mount } from "@vue/test-utils"
import {NO_COINS} from "@/api/constants.js";

describe("CoinPicker.vue", () => {

    it('CoinPicker works fully', async () => {
        // Arrange
        const validValues = [1, 5, 10, 20]

        // Act
        const wrapper = mount(CoinPicker, {

        })

        // Assert
        for (let i = 0; i < validValues.length; i++) {
            expect(wrapper.text()).toContain(validValues[i])
        }
    })

    it('CoinPicker works with smaller max', async () => {
        // Arrange
        const validValues = [1, 5, 10]
        const max = 18

        // Act
        const wrapper = mount(CoinPicker, {
            props: { maximum: max },
        })

        // Assert
        for (let i = 0; i < validValues.length; i++) {
            expect(wrapper.text()).toContain(validValues[i])
        }
        expect(wrapper.text()).not.toContain(max)
    })

    it('CoinPicker no coins', async () => {
        // Arrange
        const validValue = 0
        const invalidValues = [1, 5, 10, 20]

        // Act
        const wrapper = mount(CoinPicker, {
            props: { maximum: validValue, minimum: validValue },
        })

        // Assert
        expect(wrapper.text()).toContain(NO_COINS)
        for (let i = 0; i < invalidValues.length; i++) {
            expect(wrapper.text()).not.toContain(invalidValues[i])
        }
    })
})