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
    technologies: z.array(z.string()),
    hasWriteup: z.boolean().default(false),
    externalUrl: z.string().url().optional(),
    liveUrl: z.string().url().optional(),
    githubUrl: z.string().url().optional(),
    blogUrl: z.string().optional(),
    // 'main' = full project rows (homepage + top of /projects); 'other' = the
    // compact "Other work" list. Lower `order` sorts first within a tier.
    tier: z.enum(['main', 'other']).default('other'),
    order: z.number().int().default(99),
    // Set while a project isn't public yet: the row shows this label (e.g.
    // "Video coming soon") and is not a link. No URLs needed.
    comingSoon: z.string().optional(),
    // Optional looping, muted clip shown in place of `image` on the project row
    // (poster = still for prefers-reduced-motion and before it loads).
    loop: z.object({ webm: z.string(), mp4: z.string(), poster: z.string() }).optional(),
    // Optional embedded 3D replay on the project page (/replay/?embed=1): a
    // 16:9 iframe that loads only when scrolled near, poster image first.
    replay: z.object({ src: z.string(), poster: z.string(), caption: z.string() }).optional(),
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
