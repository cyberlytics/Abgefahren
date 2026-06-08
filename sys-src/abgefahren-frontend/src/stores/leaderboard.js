import {defineStore} from "pinia";
import {useAuthStore} from "@/main.js";
import {ref} from "vue";

export const createLeaderBoardStore = (leaderboard_api, user_api) => defineStore('leaderboard', () => {
    const authStore = useAuthStore();

    console.log(leaderboard_api)
    console.log(user_api)


    const leaderboard = ref([])

    async function fetchLeaderboard() {
        if (!authStore.isLoggedIn) {
            return false;
        }

        let users;

        try {
            users = await leaderboard_api.getLeaderboard(authStore.authToken);
        } catch (error) {
            console.error("Error fetching current user:", error);
            return false;
        }
        leaderboard.value = [];
        for (const user of users) {
            let user_data = { rank: 1, name: "Neil Amstrong", won_bets: 100, won_coins: 500, }
            let u = await user_api.getById(authStore.authToken, user.user_id);
            console.log(u)
            user_data.name = u.username;
            user_data.won_coins = u.reward_coins;
            user_data.won_bets = 69;
            user_data.rank = user.rank;
            leaderboard.value.push(user_data);
        }
        console.log(leaderboard)

        return true
    }

    return {
        leaderboard,
        fetchLeaderboard,
    }
})