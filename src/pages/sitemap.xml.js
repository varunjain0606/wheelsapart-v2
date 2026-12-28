const paths = [
  '/',
  '/services',
  '/services/websites',
  '/services/ai-workflows',
  '/services/rag',
  '/services/webstore',
  '/work',
  '/work/rag-poc',
  '/work/rag-demo',
  '/work/youtube-automation',
  '/work/this-website',
  '/pricing',
  '/about',
  '/channel',
  '/contact',
  '/check',
  '/notes',
  '/notes/reranking-lesson',
  '/legal/privacy',
  '/legal/terms',
  '/legal/affiliate-disclosure',
];

export async function GET() {
  const today = new Date().toISOString().slice(0, 10);
  const urls = paths
    .map(
      (p) => `  <url>
    <loc>https://wheelsapart.com${p === '/' ? '' : p}</loc>
    <lastmod>${today}</lastmod>
  </url>`
    )
    .join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls}
</urlset>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
