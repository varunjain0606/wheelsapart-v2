# Deploy checklist: `*.wheelsapart.com` tenant storefronts

Status: not started. Verified 2026-12-28: apex, `www`, `education` resolve to the
VPS (`72.60.236.32`); no wildcard record exists, so `anything.wheelsapart.com`
currently returns nothing. DNS is at GoDaddy (`ns71/ns72.domaincontrol.com`).
Site + mailer run on the one VPS behind nginx (`/api/contact` → `:8801`).

Goal: any tenant slug (`<slug>.wheelsapart.com`) resolves and serves with zero
per-tenant DNS edits. Explicit records (apex, www, education) always win over
the wildcard.

## 1. GoDaddy DNS (manual, ~2 min)

- [ ] Add record: type `A`, name `*`, value `72.60.236.32`, TTL `3600`.
  Use TTL `300` for the first week (fast rollback), raise later.
- [ ] Confirm no other `*` or CNAME clashes (GoDaddy allows one wildcard A).
- [ ] Wait for propagation, then verify from a clean resolver:

      dig +short A testslug.wheelsapart.com        # expect 72.60.236.32
      dig +short A education.wheelsapart.com       # still 72.60.236.32 (explicit)

- Rollback: delete the `*` record. Explicit subdomains keep working.

## 2. Wildcard TLS certificate (Let's Encrypt, DNS-01)

Wildcard certs cannot use HTTP-01; DNS-01 needs a GoDaddy API key.

- [ ] In GoDaddy: create a scoped API key (Domain Control DNS read/write only,
      never the production key). Store it on the VPS only:
      `/root/.secrets/godaddy.ini` (`chmod 600`), never in git or chat.
- [ ] `pip install certbot certbot-dns-godaddy` (venv on VPS)
- [ ] Issue (apex included: a `*.` cert does not cover the bare domain):

      certbot certonly --dns-godaddy \
        --dns-godaddy-credentials /root/.secrets/godaddy.ini \
        -d wheelsapart.com -d '*.wheelsapart.com'

- [ ] Test renewal once before trusting it: `certbot renew --dry-run`
      (systemd timer handles the rest; add expiry alert at 15 days left).
- Note: one wildcard cert covers all tenants — simpler ops, but every tenant
  shares it. Fine for one VPS we operate end to end.

## 3. nginx on the VPS

- [ ] Add a wildcard server block (explicit `education` block stays separate —
      exact names beat wildcards, and education is deployed by its own repo):

      server {
          listen 443 ssl;
          server_name *.wheelsapart.com;
          ssl_certificate     /etc/letsencrypt/live/wheelsapart.com/fullchain.pem;
          ssl_certificate_key /etc/letsencrypt/live/wheelsapart.com/privkey.pem;
          location / { proxy_pass http://127.0.0.1:<storefront-port>; ... }
      }

- [ ] Make a catch-all `default_server` on 443 that returns `404` (or `444`)
      for unknown Hosts — otherwise junk subdomains serve the apex site.
- [ ] Reuse the existing security headers / rate limits from the apex block.
      Do not enable HSTS `includeSubDomains` until every tenant is HTTPS-clean.
- [ ] `nginx -t && systemctl reload nginx`. Rollback: remove block, reload.

## 4. Storefront app (tenant resolution)

- [ ] App resolves tenant from the `Host` header (`<slug>.wheelsapart.com` →
      tenant row). Unknown slug → 404 page, never another tenant's catalogue.
- [ ] Health endpoint excludes tenant resolution (RLB/liveness friendly).
- [ ] Onboarding (future admin) creates the tenant row only — wildcard DNS
      makes the slug live immediately; no per-tenant DNS or cert step.

## 5. Side effects to accept consciously

- [ ] `affiliate.wheelsapart.com` has no record today; after step 1 it will
      resolve and hit the catch-all 404 until its app block is added.
- [ ] Any invented subdomain becomes resolvable — the catch-all (step 3) is
      what keeps that harmless.

## 6. Verify end to end

- [ ] `dig +short A <random-slug>.wheelsapart.com` → VPS IP
- [ ] `curl -I https://<random-slug>.wheelsapart.com` → app 404, valid cert
- [ ] `openssl s_client -connect VPS:443 -servername test.wheelsapart.com`
      shows the wildcard cert, expiry ≥ 60 days
- [ ] Apex, www, education unchanged (`curl -I` 200s)

## Open questions (owner decisions)

- GoDaddy API key: create scoped key, or do DNS-01 manually each renewal?
  (Scoped key + dry-run is the only sane option; confirm who owns the account.)
- Tenant app port/socket and admin auth model belong to the onboarding step.
