# Prioritized SEO Fix Plan & Implementation Roadmap
**Website:** https://savetimeconcretemix.com/  
**Audit Date:** November 18, 2026  
**Auditor:** Senior Technical SEO Engineer & WordPress Specialist  
**Execution Mandate:** Read-Only Audit Complete. The following plan details the exact remediation sequence, implementation methods, and verification protocols.

---

## 1. Action Matrix by Priority & Implementation Tier

```
┌────────────────────────────────────────────────────────────────────────┐
│                        PRIORITIZED SEO ROADMAP                         │
├─────────────────────┬────────────────────┬─────────────────────────────┤
│ Phase 1: Critical   │ Days 1 – 3         │ Emergency Crawl & Indexing  │
│ Phase 2: Technical  │ Week 1             │ Sitemaps, Caching, Security │
│ Phase 3: Local/Meta │ Weeks 2 – 3        │ Metadata, URLs, LocalSchema │
│ Phase 4: Core Web V │ Weeks 3 – 4        │ TTFB & Mobile Performance   │
│ Phase 5: Expansion  │ Month 2            │ Service Architecture & Blog │
└─────────────────────┴────────────────────┴─────────────────────────────┘
```

---

## Phase 1: Critical Emergency Fixes (Days 1 – 3)

### 1.1 Fix 14 Broken Homepage Location Links (HTTP 404)
- **Problem:** The 14 location cards on the homepage point to `/areas/[location]/`, returning 404 Not Found.
- **Implementation:**
  - In WordPress Admin > Pages > Edit Homepage with Elementor.
  - Update the 14 link widgets to point to the actual current live URLs (`/awc-[location]/`), OR implement immediate Nginx rewrites from `/areas/(.*)` to `/awc-$1` until full URL migration is executed.
- **Classification:** WordPress Admin / Elementor Editor.
- **Verification:** Run `curl -ILs https://savetimeconcretemix.com/areas/london/`; must return `200` or `301`.

### 1.2 Remediate Duplicate Staging Homepage (`/nd-home/`)
- **Problem:** `/nd-home/` is live (200 OK), carries self-referential canonical, and cannibalizes `/`.
- **Implementation:**
  - Add permanent 301 redirect: `/nd-home/` -> `https://savetimeconcretemix.com/`.
  - In WordPress Admin > Pages, move "ND Home" (ID: 1705) to Trash or set to Draft.
  - Purge XML sitemap cache.
- **Classification:** WordPress Admin / Redirection Plugin.
- **Verification:** `curl -sI https://savetimeconcretemix.com/nd-home/` returns `301 Moved Permanently`.

### 1.3 Fix Site-Wide Broken Terms Link (`/t&c/`)
- **Problem:** Footer link to Terms & Conditions returns 404.
- **Implementation:**
  - Create a published page at `/terms-and-conditions/`.
  - Update Elementor Header & Footer Builder footer template link to point to `/terms-and-conditions/`.
- **Classification:** WordPress Admin.
- **Verification:** `curl -ILs https://savetimeconcretemix.com/terms-and-conditions/` returns `200`.

### 1.4 301 Redirect Dummy Page with Lorem Ipsum (`/contact-us-2/`)
- **Problem:** Contains *"Add Your Heading Text Here"* and *"30/4, lorem ipsum"*.
- **Implementation:** 301 redirect `/contact-us-2/` to `/contact-us/` and delete the page.
- **Classification:** WordPress Admin.
- **Verification:** `curl -sI https://savetimeconcretemix.com/contact-us-2/` returns `301`.

### 1.5 Clean Contaminated Schema JSON-LD
- **Problem:** Production schema contains `http://localhost/wordpress`, a 404 logo URL, publisher name `"Concrete Plus"`, and `"en-US"`.
- **Implementation:**
  - In Rank Math > General Settings > Local SEO:
    - Update Name to `SaveTime Concrete`.
    - Upload current valid logo URL (`/wp-content/uploads/2026/01/cropped-fav-icon-1-192x192.png`).
  - In Users > Profile (`concrete-plus`): Remove `http://localhost/wordpress` from Website field.
  - In Settings > General: Ensure site language is `English (UK)`.
- **Classification:** WordPress Admin Settings.
- **Verification:** Inspect raw JSON-LD on homepage; confirm no localhost references, valid 200 logo, and `en-GB`.

### 1.6 Fix Homepage H1 Spacing Defect
- **Problem:** Main H1 contains missing whitespace: `"Concrete,Delivered"` and `"Londonand"`.
- **Implementation:** Edit Homepage in Elementor; correct heading text to:  
  `Reliable Ready-Mix Concrete, Delivered Across London and Surrounding Areas`.
- **Classification:** WordPress Admin / Elementor.
- **Verification:** Inspect DOM; confirm spaces after comma and between London and and.

---

## Phase 2: Technical & Indexation Remediation (Week 1)

### 2.1 Remove Elementor Template Post Type from XML Sitemap
- **Problem:** `elementor-hf-sitemap.xml` exposes internal template parts that 301 redirect.
- **Implementation:** In Rank Math > Sitemap Settings > Post Types > `elementor-hf`, toggle **Include in Sitemap** to **OFF**.
- **Classification:** WordPress Admin.
- **Verification:** `curl -s https://savetimeconcretemix.com/sitemap_index.xml` must not contain `elementor-hf-sitemap.xml`.

### 2.2 Purge Dummy / Placeholder Pages from Index
- **Implementation:**
  - Delete `/sample-page/` (return HTTP 410 Gone or 301 to `/`).
  - Delete or set to Draft: `/coming-soon/`.
- **Classification:** WordPress Admin > Pages.
- **Verification:** Verify URLs no longer appear in `page-sitemap.xml`.

### 2.3 Eliminate 2-Hop Redirect Chain on HTTP www
- **Problem:** `http://www.savetimeconcretemix.com/` executes 2 redirects before reaching final URL.
- **Implementation:** In Nginx configuration, update port 80 and www blocks to return `301 https://savetimeconcretemix.com$request_uri` directly.
- **Classification:** Server / Nginx Configuration.
- **Verification:** `curl -sIL http://www.savetimeconcretemix.com/` shows exactly one 301 hop.

### 2.4 Disable WP REST API User Enumeration
- **Problem:** `/wp-json/wp/v2/users` exposes username `concrete-plus`.
- **Implementation:** Add security filter to child theme `functions.php`:
  ```php
  add_filter('rest_endpoints', function($endpoints) {
      if (!is_user_logged_in() && isset($endpoints['/wp/v2/users'])) {
          unset($endpoints['/wp/v2/users']);
      }
      return $endpoints;
  });
  ```
- **Classification:** WordPress Theme Code (`functions.php`).
- **Verification:** `curl -s https://savetimeconcretemix.com/wp-json/wp/v2/users` returns 401 or empty list.

### 2.5 Consolidate Redundant Plugins
- **Problem:** Conflicting analytics plugins (MonsterInsights + Site Kit) and redundant form/SMTP plugins cause script bloat.
- **Implementation:**
  - Deactivate & delete: `MonsterInsights` (keep `Google Site Kit`).
  - Deactivate & delete: `GoSMTP` (keep `WP Mail SMTP`).
  - Deactivate & delete: `WPForms` (keep `Contact Form 7`).
  - Deactivate & delete: `Duplicator` (migration tool).
- **Classification:** WordPress Admin > Plugins.
- **Verification:** Check `/wp-json/` namespaces; confirm unneeded namespaces are removed.

---

## Phase 3: On-Page & Local Architecture Realignment (Weeks 2 – 3)

### 3.1 Deploy Unique Title Tags & Meta Descriptions for All 18 Duplicate Pages
- **Implementation:** Edit each page in WordPress and populate custom Rank Math SEO fields:
  - 14 Location Pages: Write localized titles and descriptions matching regional intent.
  - `/about-us/`: `About SaveTime Concrete | UK Ready Mix & Pumping Specialists`
  - `/areas-we-cover/`: `Areas We Cover | Concrete Delivery Across London, Berkshire & Essex`
  - `/concrete-calculator/`: `Concrete Volume Calculator ($m^3$) | Ready Mix Estimator | SaveTime`
  - `/screed-calculator/`: `Floor Screed Calculator ($m^3$) | Estimate Floor Area Screed`
- **Classification:** WordPress Admin / Content SEO.
- **Verification:** Re-crawl with audit script; verify 0 duplicate titles in `04-on-page-seo.csv`.

### 3.2 Standardize Heading Hierarchy (One H1 per Page, Remove "AWC-")
- **Implementation:**
  - Edit all 14 location templates. Change the internal `<h1>AWC-[Location]</h1>` to a styled label or remove it entirely.
  - Enforce the main H1 as: `<h1>Concrete Supplier in [Location]</h1>`.
  - Fix double H1s on `/about-us/`, `/areas-we-cover/`, and `/privacy-policy/`.
  - Change `/contact-us/` H1 from `Contact Info` to `<h1>Contact SaveTime Concrete</h1>`.
- **Classification:** Elementor Template Editor.
- **Verification:** Run BeautifulSoup parser on all pages; confirm `h1_count == 1` across all pages.

### 3.3 Permanent URL Migration from `/awc-[slug]/` to `/areas/[slug]/`
- **Implementation:**
  - Update page permalinks in WordPress from `awc-london` to `london` under parent `areas` (or slug `areas/london`).
  - Implement 301 redirects from all legacy `/awc-*` URLs to new `/areas/*` URLs.
  - Update all internal menu and footer links.
- **Classification:** WordPress Admin / Redirection.
- **Verification:** Requesting `/awc-london/` returns `301` to `/areas/london/`, which returns `200`.

### 3.4 Deploy Dual-Depot LocalBusiness JSON-LD Schema
- **Implementation:** Deploy the complete multi-location schema (Organization + Windsor Depot + Brentwood Depot) via child theme `functions.php` or Rank Math Schema Generator.
- **Classification:** WordPress Theme Code / Rank Math.
- **Verification:** Test homepage in Google Rich Results Test; verify 2 distinct `ConcreteContractor` / `LocalBusiness` entities with complete addresses, geo-coordinates, and telephone numbers.

---

## Phase 4: Core Web Vitals & Caching Optimization (Weeks 3 – 4)

### 4.1 Implement Server Page Caching (Target: TTFB < 400ms)
- **Implementation:**
  - Install and configure WP Rocket (or WP Super Cache / LiteSpeed Cache).
  - Enable Mobile Caching.
  - Set Cache Lifespan to 10 hours.
- **Classification:** WordPress Admin / Plugin.
- **Verification:** `curl -o /dev/null -s -w 'TTFB: %{time_starttransfer}s\n' https://savetimeconcretemix.com/` drops from 3.07s to < 0.40s.

### 4.2 Asset Minification, CSS & JavaScript Optimization
- **Implementation:**
  - Enable CSS/JS minification.
  - Enable "Load JavaScript deferred".
  - Enable "Remove Unused CSS".
  - Defer jQuery migrate.
- **Classification:** WP Rocket / Autoptimize settings.
- **Verification:** Re-run Google Lighthouse Mobile; verify Unused JavaScript drops by 150+ KiB.

### 4.3 WebP Conversion & High-Priority Hero Preload
- **Implementation:**
  - Bulk convert media library JPEG/PNG images to WebP.
  - Add `fetchpriority="high"` and remove `loading="lazy"` from the homepage hero banner image.
  - Rename AI raw export image `ChatGPT-Image-Jul-31-2026-05_06_14-AM.png` to `ready-mix-concrete-delivery-london.webp`.
- **Classification:** WordPress Admin / Media Library.
- **Verification:** Verify image requests return `image/webp`.

---

## Phase 5: Commercial Service Architecture Expansion (Month 2)

### 5.1 Break Out Dedicated Service Landing Pages
- **Implementation:** Create distinct commercial pages with technical mix guides, pump reach specifications, and local CTAs:
  - `https://savetimeconcretemix.com/services/ready-mix-concrete/`
  - `https://savetimeconcretemix.com/services/volumetric-concrete/`
  - `https://savetimeconcretemix.com/services/concrete-pump-hire/`
  - `https://savetimeconcretemix.com/services/boom-pump-hire/`
  - `https://savetimeconcretemix.com/services/line-pump-hire/`
  - `https://savetimeconcretemix.com/services/floor-screed/`
- **Classification:** WordPress Admin / Content Creation.
- **Verification:** All service pages return 200 OK and are linked in the primary navigation.

### 5.2 Remediate Blog Permalinks & Taxonomy
- **Implementation:**
  - 301 redirect `/choosing-the-right-concrete-pump-boom-pump-vs-line-pump-explained-2/` to `/what-is-volumetric-concrete/`.
  - 301 redirect `/choosing-the-right-concr-what-is-ready-mix-concrete/` to `/what-is-ready-mix-concrete/`.
  - Create blog categories (`Concrete Delivery`, `Pumping Equipment`, `Mix Formulations`) and remove `Uncategorized`.
- **Classification:** WordPress Admin > Posts.
- **Verification:** Check redirect status codes and sitemap index.
