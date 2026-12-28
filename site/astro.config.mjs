// @ts-check
import { defineConfig } from 'astro/config';

import tailwindcss from '@tailwindcss/vite';

// https://astro.build/config
export default defineConfig({
  markdown: { shikiConfig: { theme: 'github-light-high-contrast' } },
  vite: {
    plugins: [tailwindcss()]
  }
});
