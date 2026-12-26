// 1. Import utilities from `astro:content`
import { z, defineCollection } from 'astro:content';

// 2. Define a schema for projects
const projectsCollection = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    description: z.string(),
    image: z.string(),
    imageAlt: z.string(),
    // Optional social-preview image for the project page when `image` is an SVG
    // (link previews on LinkedIn/X/Discord don't render SVG).
    ogImage: z.string().optional(),
    technologies: z.array(z.string()),
    hasWriteup: z.boolean().default(false),
    externalUrl: z.string().url().optional(),
    liveUrl: z.string().url().optional(),
    githubUrl: z.string().url().optional(),
    blogUrl: z.string().optional(),
    // 'main' = full project rows (homepage + top of /projects); 'other' = the
    // compact "Other work" list; 'wip' = translucent side rail beside main projects.
    // Lower `order` sorts first within a tier.
    tier: z.enum(['main', 'other', 'wip']).default('other'),
    order: z.number().int().default(99),
    wipPoints: z.array(z.string().trim().min(1)).min(1).optional(),
    // Set while a project isn't public yet: the row shows this label (e.g.
    // "Video coming soon") and is not a link. No URLs needed.
    comingSoon: z.string().optional(),
    // Optional looping, muted clip shown in place of `image` on the project row
    // (poster = still for prefers-reduced-motion and before it loads).
    loop: z.object({ webm: z.string(), mp4: z.string(), poster: z.string() }).optional(),
    // Optional embedded 3D replay on the project page (/replay/?embed=1): a
    // 16:9 iframe that loads only when scrolled near, poster image first.
    replay: z.object({ src: z.string(), poster: z.string(), caption: z.string() }).optional(),
    // Optional muted loop at the top of the project page (real footage). When set, the replay above moves
    // down into its own "3D replay" section. Plays like a clip: only while on screen, not under reduced motion.
    hero: z.object({ webm: z.string(), mp4: z.string(), poster: z.string(), caption: z.string() }).optional(),
    // Optional short muted loops on the project page ("Clips"): each plays only while on screen (not under
    // prefers-reduced-motion); poster = the still shown until then. Caption = what is visible, nothing more.
    clips: z.array(z.object({
      webm: z.string(),
      mp4: z.string(),
      poster: z.string(),
      caption: z.string(),
    })).optional(),
    // Optional YouTube Shorts on the project page ("Shorts"): a static grid of 9:16 posters (stored locally) that
    // swap to a youtube-nocookie iframe on click; without JS each is a plain link to youtube.com/shorts/<id>.
    shorts: z.array(z.object({
      id: z.string().regex(/^[A-Za-z0-9_-]{11}$/, 'a YouTube video id'),
      title: z.string(),
      poster: z.string(),
    })).optional(),
    // Homepage "print spread": 2-3 polaroid-style prints shown beside the text. A project with `prints` is
    // featured on the homepage (in `order`). The first print's shape picks the cluster layout: a 'wide' lead
    // (16:10) gets [wide, tall, wide], a 'tall' lead (4:5) gets a fan of talls. Files are pre-cropped to shape.
    // `video` (muted loop) plays in place of `src` while the print is on screen; `src` is its poster.
    prints: z.array(z.object({
      src: z.string(),
      alt: z.string(),
      caption: z.string().max(26),
      shape: z.enum(['wide', 'tall']).default('tall'),
      video: z.object({ webm: z.string(), mp4: z.string() }).optional(),
    })).min(2).max(3).optional(),
    // 'big' (wide lead only): the lead print takes ~90 % of the pile width and the other two sit under it, for a
    // lead whose detail needs the room (hytale-rl's fight + both networks render).
    pile: z.enum(['big']).optional(),
    // The headline line under the name in the spread: the most interesting facts about the project
    // (falls back to the part of `title` after the dash).
    tagline: z.string().optional(),
    // Real user reviews quoted in the spread. `quote` is verbatim (an excerpt may use "…"); no reviewer names.
    reviews: z.array(z.object({
      quote: z.string(),
      source: z.string().default('Google Play review'),
      date: z.string(),
    })).max(2).optional(),
    // Small image (or animated webp) shown beside the cursor when a compact-list row is hovered. Defaults to `image`.
    preview: z.string().optional(),
    // Links shown in the spread, first = primary. Without it the spread links where the row would.
    links: z.array(z.object({ label: z.string(), href: z.string() })).optional(),
    status: z.enum(['completed', 'in-progress', 'planned']),
    startDate: z.string().transform((str) => new Date(str)),
    endDate: z.string().transform((str) => new Date(str)).optional(),
    category: z.string(),
  })
});

// 3. Export collections
export const collections = {
  'projects': projectsCollection,
};
