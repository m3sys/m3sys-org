import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';

export async function GET(context) {
  const posts = (await getCollection('blog', ({ data }) => !data.draft))
    .sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
  return rss({
    title: 'm3sys — From the Workbench',
    description: "Writing from m3sys on data pipelines, software, and AI — what works, what doesn't, and what it costs.",
    site: context.site,
    items: posts.map((post) => ({
      title: post.data.title,
      description: post.data.description,
      pubDate: post.data.date,
      link: `${import.meta.env.BASE_URL.replace(/\/?$/, '/')}${post.id}/`,
      categories: post.data.tags,
    })),
  });
}
