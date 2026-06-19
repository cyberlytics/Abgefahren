import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vitest/config'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
    plugins: [vue()],

    test: {
        environment: 'jsdom',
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