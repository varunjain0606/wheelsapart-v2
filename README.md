# Wheels Apart — wheelsapart.com (main property)

Astro (latest stable line, ^5.13) static site, TypeScript, plain CSS custom properties.
No Tailwind, no React — one stylesheet, inline progressive-enhancement scripts only.

This build covers **Phase 0 + 1 + the City Money Index (Phase 2)** of the site
build brief (`1_4970118017284311411.md` in the owner's Downloads). The affiliate
and education subdomains are Phase 3/4: local preview apps live in
`apps/affiliate` and `apps/education`, and the main footer links to them in dev.
Neither subdomain has DNS yet (footer cards render unlinked in production until DNS lands), and both preview apps are `noindex` until launch.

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

Security headers are set in [`public/_headers`](public/_headers) (Cloudflare Pages reads it at deploy;
`apps/affiliate/public/_headers` and `apps/education/public/_headers` are identical copies). It sets a
strict CSP (self only; `'unsafe-inline'` for the small inline scripts, to be tightened with nonces when the
contact Worker lands), HSTS, `nosniff`, `Referrer-Policy`, `Permissions-Policy`, COOP and `X-Frame-Options: DENY`.

## Security & privacy

- Privacy notice: `/legal/privacy` (DPDP Act 2023 / DPDP Rules 2025 / SPDI Rules 2011 aligned). Terms: `/legal/terms`.
- Every form that sends personal data shows a "What we do with this" notice and a required consent checkbox.
- No cookies, analytics or trackers. One `sessionStorage` flag (`wa-intro-seen`) for the homepage intro.
- Fonts are self-hosted via `@fontsource` (imported at the top of `src/styles/global.css`) — no Google Fonts request.
- `SECURITY.md` (private vulnerability reports), `LICENSE` (all rights reserved), `.github/dependabot.yml`.
- `package-lock.json` resolves from the public registry (`registry.npmjs.org`). If your npm is pointed at a
  private mirror, rewrite any mirror URLs in the lockfile back to `https://registry.npmjs.org/` before committing.

## Design system ("White + cobalt", Dec 2026 makeover — replaces the brief §7 tokens)

- Colour: white `#FFFFFF` · panel `#EEF2F7` · navy ink `#0E1A2B` · muted `#49586B` · cobalt accent `#145DA0`
  (site-craft palette "Harborlight Navy"). Every other value is a `color-mix()` of these.
  `#B42318` is used only for form errors and overrun bars. All text pairs measured ≥ 5.9:1.
- Type: Sora (headings) + Inter (everything else). Mukta loads only on pages with Hindi (`hindi` prop).
- Shape: 10px buttons/inputs, 16px cards, 24px panels; soft layered shadows; dot-grid texture behind visuals.
- Rhythm: sections alternate white → `.surface` → navy (`.ink`) panels.
- Visuals: home hero shows a scanned price-list page with the cited row lit and the answer that cites it
  (from `src/data/demo-corpus.json`); `src/components/ServiceArt.astro` draws one illustration per service,
  used on the home bento and each service page hero; live sites render in browser frames.
- Motion budget, all behind `html.js-motion` and off under `prefers-reduced-motion`:
  hero entrance once (page lands → row lights → answer → citation), hover/press on everything interactive,
  and two home scroll moments: the `10/10` count-up (`data-count`) and the step line (`data-trace`).
  Inner pages use one soft reveal (`data-reveal`).
- Home is kept to: hero · proof stats · services · recent websites · how it starts · call to action ·
  a one-line channel strip. The readiness quiz lives at `/check`. Nav: Services, Work, Pricing, About.

Fonts are self-hosted with `@fontsource` (see Security & privacy above).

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
2. Confirm contact inbox (`hello@wheelsapart.com`, alias of the info@ mailbox) and WhatsApp number.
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
10. Add OG image generation (1200×630, one template per property). (Fonts are now self-hosted.)
11. Privacy & terms (`/legal/privacy`, `/legal/terms`): legal entity name and address, the named grievance
    contact and inbox, email provider, hosting provider, retention periods (12 months proposed), the 30-day
    reply target, payment period / GST treatment, and the courts' city. Have a lawyer review before launch.
12. Security contact inbox in `SECURITY.md`.

## Content

See `CONTENT.md` for how to add a city, note, video or product without touching components.
