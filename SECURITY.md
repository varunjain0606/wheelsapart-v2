# Security policy

## Reporting a vulnerability

Please report security issues **privately** by email to **hello@wheelsapart.com**
(TODO(owner): confirm the security contact inbox). Do not open a public GitHub issue,
pull request or discussion for a suspected vulnerability.

Include what you found, the affected URL or file, steps to reproduce, and the impact you expect.
We aim to acknowledge reports within **5 working days** and will keep you updated until it is fixed.
Please give us reasonable time to fix an issue before disclosing it publicly.

## Supported versions

Only the latest `main` branch (what is deployed to wheelsapart.com and its subdomain previews) is supported.

## Scope

This repository is a static website (Astro). It stores no visitor data. Security headers are set in
`public/_headers`; dependencies are kept current with Dependabot (`.github/dependabot.yml`).
