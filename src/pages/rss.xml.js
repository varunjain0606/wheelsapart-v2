import videos from '../data/videos.json';

export async function GET() {
  const items = [
    {
      title: '10 of 10: preparation beat the search engine',
      link: 'https://wheelsapart.com/notes/reranking-lesson',
      pubDate: new Date('2026-11-01T00:00:00+05:30').toUTCString(),
      description:
        'A cited-answer test over a scanned price list: data preparation mattered more than the search engine.',
    },
    ...videos.map((v) => ({
      title: v.title,
      link: v.url,
      pubDate: new Date(v.published + 'T00:00:00+05:30').toUTCString(),
      description: 'Latest Wheels Apart video: your tax money, your city, real answers.',
    })),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Wheels Apart — notes &amp; videos</title>
    <link>https://wheelsapart.com/</link>
    <description>Technical notes with numbers, and the latest videos on Indian city budgets.</description>
    <language>en-IN</language>
    ${items
      .map(
        (i) => `    <item>
      <title>${i.title.replace(/&/g, '&amp;')}</title>
      <link>${i.link}</link>
      <pubDate>${i.pubDate}</pubDate>
      <description>${i.description}</description>
    </item>`
      )
      .join('\n')}
  </channel>
</rss>`;

  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
}
