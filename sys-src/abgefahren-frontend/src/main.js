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

export const headerProps = reactive({
    remaining: 40,
    winnings:  10,
    logged_in: true,
})

export const onLogout = () => {
    headerProps.logged_in = false;
} // not really a good idea, but works for now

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
            components: {
                header: HeaderBar,
                default: BetCardDemo,
                footer: BottomNavBar,
            },
            props: {
                header: headerProps,
            }
        },
        {
            path: '/new-counter-bet',
            name: 'New Counter Bet',
            components: {
                header: HeaderBar,
                default: NewCounterBet,
                footer: BottomNavBar,
            },
            props: {
                header: headerProps,
            }
        },
        {
            path: '/new-bet',
            name: 'New Bet',
            components: {
                header: HeaderBar,
                default: NewBet,
                footer: BottomNavBar,
            },
            props: {
                header: headerProps,
            }
        },
        {
            path: '/leaderboard',
            name: 'Leaderboard',
            components: {
                header: HeaderBar,
                default: Leaderboard,
                footer: BottomNavBar,
            },
            props: {
                header: headerProps,
            }
        },
        {
            path: '/profile',
            name: 'Profile',
            components: {
                header: HeaderBar,
                default: Profile,
                footer: BottomNavBar,
            },
            props: {
                header: headerProps,
            }
        },
        {
            path: '/login',
            name: 'Login',
            components:
                {
                    header: HeaderBarLogin,
                    default: Login,
                },
        }
    ]
})

createApp(App).use(router).mount('#app')
