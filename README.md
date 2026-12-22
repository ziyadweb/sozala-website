# Sozala Marketing — website

Static, dependency-free site. No framework, no database, no tracking, nothing to hack on the server side.
Languages: French (default), English, Arabic (right-to-left). Switch with the FR / EN / ع buttons or `?lang=en` / `?lang=ar`.

## Before going live (3 things)

1. **Contact details** — open `assets/js/main.js` and fill the `CONTACT` block at the top:
   - `whatsapp: "213XXXXXXXXX"` → the form opens WhatsApp with the lead's message already written.
   - `email: "contact@..."` → used if WhatsApp is empty, and shown as a link.
   - With both empty, the form copies the message and opens Instagram DMs to @sozalamarketing.
2. **Domain** — the placeholder is `https://ziyadweb.github.io/sozala-website`. Replace it everywhere with your real domain:
   `grep -rl "sozalamarketing.com" . | xargs sed -i 's#https://ziyadweb.github.io/sozala-website#https://YOUR-DOMAIN#g'`
   then run `python3 src/build.py https://YOUR-DOMAIN` (index.html is generated from `src/index.src.html`).
3. **Copy check** — read the FAQ and Method text once; they describe how Sozala works (ads stay in the client's
   Business Manager, written audit, weekly report). Adjust if any of that is not how you operate.
   The hero dashboard is labelled "illustrative data" on purpose: no fake client results are claimed anywhere.

## Editing text

- French text lives in `src/index.src.html` (then run `python3 src/build.py`).
- English and Arabic live in `assets/js/i18n.js`, same keys as the `data-i18n` attributes.

## Hosting (pick one, all free)

- **Cloudflare Pages** (recommended, fast in Algeria): drag the folder in. Uses `_headers`.
- **Netlify**: drag the folder in. Uses `_headers` + `netlify.toml`.
- **Vercel**: import the folder. Uses `vercel.json`.
- **cPanel / Hostinger / any Apache or LiteSpeed host**: upload to `public_html`. Uses `.htaccess`.

Do not upload the `src/` folder or `README.md` to shared hosting (the `.htaccess` blocks them anyway).

## Security built in

- Strict Content-Security-Policy: only the site's own scripts, styles and fonts can load. No inline scripts.
- HSTS (forced HTTPS), clickjacking protection (`X-Frame-Options: DENY`, `frame-ancestors 'none'`),
  `nosniff`, strict referrer policy, Permissions-Policy blocking camera/mic/location/payment, COOP/CORP isolation.
- No third-party requests at all: fonts are self-hosted, no Google Fonts, no analytics, no cookies.
  This also means no cookie banner is needed.
- Contact form has no backend to attack: honeypot field, minimum fill time, 20-second rate limit,
  length limits and character stripping, text only (never HTML) injection.
- `/.well-known/security.txt`, `.htaccess` blocks directory listing, dotfiles and source files.

After going live, check the grade at https://securityheaders.com and https://observatory.mozilla.org (should be A/A+).

## Files

```
index.html               home page (generated)
confidentialite.html     privacy page (Algerian law 18-07)
404.html                 not-found page
assets/css/main.css      all styles
assets/js/main.js        behaviour + CONTACT settings
assets/js/i18n.js        English and Arabic text
assets/img/              vector logo (mark, lockup, wordmark), icons, social preview image
assets/fonts/            Archivo, JetBrains Mono, IBM Plex Sans Arabic (self-hosted)
_headers, vercel.json, netlify.toml, .htaccess   security headers per host
robots.txt, sitemap.xml, site.webmanifest, .well-known/security.txt
src/                     page template + build script
```
