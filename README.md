# fowdar.dev

Anti's professional portfolio: projects, shipped apps, Astraedus, creatives and contact.
Built with Astro 5, hosted on Cloudflare Pages (project `fowdar-dev`) at https://fowdar.dev.

The blog is a separate site: https://antimatter543.github.io/ (this site only links to it).

## Develop

```sh
npm install
npm run dev      # http://localhost:4321
npm run build    # -> dist/
```

## Deploy

```sh
npm run deploy   # astro build && wrangler pages deploy dist --project-name fowdar-dev --branch main
```

Requires `wrangler` logged in to the Cloudflare account that owns the `fowdar.dev` zone.
`--branch main` is production; any other branch name gives a preview at `<branch>.fowdar-dev.pages.dev`.
`public/_redirects` sends `/blog*` to the blog. The custom domains need proxied CNAME records (`@` and `www` -> `fowdar-dev.pages.dev`), added in the Cloudflare dashboard.

See `CLAUDE.md` for architecture and `DESIGN.md` for the visual system.
