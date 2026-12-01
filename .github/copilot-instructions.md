# Jasper Insight website instructions

## Project shape
- This is a framework-free static website for GitHub Pages.
- Public pages live in the repository root; shared styles, scripts and SVG assets live in `assets/`.
- Keep internal links relative and do not add a build system or external runtime dependencies without a clear need.
- The site structure and content conventions are documented in `docs/website-structure.md`.

## Content and accuracy
- Preserve the Jasper Insight brand: "Enterprise Architecture. Data. Intelligence."
- Do not invent contact details, qualifications, endorsements, clients, published articles or completed showcase work.
- Describe the Enterprise Data Architecture Portal as an independent proof of concept with illustrative concepts.
- Label the Data Migration Assurance Framework and Agentic Architecture and Engineering Framework as in development; do not add fictional live demos.
- Keep human oversight explicit when describing AI-assisted engineering.

## Changes and validation
- Maintain semantic HTML, keyboard-accessible navigation, reduced-motion support and responsive layouts.
- Avoid tracking, cookies, paid services and unnecessary external libraries.
- Run `python scripts/validate_site.py` after changing pages, links or assets.
- Do not publish, configure a live custom domain, or change the independent Enterprise Data Architecture portal as part of website work.
