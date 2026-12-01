# Jasper Insight

A lightweight, responsive consultancy website for **Jasper Insight — Enterprise Architecture. Data. Intelligence.**

The site uses semantic HTML, shared CSS, a small vanilla JavaScript file and local SVG assets. It has no build step, paid hosting dependency, analytics, cookies or external JavaScript libraries.

## Pages

- Home — `index.html`
- Expertise — `expertise.html`
- Showcase — `showcase.html`
- Insights — `insights.html`
- About — `about.html`
- Contact — `contact.html`

See [docs/website-structure.md](docs/website-structure.md) for the page and asset conventions.

## Local preview

From the repository root, start Python's built-in static server:

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and stop the server with `Ctrl+C`.

No package installation or compilation is required. Python 3 is only needed for the development server and validation script.

## Validation

Run the repeatable local checks from the repository root:

```powershell
python scripts/validate_site.py
```

This checks local page and asset references, in-page fragments, duplicate IDs, page titles/descriptions, one primary heading per page, image alternative text and safe `target="_blank"` links. Check the external showcase destination separately when online; the validator intentionally does not make network requests.

Before any release, also review the pages at desktop, tablet and mobile widths, exercise keyboard navigation, and confirm the pending public contact details with the owner.

## Deployment preparation

The intended production address is `https://www.jasperinsight.com/`. The root `CNAME` file is prepared for that hostname; its presence here does not publish the site or configure DNS.

**Do not publish or activate the custom domain without Stuart's explicit approval.** Before a future release:

1. Review and approve website content, particularly the public contact details.
2. Verify control of the domain and configure the required DNS records with the domain provider.
3. Run the validation script and complete a browser, responsive and accessibility review.
4. In the GitHub repository's **Settings → Pages**, select the approved publishing source (the `main` branch, repository root, or an explicitly approved deployment workflow).
5. Add/verify `www.jasperinsight.com` in Pages settings only as part of the approved release; confirm HTTPS before directing visitors.

No GitHub Actions deployment workflow is enabled by this starter site. Do not change the separate Enterprise Data Architecture portal.

## Content accuracy

The portal is identified as an independent proof of concept using illustrative business concepts. Future showcase initiatives are labelled in development. No articles are shown as published. Contact information is limited to the confirmed business email and location.
