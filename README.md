# Poomphan (Win) Chanvittayanuchit, PhD — Path B SEO + AEO/GEO Static Portfolio

Static, zero-framework portfolio site built for fast Core Web Vitals, technical SEO, and AI search discoverability (AEO/GEO), aligned 100% with the canonical `knowledge/` career records (`2026-12-09`).

## What Is Included
- **5 semantic HTML5 pages:** `/`, `/experience/`, `/publications/`, `/education/`, `/faq/`
- **5 matching Markdown twins:** `/index.md`, `/experience/index.md`, `/publications/index.md`, `/education/index.md`, `/faq/index.md` advertised via `<link rel="alternate" type="text/markdown">`
- **Structured data (JSON-LD in `<head>`):** `Person`, `ProfilePage`, `WebSite`, `CollectionPage`, `BreadcrumbList`, `FAQPage` — strictly matching visible copy (zero cloaking)
- **Machine-readable feeds:** `/llms.txt`, `/sitemap.xml`, `/robots.txt`, `/_headers`
- **Analytics preserved:** Existing GA4 measurement ID `G-67HP9667DY`
- **Verified real photos:** Original UNCC Bangkok UNEP delegate panel photo, ASEAN delegates photo, and PW monogram favicon in `assets/img/`

## Step 1: Set Your Final Live Domain (1 Command)
Before deploying, regenerate canonical URLs, `sitemap.xml`, `robots.txt`, `llms.txt`, and JSON-LD with your real URL (either your custom domain or Cloudflare/GitHub Pages subdomain):

```bash
python3 build_site.py --base-url https://YOUR-DOMAIN-HERE
```

## Step 2: Deploy Free in 2 Minutes
- **Cloudflare Pages (Recommended — supports `_headers` automatically):**
  1. Go to Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Upload assets** (or connect a GitHub repo).
  2. Drag and drop this `portfolio_site/` folder (excluding `build_site.py` if preferred, or deploy directly).
  3. Attach a custom personal brand domain (e.g. `poomphanwin.com` or `winchan.energy`) under **Custom domains**.
- **GitHub Pages (Alternative):**
  1. Push this folder to a GitHub repository (e.g. `username.github.io`) and enable **Settings → Pages → Deploy from branch**.

## Step 3: Post-Launch SEO & AEO/GEO Checklist
1. Verify your domain in **Google Search Console** and submit `https://YOUR-DOMAIN/sitemap.xml`.
2. Run **Google Rich Results Test** on `/` and `/faq/` to confirm valid `Person`, `ProfilePage`, `BreadcrumbList`, and `FAQPage` schemas.
3. Update the `Website` link on your LinkedIn profile and future CVs (and add a brief banner link on your legacy Google Site pointing visitors to the new domain).
4. After 4–8 weeks, review Google Search Console queries and refresh headings/FAQs for real impressions not yet answered clearly on the page.
