import LeaderboardItem from "@/components/LeaderboardItem.vue";
import { expect, describe, it } from "vitest";
import { mount } from "@vue/test-utils";

describe("LeaderboardItem.vue", () => {

    it.each([
        [[1,"vale_rossi",5,6,"hans"], ['border-[var(--color-gold-dim)]', 'bg-surface'],['border-r-[var(--color-gold-dim)]']],
        [[2,"vale_rossi",5,6,"hans"], ['border-[var(--color-silver)]', 'bg-surface'],['border-r-[var(--color-silver)]']],
        [[3,"vale_rossi",5,6,"hans"], ['border-[var(--color-bronze)]', 'bg-surface'],['border-r-[var(--color-bronze)]']],
        [[4,"vale_rossi",5,6,"hans"], ['border-border', 'mb-[-2px]', 'bg-surface'],['border-r-border']],
        [[4,"hans",5,6,"hans"], ['border-fg-primary', 'bg-(--color-background)', 'sticky', 'top-[calc(var(--main-margin-top)+42px)]',  'bottom-[calc(var(--main-margin-bottom)+1rem)]', 'sm:bottom-[calc(var(--main-margin-bottom-sm)+1rem)]'], ['border-r-border']]
    ])('LeaderboardItem tests, rank: %i', async(props_array, ex1, ex2) => {
        // Arrange
        const pr = {rank: props_array[0], name: props_array[1], won_bets: props_array[2], won_coins: props_array[3], player_name: props_array[4]};

        // Act
        const wrapper = mount(LeaderboardItem, {props: pr})

        // Assert
        const divFirst = wrapper.get("div");

        for (let i = 0, len = ex1.length; i < len; i++) {
            expect(divFirst.classes()).toContain(ex1[i])
        }

        for (let i = 0, len = ex2.length; i < len; i++) {
            expect(divFirst.get("div").classes()).toContain(ex2[i])
        }

        // exclude player name
        for (let i = 0; i < props_array.length - 1; i++) {
            expect(wrapper.text()).toContain(props_array[i]);
        }
    })
})
