# Decision: no wildcard DNS for the storefront demo (2026-12-28)

Supersedes the wildcard plan drafted earlier the same day. Owner decision:
the storefront is not part of the wheelsapart product.

- The storefront demo is marketing proof for the S/04 service, shown on
  `wheelsapart.com` itself (recording on `/services/webstore`). It needs no
  wildcard record, no wildcard certificate, and no tenant subdomains.
- If a live demo is ever needed, it is one explicit record (e.g. a single
  `demo` A record to the VPS) or a path under the existing site — not `*`.
- If a multi-tenant storefront product is ever built, it gets its own
  domain and stack (its own DNS, TLS, and app), separate from wheelsapart.
  Wildcard DNS + DNS-01 cert would be revisited only for that product,
  on that domain.
- Current DNS (verified via DoH, 2026-12-28): apex, `www`, and `education`
  are explicit records → VPS `72.60.236.32` (GoDaddy DNS). Nothing to add.
