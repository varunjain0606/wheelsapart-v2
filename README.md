# Wheels Apart — wheelsapart.com (main property)

Astro (latest stable line, ^5.13) static site, TypeScript, plain CSS custom properties.
No Tailwind, no React — one stylesheet, inline progressive-enhancement scripts only.

This build covers **Phase 0 + 1 + the City Money Index (Phase 2)** of the site
build brief (`1_4970118017284311411.md` in the owner's Downloads). The affiliate
and education subdomains are Phase 3/4: local preview apps live in
`apps/affiliate` and `apps/education`, and the main footer links to them in dev.
Neither subdomain has DNS yet, and both preview apps are `noindex` until launch.

## Run locally

```bash
cd ~/wheelsapart
npm install
npm run dev        # http://127.0.0.1:4321
npm run dev:affiliate   # http://127.0.0.1:4323 (local property preview)
npm run dev:education   # http://127.0.0.1:4324 (local property preview)
npm run build      # -> dist/
npm run build:affiliate # -> apps/affiliate/dist/
npm run build:education # -> apps/education/dist/
npm run preview    # preview the production build
```

Preview of the current build: `python3 -m http.server 4322 --bind 127.0.0.1 --directory dist`
then open http://127.0.0.1:4322/

## Cloudflare Pages settings (per property, when split)

| Setting | Value |
| --- | --- |
| Framework preset | Astro |
| Build command | `npm run build` |
| Build output directory | `dist` |
| Root directory | repo root (this app) |
| Environment variables | none required for build |

For the brief's monorepo shape (`apps/main`, `apps/affiliate`, `apps/education`,
`packages/ui|data|config`), this project becomes `apps/main`; `src/data/` becomes
`packages/data`. Nothing in the pages references absolute filesystem paths, so the
move is file relocation only.

Security headers to add at the edge (Cloudflare Pages `_headers`):

```
Referrer-Policy: strict-origin-when-cross-origin
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'
```

(CSP loosens `'unsafe-inline'` for the tiny inline enhancement scripts; tighten
with nonces when the contact worker lands.)

## Design tokens (brief §7, verbatim)

- Ink `#0C0F0D` · Paper `#F7F5F0` · Signal amber `#FFC53D` · Data teal `#0F766E` · Alert `#B42318` · Hairline `#D8D3C7`
- Type: Archivo (all UI/headlines), IBM Plex Mono (data/figures, tabular-nums),
  Mukta loaded only on pages with Hindi text (`hindi` prop in `Base.astro`).
- Fluid type via `clamp()`; body 18px desktop / 17px mobile; 1200px max width.
- One motif: the 1.5px route line (hero draw-once 1400ms ease-out-expo, dots land as the line reaches them, section divider, step connector).
- Motion system: ease-out-quart/expo tokens, 850ms soft reveals staggered 70ms per sibling group, hero entrance + amber sweep, scroll-depth on the hero route, bars grow on reveal. All gated behind `html.js-motion` (set in `Base.astro` only when IntersectionObserver exists and reduced-motion is off), so no-JS and reduced-motion readers always see full content.
- Reference builds for the motion standard: transitionventurecapital.com and limitlessfoundation.org (linked from home + `/work`).
- `prefers-reduced-motion` disables draw, reveals, ticker, ping and hover lifts.

Fonts are loaded from Google Fonts for this preview. Production step: self-host
subsets (max 2 files/page) per brief §10.

## Performance (measured on this build, 14 Dec 2026)

| Page | HTML raw | HTML gz | + CSS gz (≈5 KB) |
| --- | --- | --- | --- |
| Home | 29,648 B | 8,911 B | under 90 KB budget |
| City Money Index | 25,396 B | 6,546 B | under 90 KB budget |
| Document search | 9,888 B | 3,770 B | under 90 KB budget |

Lighthouse field/lab scores were not run in this environment — run them on the
Cloudflare preview URL before launch (brief §15.1).

## Verification performed (14 Dec 2026)

- `npm run build` — 23 pages built, no errors.
- All 26 routes return HTTP 200 from the built `dist/` (incl. RSS, sitemap, robots, llms.txt).
- Internal link check across every built HTML file: no broken internal links.
- Browser screenshot: homepage hero renders at mobile width (Menu nav) and desktop width (full nav).
- Gzip sizes above are inside the 90 KB/page budget.
- **Not run:** Lighthouse, keyboard-only walk, 200% zoom / 320px automated check,
  reduced-motion browser emulation. CSS is built for them (rem fluid layout,
  amber 2px focus, media query) but they remain pre-launch checks.

## TODO(owner) — decisions and facts only the owner can supply

1. Confirm price bands on `/pricing` (₹75k–₹2.5L / ₹1.5L–₹4L / ₹3L–₹8L are indicative placeholders).
2. Confirm contact inbox (currently `hello@wheelsapart.com` placeholder) and WhatsApp number.
3. Confirm YouTube channel handle; replace preview `src/data/videos.json` with real latest videos.
4. Attach sources behind every City Money Index row (publisher, URL, access date); figures are
   labelled preview and caveated per project.
5. Confirm invoicing entity + GST treatment (affects `/legal/*` final text).
6. Add the exact date and anonymised 10 questions to the reranking note / POC case study.
7. Add a real photograph to `/about` (page currently explains the missing photo honestly).
8. Decide: monorepo split now or single-app first; then set up three Cloudflare Pages projects
   + three Search Console properties.
9. Production contact form: replace mailto preview with the Cloudflare Worker (validate,
   rate-limit, honeypot + min fill time) per brief §10.
10. Self-host font subsets; add OG image generation (1200×630, one template per property).

## Content

See `CONTENT.md` for how to add a city, note, video or product without touching components.
