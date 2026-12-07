// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Folded into the main site: built with base /blog and copied into
// the m3sys.org deploy bundle under blog/.
// https://astro.new/config
export default defineConfig({
  site: 'https://m3sys.org',
  base: '/blog',
  integrations: [sitemap()],
  build: {
    // Keep CSS inlined in the HTML so the deploy bundle is exactly the
    // page files — no separate _astro stylesheet to upload or miss.
    inlineStylesheets: 'always',
  },
});
