# CONTENT.md — editing without touching components

All owner-editable content lives in `src/data/` (JSON) or as `.astro` pages for
long-form writing. Components in `src/layouts/` and `src/components/` should not
need edits for content changes.

## YouTube channel promotion (where the links live)

The channel is promoted from fixed places, all hand-written (no data file):

- Home, section 4 (`src/pages/index.astro`) — promo block with subscribe CTA to
  `https://www.youtube.com/@WheelsApart`.
- `/channel` (`src/pages/channel.astro`) — hero subscribe CTA; latest videos read
  `src/data/videos.json`.
- Footer on every page (`src/layouts/Base.astro`) — "YouTube channel" link with
  `rel="me noopener"`.
- Home JSON-LD — `Organization.sameAs` lists the channel URL so search engines
  link the site entity to the channel.

If the channel handle ever changes, update all four places.

## Add / replace a live-site example

Edit `src/data/live-sites.json`: `name`, `url`, `domain`, `year`, `tag`, `note`. Home (Recently built websites), `/work` and the Websites service proof link off this one file — the service page proof list is hand-written in `src/pages/services/websites.astro`, update it to match.

## Add / replace videos

Edit `src/data/videos.json`: `title`, optional `titleHi` (Hindi, renders in Mukta
with `lang="hi"`), `url`, `published` (ISO), `duration`. The homepage cards,
ticker, channel page and RSS all read this one file.

## Add a note (technical writing)

1. Create `src/pages/notes/<slug>.astro` copying `reranking-lesson.astro` structure.
2. Keep one real number in the title. Add the `Article` JSON-LD block.
3. Add a row to `src/pages/notes/index.astro` (slug, title, one-sentence summary, date).
4. Add the item to `src/pages/rss.xml.js` items list.
5. Cross-post to Medium with canonical pointing back to wheelsapart.com.

## Add a service page

Copy a page in `src/pages/services/`, fill the `ServiceDetail` props (problem in
the client's words, build list, price, timeline, needs, “will not do”, two proof
links). Add a row on `src/pages/services/index.astro` and home if it is core.

## Add a case study

Copy a page in `src/pages/work/`, fill `CaseStudy` props (problem, constraint,
built, result with number + date). Add a row in `src/pages/work/index.astro`.
Rule: only projects that exist, only numbers that were measured.

## Add an affiliate product (Phase 4 — not built yet)

Planned home: `apps/affiliate` with `src/data/products.json` rendered as the dated
radar table + `/picks/<slug>` pages. Every link gets
`rel="sponsored nofollow noopener"` and an inline disclosure marker before the
first affiliate link on the page. See `src/pages/legal/affiliate-disclosure.astro`.

## Formatting rules (already applied in templates)

- Rupees: Indian grouping (`₹2,50,000`, `₹242 cr`) via `en-IN` formatting.
- Dates in UI: `12 Dec 2026`. ISO only inside data files. Times in IST.
- Banned words: cutting-edge, seamless, robust, leverage, empower, unlock,
  revolutionise, game-changing, next-generation, holistic, bespoke.
- Every number carries a source and a date, or explicitly says none was found.
