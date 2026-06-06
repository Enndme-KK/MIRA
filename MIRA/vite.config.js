import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',
    port: 8080,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true
      }
    },
    // Keep file serving scoped to only what dev needs.
    // Avoid allowing parent-level node_modules which can trigger Vite's
    // "Unrestricted file system access" warnings.
    fs: {
      allow: [
        fileURLToPath(new URL('./', import.meta.url)),
        fileURLToPath(new URL('../avatar-sdk-web_demo', import.meta.url))
      ],
      // 关闭“Unrestricted file system access ...”这类开发期告警刷屏（仅影响 dev 日志）
      strict: false
    }
  },
  optimizeDeps: {
    // Work around Vite v2 dev FS warnings triggered by some deps' deep imports on Windows paths.
    // This keeps dev logs clean without widening fs.allow unsafely.
    include: ['markdown-it', 'entities']
  },
  css: {
    preprocessorOptions: {
      scss: {
        // keep dev terminal clean for known Sass deprecation spam
        quietDeps: true,
        silenceDeprecations: ['import', 'legacy-js-api', 'global-builtin', 'color-functions']
      }
    }
  },
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  }
})