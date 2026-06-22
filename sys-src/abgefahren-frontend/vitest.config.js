import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vitest/config'
import vue from '@vitejs/plugin-vue'
import {createRouterMatcher as path} from "vue-router";

export default defineConfig({
    plugins: [vue()],

    test: {
        environment: 'jsdom',
        setupFiles: './test_setup.js',
        coverage: {
            provider: 'v8',
            reporter: ['text', 'html'],
            alL: true,
            include: [
                'src/**/*.js',
                'src/**/*.vue'
            ],
            exclude: [
                'src/main.js',
                'src/api/constants.js',
                'src/App.vue'
            ]
        },
    },
    resolve: {
        alias: {
            '@': fileURLToPath(new URL('./src', import.meta.url))
        },
    },
})