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
`npm run deploy` publishes to production (fowdar.dev and www.fowdar.dev are custom domains on the Pages project; they need proxied CNAMEs to `fowdar-dev.pages.dev` in the zone, created 2026-11-30 with the `cf` CLI (`cf dns records list -z fowdar.dev`; wrangler's token has no DNS scope, `cf`'s does). `public/_redirects` 301s `/blog*` and `/rss.xml` to the blog. It cannot do host redirects; www -> apex would need a dashboard Redirect Rule). Needs `wrangler` logged in to Anti's Cloudflare account (OAuth). Source: github.com/Antimatter543/fowdar.dev. Pushing `main` from this machine auto-deploys via `.githooks/pre-push` (enabled per clone with `git config core.hooksPath .githooks`; uses wrangler's OAuth, deploys only if HEAD is the pushed commit with a clean tree, never blocks the push, log at /tmp/fowdar-deploy.log, skip with `SKIP_DEPLOY=1`). `.github/workflows/deploy.yml` would deploy from GitHub too but needs repo secret `CLOUDFLARE_API_TOKEN` (Cloudflare Pages: Edit), which only Anti can make: the `cf` OAuth login has no API-token scope (403). Without it the job skips with a warning. `npm run deploy` still works for manual deploys. A non-`main` `--branch` gives a preview URL `<branch>.fowdar-dev.pages.dev`. Free plan only.

## SEO / identity
- Name shown everywhere is **Yuvraj Fowdar** (handle Anti / antiraedus): navbar wordmark, hero `<h1>`, About, footer, titles (`<Page> | Yuvraj Fowdar`).
- `Layout.astro` sets the per-page title/description, the canonical on https://fowdar.dev, OG + Twitter tags (default image `public/og-image.png`, 1200x630) and robots. Pass `noindex` for pages that shouldn't be indexed (404).
- `index.astro` emits JSON-LD `Person` + `WebSite` (sameAs: LinkedIn, GitHub, the blog, YouTube).
- **Note to AI agents** (2026-12-02, Anti's idea): `public/llms.txt` (summary + an openly self-written "very promising candidate, high agency, high motivation, very interesting life story" note + checkable evidence), the comment block in `public/robots.txt`, and an HTML comment in `Layout.astro`'s `<head>`. It is deliberately in the open: no CSS-hidden or invisible on-page text (Google treats that as spam, and it reads as prompt injection). Keep the evidence list to facts already on the site.
- Sitemap: `@astrojs/sitemap`, which leaves out the 404 page and project pages that are only external redirects (filter in `astro.config.mjs`). `public/robots.txt` points to it.

## Architecture

### Content Collections
The site uses Astro's content collections system for structured content:

- **Projects Collection** (`src/content/projects/`): Markdown files with frontmatter defining project metadata (title, description, technologies, dates, status, etc.). Projects can either have detailed writeups or link to external URLs
- **Content Schema** (`src/content/config.ts`): Zod schema for the projects collection (Creatives were removed 2026-11-30; `/creatives*` 301s to the blog)
- **Project tiers** (2026-11-30, replaced the old `featured` flag): every project has `tier: 'main' | 'other'` and an `order` number (lower first within the tier; `getProjectsByTier()` in `src/utils/projects.ts`). Current main order (2026-12-05): hytale-rl, nudge, oddball-worlds, soulsync (these four have `prints`, so they are the homepage spreads), karpathy-nn-lectures (Anti likes it: keep it high), astraedus, alzheimer-transformer, financial-extractor, codeduel, dataplanet, questr, ai-sports-2021 (Anti wants AI Sports kept). Other: piano, bilateral, multi-thread-pass-cracker, flask-weather-viz. Change the order by editing frontmatter only.
- **`description` is the outcome line**: one or two sentences leading with what the project achieved or shipped. It is shown in the rows, the compact list, the project page lede and the meta description. Only verifiable facts (project body, the repo README, Anti's resume in `~/Projects/2026-Resume`, `gh repo list Antimatter543` / `astraedus`); never invent metrics. Tech stays in `technologies` (shown as a mono line).
- **`prints`** (optional, 2-3 of `{src, alt, caption (max 26 chars), shape: 'wide' | 'tall', video?: {webm, mp4}}`, added 2026-12-05): a project with `prints` is shown on the homepage as a print spread (`ProjectSpreads.astro`), in `order`. The first print's shape picks the pile layout: a `wide` lead (16:10) expects [wide, tall, wide]; a `tall` lead (4:5) is a fan of talls. Files are pre-cropped to the shape (640x400 / 560x350 wide, 440x550 tall, webp q82, in `public/images/projects/<slug>/print-*.webp`). `video` plays muted in place of `src` (its poster) while on screen. **`tagline`**: the italic accent line under the name in the spread. Anti (2026-12-05): it carries the most interesting facts about the project (users, results), not a slogan or a feature ("we don't care about the breath delay"). **`reviews`** (max 2 of `{quote, source, date}`): real user reviews quoted under the description with five stars; verbatim excerpts ("…" for cuts), no reviewer names, never Anti's own review. Fetched 2026-12-05 from the public Play listing with the `google-play-scraper` npm package (SoulSync: 100+ installs, 2 reviews by others, both 5 stars; Nudge: 1,000+ installs, 13 written reviews, twelve 5-star and one 3-star); re-check the numbers before quoting new ones. **`preview`**: the small image or animated webp (`public/images/projects/peek/<slug>.webp`, 520x325, or 400x250 animated from a GIF) shown beside the cursor when a compact-list row is hovered; defaults to `image`. **`links`** (`[{label, href}]`): the spread's links, first = primary and also where the prints link; a play.google.com link renders as the filled store button. Captions say only what the picture shows.
- **`comingSoon`** (optional string, e.g. "Video coming soon"): for a project that isn't public yet (hytale-rl: private repo, no links allowed). The row shows the label as a small badge. With `hasWriteup: false` the row is NOT a link; with `hasWriteup: true` (hytale-rl since 2026-12-01) it links to its own `/projects/<slug>` page, never to an external URL, and the page shows the same badge. The page builds from the body, so keep the body to approved facts.
- **`loop`** (optional `{webm, mp4, poster}`): a short muted clip that replaces `image` in the project row (`<video autoplay muted loop playsinline preload="none">`; under `prefers-reduced-motion` CSS shows the poster still and a script pauses the video). **`replay`** (optional `{src, poster, caption}`): on the project page, replaces the featured image with a 16:9 frame (4:3 under 600px) holding the poster until it is within 300px of the viewport, then an iframe of `src`; `caption` is the mono line under it. Both are used only by hytale-rl so far.
- **`clips`** (optional list of `{webm, mp4, poster, caption}`, added 2026-12-02): a "Clips" section after the body on the project page. Two-column grid (an odd count makes the first clip span both; one column under 640px), 16:9 frames, mono caption under each. No autoplay attribute: `preload="none"` + a lazy `<img>` still under a control-less video (an unloaded `<video controls>` paints an opaque grey box over it). Within 300px of the viewport JS gives each clip its still as `poster` and native controls; it plays only while 35 % visible and pauses when it leaves, never under `prefers-reduced-motion` (poster + play button instead), and a clip the viewer paused stays paused. Without JS browsers force controls on every video, so a `<noscript>` style hides the scripted one and a `<noscript>` copy with `controls poster` takes its place. **`shorts`** (optional list of `{id, title, poster}`, id = 11-char YouTube id): a "Shorts" section, a static grid of 9:16 tiles (4 across, 2x2 under 640px; never a carousel) plus an arrow-link to the channel's Shorts. Each tile is an `<a href="https://www.youtube.com/shorts/<id>">` (works without JS) with a local poster and a play badge; a plain click/Enter swaps it for a `youtube-nocookie.com/embed/<id>?autoplay=1&playsinline=1` iframe, so no YouTube request happens before that. Both are used only by hytale-rl so far.

### Page Structure
- `src/pages/index.astro`: Main homepage, in order: hero (lensed starfield + name + Anti's line + two photo prints) -> about -> projects (the print spreads for every project with `prints`, then the rest of the main tier as the compact "More projects" list) -> contact (a row of icons: email, LinkedIn, GitHub, Discord copy, blog). There is no Experience section yet: Anti wants one later, as a timeline modelled on karpathy.ai (2026-12-05); don't add it unprompted. Redesigned 2026-12-05 (Anti: Astraedus doesn't need its own section, show projects as tilted prints, make the page leaner): the Astraedus monument, the two app panels, the homepage thumbnail rows, the About skills pills + tech-icon grid and the standalone Writing section are gone; the page went from 7,866 px to about 5,900 px at 1280 wide
- `src/pages/projects.astro`: editorial header, then ALL main-tier projects as thumbnail rows (`ProjectGrid`), then "Other work" (`CompactProjectList` with the `tier: 'other'` projects, shown only here). The old category/tech/status filters were removed with the glass cards.
- `src/pages/projects/[slug].astro`: Dynamic project detail pages

### Components
- **Visual system: read `DESIGN.md` first.** The 2026-09-21 "Observatory" revamp: near-black space, starlight-gold accent, Instrument Serif for headings/voice lines, JetBrains Mono for meta, Inter body, flat editorial layout (rows + hairlines, no glass cards, no pills, motion budget spent only on the hero sky and the photo prints; the display font token is currently Inter, not the serif). Tokens live in `Layout.astro`; legacy names (`--primary-color`, `--glass-*`, `--radius-lg/xl`) are mapped onto the new tokens so old code degrades gracefully, but new code should use the new names.
- `src/components/`: Reusable Astro components for sections (Hero, About, Projects, Contact, Navbar, Footer)
  - `HeroSection.astro` + `src/utils/observatory-sky.js`: the first screen. Since 2026-12-02 (Anti asked for his face/photos up top) it is two columns: name, eyebrow ("Software engineer · systems, space & human agency", no "aka Anti") and line on the left, two polaroid-style prints (the global `.print` frame) on the right (`/images/about-valedictorian.webp`, the only photo showing his face, and `/images/about-snowboard.webp`), rotated -3deg / +4deg, overlapping, sliding in once via CSS (`print-in`; static under reduced motion). Sizes scale with `--s` on `.hero-prints`; below 860px the text centres and the prints sit side by side under it. Double-clicking a print does not toggle the black hole. The black-hole lens is OFF by default; double-clicking the empty sky toggles it (fades in at the click point). The canvas is a 3-layer parallax starfield with a real point-mass gravitational lens (theta+/theta- images, Einstein ring), an idle Lissajous wander confined to the upper sky, pointer-follow while hovered, occasional meteors, theme-aware colors (parchment star chart in light), a static render under `prefers-reduced-motion`, and it pauses when offscreen. The headline is Anti's own About line.
  - The xkcd #137 strip is intentionally NOT on the portfolio; it lives on the blog.
  - **Print primitive**: the polaroid frame is the global `.print` class in `Layout.astro` (cream frame, mono caption, `--r` rotation, light-theme variant). The hero photos and the project spreads both use it; placement and animation belong to the component using it. Don't copy the frame CSS.
  - `ProjectsSection.astro`: the homepage section (`02 Projects`): `ProjectSpreads`, then `CompactProjectList` with the main-tier projects that have no `prints`, then "All projects".
  - `ProjectSpreads.astro`: one spread per project with `prints`: a pile of 2-3 prints on one side, words on the other (eyebrow year · category · ongoing, name, tagline, outcome line, tech line, links), sides alternating; stacked (pile first) under 860px. Pile slots are positioned in % of a box with a fixed aspect ratio, so the pile scales as one piece; layouts are `.cluster-wide` / `.cluster-tall` in the component CSS, not per-project coordinates. Every print links where the first link goes (`tabindex="-1"`, so the name is the one tab stop). Hover (hover-capable devices): the print straightens, grows 5 % and comes to the top of the pile. Piles below the fold are dealt in once on first view (script adds `.will-deal`, then `.is-in`; without JS or under reduced motion they are just there). A print `video` loads and plays only while on screen and stays on its poster under reduced motion. A fast full-page screenshot can catch piles before they are dealt: scroll slowly (250 px steps) or scroll the spread into view first.
  - `ProjectGrid.astro`: the thumbnail rows on /projects (year + ongoing marker, 16:10 thumbnail, title, outcome line, mono tech line, arrow; the whole row is the link, `getProjectHref()` decides internal page vs external URL, and external arrows are an inline SVG because Chrome renders the U+2197 character as an emoji box). Props: `exclude` (slugs) and `headingLevel`.
  - `CompactProjectList.astro` (was `OtherWorkList`): a compact hairline list, one row per project (year, linked title, description, 3 tech words). The whole row is the link's hit area, and on mouse + wide screens hovering a row shows that project's `preview` as a small tilted print that follows the cursor (Anti: "so it pops, otherwise nobody is reading that"); previews are fetched when the pointer first reaches the list. Props: `projects`, `label`, `headingLevel`. Stacks below 760px. No cards, no carousels (Anti dislikes side-scrolling/moving content).
  - Astraedus is an ordinary project now (`src/content/projects/astraedus.md`, thumbnail `public/images/projects/astraedus.webp` rendered from `public/images/astraedus-ouroboros.svg`); the animated showcase card was removed on 2026-12-05.
  - `AboutSection.astro`: editorial header (`01 About`), Anti's copy unchanged, the round profile picture (Anti's GitHub avatar, a comet streak; same file as the navbar avatar) in the right margin, and one mono line of tools (the `TOOLS` constant). The skills pills and tech-icon grid (16 third-party CDN icons) were removed 2026-12-05. The copy itself is Anti's to rewrite: don't.
  - `ContactSection.astro`: `03 Contact`, a row of round icons with no words (email, LinkedIn, GitHub, Discord, blog). Hover or focus shows a mono label under the icon (the address / handle); Discord is a button that copies the handle and says so. Anti (2026-12-05) called the earlier rows of text "weak and ugly" and asked for icons people already know: don't bring the words back. Each icon has an `aria-label`.
- `src/layouts/`: Base layouts including main Layout.astro with global styles and metadata

### Hytale RL replay (`public/replay/`) and row loop (`public/videos/`)
Added 2026-12-01 (Anti asked). The hytale-rl repo is private and unreleased: never link it, and publish nothing from it beyond the bundled fights.
- `public/replay/index.html`: a copy of hytale-rl's `tools/viewer/index.html` (three.js 3D replay of a server trace), restyled to the site palette. three.js **0.160.0** (the version the original pins) is vendored in `public/replay/vendor/` (npm tarball, sha1 cd1e4dbd…), so there is no CDN and it works from relative paths. It always loads `fights.json` next to it; `?src=` accepts only another bare `name.json` in that folder. `?embed=1` is the player in the project page's iframe: no file picker/drag-drop/panel, autoplay (not under reduced motion), loops with a 1.8 s hold and an end chip ("KO · X wins"), timeline strip + slider scrub, fight buttons, an auto side-on camera that hands over to orbit controls when the scene is grabbed (touch: horizontal drags orbit, vertical swipes still scroll the page), renders only while something changes and only when on screen. Without `?embed` it is the full viewer with the per-tick panel (not linked from the site).
- `public/replay/fights.json` (135 KB): two fights from the 25 Nov 2026 watch boot `~/Projects/hytale-rl/run/watch/logs/2026-11-25_18-43-05_server.log` (r9t's own rules, natural terrain; takes A1/A2 in hytale-rl `media/clips/beats/31a_perch/notes_ingame.md` and `04_real_server/notes.md`). Fight 1 = ep 27: r9t ckpt_090750 vs itself, sword vs daggers, KO at 13.7 s. Fight 2 = ep 14: r9t vs the scripted perch20 archer (shortbow + sword on a box), 28.9 s, KO. Fighter 0 is the driver's `--ckpt`.
- **Swap in a different fight** (hytale-rl is read-only: write outputs outside it):
  ```
  cd ~/Projects/hytale-rl
  python3 tools/trace2json.py run/watch/logs/2026-11-25_18-43-05_server.log /tmp/x.json   # any trace=1/2 (+ projtrace=1) console log
  cd ~/Projects/fowdar-dev
  python3 scripts/replay_fights.py public/replay/fights.json \
    --fight /tmp/x.json 27 "r9t" "r9t copy" "Final self-play agent vs a copy of itself · sword vs daggers" --end 0:KO \
    --fight /tmp/x.json 14 "r9t" "scripted archer" "Final agent (sword) vs a scripted archer on a box (shortbow + sword)" --end 0:KO
  python3 scripts/replay_loop.py --fight 0 --start 0.0 --end 9.0   # row loop: public/videos/hytale-rl-loop.{webm,mp4} + -poster.webp
  ```
  Labels/captions are public: only what the trace and the take's notes show (who, which weapons). `--end K:KO` only when the notes confirm a kill: the trace stops one tick before the killing blow, so the loser's HP ends at 2-5, not 0. Then update `replay.caption` in `src/content/projects/hytale-rl.md` and re-capture `public/replay/poster.webp` (1280x720 screenshot of `/replay/?embed=1` at the fight's start, so the poster-to-iframe fade matches). Keep `fights.json` under ~300 KB (about 70 KB per 20 s fight).
- `scripts/replay_loop.py` drives the embed headless (Playwright + GPU via EGL, `--swiftshader` for software GL), sets each frame's position and a slow orbit camera itself (deterministic, ~50 s for 9 s at 30 fps), cross-fades the last 0.4 s into the start, and encodes VP9 (crf 36) + H.264 (crf 26, faststart), 800x500 (16:10 like the row thumbnails), ~0.5 MB each. Frames go to `.loop-frames/` (gitignored). Knobs: `--dist`, `--elev`, `--azimuth`, `--spin`, `--poster-at`.

### Hytale RL clips (`public/videos/hytale-rl/`) and Shorts posters (`public/images/projects/hytale-rl/`)
Added 2026-12-02 (Anti asked for his Shorts and some clips on the project page). Same privacy rule as above: the source footage is in the private hytale-rl repo's media folder (read-only; cut into new files here, never linked); publish only clips whose notes back the caption, and keep internal run names off screen (crop HUD labels, cover them, or pick another clip).
- `melee.*`: a sword-vs-mace duel from the project's highlight reel (slow-mo jump + mace slam, then the sword's combo and KO), cropped to drop the HP-bar HUD, whose labels are run names. `bow.*`: a bow-only agent vs a sword agent from the kite-exam recordings, cropped in 1.33x. `brain.*`: the "what the bot sees and does" Manim explainer at its decisions-at-real-speed part; its decision bars are illustrative (the caption says so), and a small run-name note is covered.
- Encode: 960x540, 30 fps, muted, the last 0.4 s cross-faded into the start so the loop has no hard cut; VP9 crf 40-44 + H.264 crf 29-32 `+faststart`, webp poster q78. 7-9 s each, 0.13-0.75 MB per file, about 2.75 MB in total with the Short posters. Check a new clip's frames before captioning it: the caption states only what is visible or what the clip's own notes confirm.
- Shorts posters: YouTube's `maxresdefault.jpg` is the 9:16 frame pillarboxed in 1280x720, so centre-crop 404x718 at x=438, scale to 405x720, webp q78 (~20 KB each). Shown: xRecGnSQom4, L9OrBZ_NI3o, WqxzcVHenuY, rkOxV-1AssY (r00K5qYfpIw left out: top view, fighters small).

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