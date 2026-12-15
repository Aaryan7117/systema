# Kanso House — Simulation Showcase (`/mockup`)

Prototype created in **Why & Whatever (W&W)** Editorial Mode for Pipeline 2 Stage 2. All property copy, wing specifications, nightly rates, architectural SVG plates, and booking inquiry workflows are fictional simulation data.

## Simulated Flows

1. **Asymmetric Wing Switcher (`#residences`):**
   - Client-side static catalog (`WINGS` in `app.js`) covering `Courtyard Pavilion` (max 2 / 68 m²), `Cedar Loft` (max 4 / 112 m²), and `Garden Study` (max 2 / 54 m²).
   - Replace with approved CMS/property inventory endpoint and verified architectural data before production.
2. **Live Estimate Calculation (`#inquiry`):**
   - Mock nightly rate multiplication (`nights × simulated nightlyRate`) formatted locally via `Intl.NumberFormat`.
   - Replace with live availability, seasonal pricing, tax/fee rules, and real-time room inventory checks.
3. **Private Inquiry Submission & Receipt (`#inquiry-form` -> `#inquiry-receipt`):**
   - Client-side `novalidate` validation, wing capacity enforcement, and a 400 ms `setTimeout` generating an in-memory reference ID (`SIM-KH-*`).
   - Zero persistence (`localStorage`/`sessionStorage` unused) and zero network calls (`fetch`/`XMLHttpRequest` unused). Replace with server-side validation, CSRF protection, transactional email dispatch, and CRM webhook integration.

## Assets & Metadata to Replace Before Production

- **Architectural SVG Plates:** Inline elevation and floor-plan `<svg>` placeholders in `index.html` and `app.js` -> replace with approved photography, commissioned architectural drawings, or production media assets with explicit dimensions and `alt` text.
- **Fonts:** Currently loaded from Google Fonts (`Space Grotesk` and `Inter`) -> self-host or verify approved licensing and font preloading for production CSP.
- **Metadata & Indexing:** Replace `<meta name="robots" content="noindex, nofollow">` and `https://simulation.example.invalid/kanso-house` canonical/OG URLs with the live production domain and verified SEO metadata.
- **Brand & Legal Verification:** Confirm final property name, legal disclosures, privacy policy link, and approved W&W campaign copy before removing the sticky `UNREVIEWED / SIMULATION — Mock Data Only` banner.

Status: UNREVIEWED / SIMULATION (not production-verified)
