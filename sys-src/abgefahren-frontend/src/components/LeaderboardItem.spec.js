import LeaderboardItem from "@/components/LeaderboardItem.vue";
import { expect, describe, it } from "vitest";
import { mount } from "@vue/test-utils"

describe("LeaderboardItem.vue", () => {

    it('LeaderboardItem first place', async () => {
        // Arrange
        const rank = 1, name = "vale_rossi", wb = 5, wc = 6, pn = "hans"
        const expectedClassesFirst = ['border-[var(--color-gold-dim)]', 'bg-surface']
        const expectedClassesSecond = ['border-r-[var(--color-gold-dim)]']

        // Act
        const wrapper = mount(LeaderboardItem, {
            props: { rank: rank, name: name, won_bets: wb, won_coins: wc, player_name: pn,}
        })

        // Assert
        expect(wrapper.text()).toContain(rank)
        expect(wrapper.text()).toContain(name)
        expect(wrapper.text()).toContain(wb)
        expect(wrapper.text()).toContain(wc)

        const divFirst = wrapper.get("div")

        for (let i = 0, len = expectedClassesFirst.length; i < len; i++) {
            expect(divFirst.classes()).toContain(expectedClassesFirst[i])
        }

        for (let i = 0, len = expectedClassesSecond.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(expectedClassesSecond[i])
        }
    })

    it('LeaderboardItem second place', async () => {
        // Arrange
        const rank = 2, name = "vale_rossi", wb = 5, wc = 6, pn = "hans"
        const expectedClassesFirst = ['border-[var(--color-silver)]', 'bg-surface']
        const expectedClassesSecond = ['border-r-[var(--color-silver)]']

        // Act
        const wrapper = mount(LeaderboardItem, {
            props: { rank: rank, name: name, won_bets: wb, won_coins: wc, player_name: pn,}
        })

        // Assert
        expect(wrapper.text()).toContain(rank)
        expect(wrapper.text()).toContain(name)
        expect(wrapper.text()).toContain(wb)
        expect(wrapper.text()).toContain(wc)

        const divFirst = wrapper.get("div")

        for (let i = 0, len = expectedClassesFirst.length; i < len; i++) {
            expect(divFirst.classes()).toContain(expectedClassesFirst[i])
        }

        for (let i = 0, len = expectedClassesSecond.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(expectedClassesSecond[i])
        }
    })

    it('LeaderboardItem third place', async () => {
        // Arrange
        const rank = 3, name = "vale_rossi", wb = 5, wc = 6, pn = "hans"
        const expectedClassesFirst = ['border-[var(--color-bronze)]', 'bg-surface']
        const expectedClassesSecond = ['border-r-[var(--color-bronze)]']

        // Act
        const wrapper = mount(LeaderboardItem, {
            props: { rank: rank, name: name, won_bets: wb, won_coins: wc, player_name: pn,}
        })

        // Assert
        expect(wrapper.text()).toContain(rank)
        expect(wrapper.text()).toContain(name)
        expect(wrapper.text()).toContain(wb)
        expect(wrapper.text()).toContain(wc)

        const divFirst = wrapper.get("div")

        for (let i = 0, len = expectedClassesFirst.length; i < len; i++) {
            expect(divFirst.classes()).toContain(expectedClassesFirst[i])
        }

        for (let i = 0, len = expectedClassesSecond.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(expectedClassesSecond[i])
        }
    })


    it('LeaderboardItem no special rank', async () => {
        // Arrange
        const rank = 4, name = "vale_rossi", wb = 5, wc = 6, pn = "hans"
        const expectedClassesFirst = ['border-border', 'mb-[-2px]', 'bg-surface']
        const expectedClassesSecond = ['border-r-border']

        // Act
        const wrapper = mount(LeaderboardItem, {
            props: { rank: rank, name: name, won_bets: wb, won_coins: wc, player_name: pn,}
        })

        // Assert
        expect(wrapper.text()).toContain(rank)
        expect(wrapper.text()).toContain(name)
        expect(wrapper.text()).toContain(wb)
        expect(wrapper.text()).toContain(wc)

        const divFirst = wrapper.get("div")

        for (let i = 0, len = expectedClassesFirst.length; i < len; i++) {
            expect(divFirst.classes()).toContain(expectedClassesFirst[i])
        }

        for (let i = 0, len = expectedClassesSecond.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(expectedClassesSecond[i])
        }
    })

    it('LeaderboardItem player', async () => {
        // Arrange
        const rank = 4, name = "vale_rossi", wb = 5, wc = 6, pn = "vale_rossi"
        const expectedClassesFirst = ['border-fg-primary', 'bg-(--color-background)', 'sticky', 'top-[calc(var(--main-margin-top)+42px)]',  'bottom-[calc(var(--main-margin-bottom)+1rem)]', 'sm:bottom-[calc(var(--main-margin-bottom-sm)+1rem)]']
        const expectedClassesSecond = ['border-r-border']

        // Act
        const wrapper = mount(LeaderboardItem, {
            props: { rank: rank, name: name, won_bets: wb, won_coins: wc, player_name: pn,}
        })

        // Assert
        expect(wrapper.text()).toContain(rank)
        expect(wrapper.text()).toContain(name)
        expect(wrapper.text()).toContain(wb)
        expect(wrapper.text()).toContain(wc)

        const divFirst = wrapper.get("div")

        for (let i = 0, len = expectedClassesFirst.length; i < len; i++) {
            expect(divFirst.classes()).toContain(expectedClassesFirst[i])
        }

        for (let i = 0, len = expectedClassesSecond.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(expectedClassesSecond[i])
        }
    })
})