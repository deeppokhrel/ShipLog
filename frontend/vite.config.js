import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Vite is the dev server + build tool. The react plugin adds JSX support
// and fast refresh (component updates in the browser without a full reload).
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173, // matches what we told the backend's CORS config to allow
  },
})