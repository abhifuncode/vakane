# Vakane Engineering website


A minimal, fast, static website for a third-party inspection, verification and assessment company. It has 46 pages and no framework.

## Folders
- `site/` – the finished website. Upload this folder to any host (Netlify, Vercel, Hostinger, cPanel, S3).
- `src/data.py` – **all the content**: brand name, phone, email, address, practices, services, regulated programmes and articles.
- `src/templates.py` – the benefits, scope factors, process and FAQ for each practice. Each service's own checklist is the `points` list in `data.py`.
- `src/assets/` – `styles.css`, `main.js` and the favicon.
- `src/build.py` – the generator. It turns the content into the pages in `site/`.

## Make changes
1. Edit `src/data.py`. Start with `BRAND` at the top: the name, phone numbers, email, address and WhatsApp number.
2. Rebuild:
   ```
   python3 src/build.py
   ```
3. Open `site/index.html` or upload `site/`.

## Before going live
- **Contact form:** set `FORM_ENDPOINT` in `src/build.py` to a form service URL, such as Formspree or Getform. Until you do, the form opens the visitor's email app.
- **Domain:** replace `https://abhifuncode.github.io/vakane/` in `build.py` so the generated `sitemap.xml` uses your domain.
- **Placeholders to replace:** team names and photos (`team.html`), client logos (`clients.html`), the recognition items (`recognition.html`), the field office addresses and the social media links.
- **Approvals:** programmes such as India's metal-scrap PSI, Egypt's conformity certificates, Malaysia's scrap inspection, FSSAI third-party audits and GAFTA superintendence need the inspecting company to be approved or recognised by that authority. Update the service wording once your approvals are in place.
- **Adding a service:** add one `add(...)` line in `data.py` and rebuild. The service then gets its own page and appears in its practice, the menu counts and the sitemap.

## Photos
The photos in `src/assets/img/` come from Unsplash, under the Unsplash License: free for commercial use, no attribution required. Each photo has two sizes, `name.webp` (1600px wide) and `name-sm.webp` (820px wide). To swap a photo, replace both files and keep the same name.
