import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// One post = one markdown file in src/content/blog/, named by its slug:
//   src/content/blog/tech-debt-at-machine-speed.md -> /tech-debt-at-machine-speed/
const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    subtitle: z.string().optional(),
    description: z.string(),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    tags: z.array(z.string()).default([]),
    thumbnail: z.string().optional(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
