# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Anti's professional portfolio, live at **https://fowdar.dev** (Cloudflare Pages project `fowdar-dev`). It was copied on 2026-11-30 from `~/Projects/antiraedus-website` with the blog removed: the blog now lives on its own at https://antimatter543.github.io/ (posts at `/blog/<slug>`), and this site only links out to it (nav "Blog ↗", footer, the homepage Writing row, project write-up links). Don't re-add blog pages here; link to `https://antimatter543.github.io/blog/<slug>` instead.

## Development Commands

| Command | Purpose |
|---------|---------|
| `npm run dev` | Start local development server at `localhost:4321` |
| `npm run build` | Build production site to `./dist/` |
| `npm run preview` | Preview production build locally |
| `npm run astro` | Run Astro CLI commands |
| `npm run deploy` | Build, then `wrangler pages deploy dist --project-name fowdar-dev --branch main` (production) |

## Deploying
`npm run deploy` publishes to production (fowdar.dev and www.fowdar.dev are custom domains on the Pages project; they need proxied CNAMEs to `fowdar-dev.pages.dev` in the zone, created 2026-11-30 with the `cf` CLI (`cf dns records list -z fowdar.dev`; wrangler's token has no DNS scope, `cf`'s does). `public/_redirects` 301s `/blog*` and `/rss.xml` to the blog. It cannot do host redirects; www -> apex would need a dashboard Redirect Rule). Needs `wrangler` logged in to Anti's Cloudflare account (OAuth). Source: github.com/Antimatter543/fowdar.dev. Pushing to `main` auto-deploys via `.github/workflows/deploy.yml` (needs repo secret `CLOUDFLARE_API_TOKEN`, an account token with Cloudflare Pages: Edit; the job skips with a warning if it is missing). `npm run deploy` still works for manual deploys. A non-`main` `--branch` gives a preview URL `<branch>.fowdar-dev.pages.dev`. Free plan only.

## SEO / identity
- Name shown everywhere is **Yuvraj Fowdar** (handle Anti / antiraedus): navbar wordmark, hero `<h1>`, About, footer, titles (`<Page> | Yuvraj Fowdar`).
- `Layout.astro` sets the per-page title/description, the canonical on https://fowdar.dev, OG + Twitter tags (default image `public/og-image.png`, 1200x630) and robots. Pass `noindex` for pages that shouldn't be indexed (404).
- `index.astro` emits JSON-LD `Person` + `WebSite` (sameAs: LinkedIn, GitHub, the blog, YouTube).
- Sitemap: `@astrojs/sitemap`, which leaves out the 404 page and project pages that are only external redirects (filter in `astro.config.mjs`). `public/robots.txt` points to it.

## Architecture

### Content Collections
The site uses Astro's content collections system for structured content:

- **Projects Collection** (`src/content/projects/`): Markdown files with frontmatter defining project metadata (title, description, technologies, dates, status, etc.). Projects can either have detailed writeups or link to external URLs
- **Creatives Collection** (`src/content/creatives/`): poems/stories shown at `/creatives`
- **Content Schema** (`src/content/config.ts`): Zod schemas for the projects and creatives collections

### Page Structure
- `src/pages/index.astro`: Main homepage, in order: hero (lensed starfield + name + Anti's line) -> about -> featured projects (Astraedus showcase, then the two shipped-apps panels, then the project rows) -> writing (`WritingLink.astro`: one row linking out to the blog) -> contact
- `src/pages/projects.astro`: Projects showcase page
- `src/pages/creatives.astro` + `src/pages/creatives/[slug].astro`: creative writing
- `src/pages/projects/[slug].astro`: Dynamic project detail pages

### Components
- **Visual system: read `DESIGN.md` first.** The 2026-09-21 "Observatory" revamp: near-black space, starlight-gold accent, Instrument Serif for headings/voice lines, JetBrains Mono for meta, Inter body, flat editorial layout (rows + hairlines, no glass cards, no pills, motion budget spent only on the hero sky and the Astraedus emblem). Tokens live in `Layout.astro`; legacy names (`--primary-color`, `--glass-*`, `--radius-lg/xl`) are mapped onto the new tokens so old code degrades gracefully, but new code should use the new names.
- `src/components/`: Reusable Astro components for sections (Hero, Manifesto, About, Projects, Writing, Contact, Navbar, Footer)
  - `HeroSection.astro` + `src/utils/observatory-sky.js`: the first screen. The canvas is a 3-layer parallax starfield with a real point-mass gravitational lens (theta+/theta- images, Einstein ring), an idle Lissajous wander confined to the upper sky, pointer-follow while hovered, occasional meteors, theme-aware colors (parchment star chart in light), a static render under `prefers-reduced-motion`, and it pauses when offscreen. The headline is Anti's own About line.
  - The xkcd #137 strip is intentionally NOT on the portfolio; it lives on the blog.
  - `AstraedusShowcase.astro`: The first, full-width row of Featured Projects: the Astraedus autonomous-agent card linking to github.com/astraedus. The ouroboros (`public/images/astraedus-ouroboros.svg`, vectorised from the GitHub avatar) is painted through a CSS `mask-image`, so the same silhouette is monochrome at rest and an animated fire gradient on hover; rings, embers and the background wash all swap cool -> warm on hover. Tagline is a constant in the frontmatter.
  - `ShippedAppsRow.astro`: The second row of Featured Projects: two larger cards for the shipped Android apps (Nudge, SoulSync). Card copy (tagline, badges, the "why" quote) is defined in the component's frontmatter, while images and links are pulled from the projects collection via `getEntry` so they stay single-sourced with the project pages. Formerly a standalone `AppsSection`; the `#apps` id is kept on the row for old deep links.
  - `ProjectGrid.astro` accepts an `exclude` prop (array of slugs); `ProjectsSection` passes `['nudge', 'soulsync']` so the apps are not shown twice.
- `src/layouts/`: Base layouts including main Layout.astro with global styles and metadata

### Utilities
- `src/utils/projects.ts`: Helper functions for working with project data including filtering, sorting, and formatting

### Styling
Global styles are defined in `src/layouts/Layout.astro` with CSS custom properties for theming. The site uses Inter font from Google Fonts.

**Light-theme overrides inside component `<style>` blocks MUST use `:global([data-theme="light"]) .selector`.** A bare `[data-theme="light"] .selector` gets scoped by Astro to `[data-astro-cid-x][data-theme="light"] ...`, and since `<html>` never carries the scope attribute the rule silently never matches (every such rule on the site was dead CSS until 2026-09-21). Verify a new override with `getComputedStyle` in the browser, not by reading the source.

## Content Management

### Adding Projects
1. Create a new `.md` file in `src/content/projects/`
2. Follow the schema defined in `src/content/config.ts` for frontmatter
3. Include required fields: title, description, image, technologies, status, startDate, category
4. Set `hasWriteup: true` for projects with detailed content or `hasWriteup: false` for external links
5. For external projects, provide `externalUrl` to redirect users to GitHub repos or live applications

### Project Status Values
- `completed`: Finished projects
- `in-progress`: Currently active projects  
- `planned`: Future projects

### Project Types
- **Writeup Projects** (`hasWriteup: true`): Projects with detailed case studies and content. These display a book icon (📖) and "Read More" button
- **External Projects** (`hasWriteup: false`): Projects that redirect to external URLs. These show "View Project" and link directly to GitHub repos or live applications

## Key Files to Understand
- `src/content/config.ts`: Content collection schemas and validation
- `src/utils/projects.ts`: Project data utilities and helper functions
- `src/layouts/Layout.astro`: Base layout with global styles and metadata
- `astro.config.mjs`: Astro configuration including markdown syntax highlighting