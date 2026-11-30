// @ts-check
import { defineConfig } from 'astro/config';
import remarkMath from 'remark-math';
import remarkToc from 'remark-toc';
import rehypeKatex from 'rehype-katex';
import sitemap from '@astrojs/sitemap';
import { readdirSync, readFileSync } from 'node:fs';

// Projects without a writeup build as meta-refresh redirects to an external URL
// (see src/pages/projects/[slug].astro); keep those, and the 404, out of the sitemap.
const redirectProjects = readdirSync('./src/content/projects')
  .filter((f) => f.endsWith('.md'))
  .filter((f) => {
    const src = readFileSync(`./src/content/projects/${f}`, 'utf8');
    return /^hasWriteup:\s*false\s*$/m.test(src) && /^(externalUrl|liveUrl|githubUrl):/m.test(src);
  })
  .map((f) => `/projects/${f.replace(/\.md$/, '')}/`);
const sitemapExcluded = new Set(['/404/', ...redirectProjects]);

// https://astro.build/config
export default defineConfig({
  base: '/',
  markdown: {
    remarkPlugins: [remarkMath, [remarkToc, { heading: 'Contents'}]],
    rehypePlugins: [rehypeKatex],
    shikiConfig: {
      theme: 'one-dark-pro',
      wrap: true
    }
  },
  site: 'https://fowdar.dev/',
  integrations: [sitemap({ filter: (page) => !sitemapExcluded.has(new URL(page).pathname) })]
});
