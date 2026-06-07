import {createApp, reactive} from 'vue'
import { createRouter, createWebHistory } from 'vue-router'

import App from './App.vue'
import BetCardDemo from "@/views/BetCardDemo.vue";
import NewCounterBet from "@/views/NewCounterBet.vue";
import NewBet from "@/views/NewBet.vue";
import Leaderboard from "@/views/Leaderboard.vue";
import Profile from "@/views/Profile.vue";
import HeaderBar from "@/components/HeaderBar.vue";
import BottomNavBar from "@/components/BottomNavBar.vue";
import Login from "@/views/Login.vue";
import HeaderBarLogin from "@/components/HeaderBarLogin.vue";
import Bets from "@/views/Bets.vue";
import {createPinia} from "pinia";
import {useAuthStore} from "@/stores/auth.js";

const pinia = createPinia()

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'Default',
            redirect: '/leaderboard',
            meta: { authRequired: false },
        },
        {
            path: '/demo',
            name: 'BetsDemo',
            components: {
                header: HeaderBar,
                default: BetCardDemo,
                footer: BottomNavBar,
            },
            meta: { authRequired: false },
        },

        {
            path: '/bets',
            name: 'Bets',
            components: {
                header: HeaderBar,
                default: Bets,
                footer: BottomNavBar,
            },
            meta: { authRequired: true },
        },
        {
            path: '/new-counter-bet',
            name: 'New Counter Bet',
            components: {
                header: HeaderBar,
                default: NewCounterBet,
                footer: BottomNavBar,
            },
            meta: { authRequired: true },
        },
        {
            path: '/new-bet',
            name: 'New Bet',
            components: {
                header: HeaderBar,
                default: NewBet,
                footer: BottomNavBar,
            },
            meta: { authRequired: true },
        },
        {
            path: '/leaderboard',
            name: 'Leaderboard',
            components: {
                header: HeaderBar,
                default: Leaderboard,
                footer: BottomNavBar,
            },
            meta: { authRequired: false },
        },
        {
            path: '/profile',
            name: 'Profile',
            components: {
                header: HeaderBar,
                default: Profile,
                footer: BottomNavBar,
            },
            meta: { authRequired: true },
        },
        {
            path: '/login',
            name: 'Login',
            components: {
                header: HeaderBarLogin,
                default: Login,
            },
            meta: { authRequired: false },
        }
    ]
})

router.beforeEach( (to) => {
    const authStore = useAuthStore();

    if (to.meta.authRequired === true && !authStore.isLoggedIn) {
        console.debug("Redirecting to login page due to missing credentials.");
        return '/login';
    }
})

createApp(App)
    .use(router)
    .use(pinia)
    .mount('#app')
