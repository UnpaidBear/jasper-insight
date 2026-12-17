# Website structure

The site is a small, multi-page static website. Each public page is a standalone HTML document with shared navigation, footer and metadata patterns; there is no framework, build step, content service or third-party runtime.

## Pages

| File | Purpose |
| --- | --- |
| `index.html` | Positioning, experience, selected capabilities and a route to the showcase |
| `expertise.html` | Business outcomes for the eight architecture and engineering capabilities |
| `showcase.html` | Four published architecture showcases, the private ISO 20022 explorer and two in-development initiatives |
| `insights.html` | Future article themes; no articles are represented as published |
| `about.html` | Founder profile, experience and industry background |
| `contact.html` | Contact invitation with the confirmed business email and location |

## Shared resources

- `assets/site.css` contains design tokens, shared components and responsive page styles.
- `assets/site.js` provides the small-screen navigation toggle and current-year footer label.
- `assets/favicon.svg` is the custom site icon and wordmark mark.
- `assets/architecture-map.svg` is a decorative, locally hosted hero illustration.
- `assets/portal-home-preview.png` is an authentic screenshot of the live portal, captured for the homepage showcase frame.
- `.github/copilot-instructions.md` records content accuracy and maintenance constraints.
- `scripts/validate_site.py` checks local links, fragments, referenced assets and basic document requirements.

Showcase items and future insight topics are ordinary semantic HTML sections. Public showcases use the shared two-column `.showcase-card` layout and matching illustration ratio, industry/status labels, capability tags, repository link and portal action; optional resource links sit above aligned actions. Desktop card rows share a height and action baseline; small screens stack cards at natural height. Preserve the distinction between published, private and in-development work, and do not introduce a content system until the site needs one.

## Hosting boundary

The repository root is intended to be the GitHub Pages publishing directory. `CNAME` records the intended `www.jasperinsight.com` hostname, but the site has not been published and the custom domain must not be activated before owner approval and domain/DNS verification. The existing Enterprise Data Architecture portal is a separate project and is linked to, not built or deployed from this repository.
