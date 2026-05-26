import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import BetCardDemo from "@/views/BetCardDemo.vue";
import NewCounterBet from "@/views/NewCounterBet.vue";
import NewBet from "@/views/NewBet.vue";
import Leaderboard from "@/views/Leaderboard.vue";
import Profile from "@/views/Profile.vue";

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'Default',
            redirect: '/leaderboard',
        },
        {
            path: '/bets',
            name: 'Bets',
            component: BetCardDemo, // Enough for now
        },
        {
            path: '/new-counter-bet',
            name: 'New Counter Bet',
            component: NewCounterBet,
        },
        {
            path: '/new-bet',
            name: 'New Bet',
            component: NewBet,
        },
        {
            path: '/leaderboard',
            name: 'Leaderboard',
            component: Leaderboard,
        },
        {
            path: '/profile',
            name: 'Profile',
            component: Profile,
        }
    ]
})

createApp(App).use(router).mount('#app')
