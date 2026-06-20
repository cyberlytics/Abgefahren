import {createApp} from 'vue'
import { createRouter, createWebHistory } from 'vue-router'

import App from './App.vue'
import NewCounterBet from "@/views/NewCounterBet.vue";
import NewBet from "@/views/NewBet.vue";
import Leaderboard from "@/views/Leaderboard.vue";
import Profile from "@/views/Profile.vue";
import HeaderBar from "@/components/HeaderBar.vue";
import BottomNavBar from "@/components/BottomNavBar.vue";
import Login from "@/views/Login.vue";
import HeaderBarLogin from "@/components/HeaderBarLogin.vue";
import Bets from "@/views/Bets.vue";
import CreateAccount from "@/views/CreateAccount.vue";
import {createPinia} from "pinia";
import {createAuthStore} from "@/stores/auth.js";
import {createConnectionStore} from "@/stores/connection.js";
import {auth_api} from '@/api/auth.js'
import {connection_api} from '@/api/connection.js'
import {bet_api} from '@/api/bet.js';
import {user_api} from './api/user.js';
import {leaderboard_api} from './api/leaderboard.js';
import {createBetStore} from "@/stores/bet.js";
import {createUserStore} from "@/stores/user.js";
import {createLeaderBoardStore} from "@/stores/leaderboard.js";
import {apiUrl} from "@/api/constants.js";

const pinia = createPinia()

const auth = auth_api(apiUrl);
export const useLeaderboardStore = createLeaderBoardStore(leaderboard_api(apiUrl), user_api(apiUrl), auth);
export const useAuthStore = createAuthStore(auth);
export const useConnectionStore = createConnectionStore(connection_api(apiUrl), auth);
export const useBetStore = createBetStore(bet_api(apiUrl), connection_api(apiUrl), user_api(auth), auth);
export const useUserStore = createUserStore(user_api(apiUrl), auth);

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            name: 'Default',
            redirect: '/login',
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
            meta: { authRequired: true },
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
        },
        {
            path: '/createaccount',
            name: 'Create Account',
            components: {
                header: HeaderBarLogin,
                default: CreateAccount,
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
