# Complete SEO Audit & Master Issue Register
**Client Website:** https://savetimeconcretemix.com/  
**Business Name:** SaveTime Concrete (also branded as SaveTime Concrete Mix / Concrete Plus)  
**Industry:** Concrete Supply, Volumetric Concrete, Ready-Mix Concrete, Liquid Screed & Concrete Pump Hire  
**Geographic Coverage:** Greater London, Berkshire, Essex, North Kent, Surrey, and Home Counties  
**Operating Depots:**  
1. **West London / Berkshire Depot:** Mount Apollo Yard, Mount Hills, Windsor, SL4 4RH  
2. **East London / Essex Depot:** Grove Farm, Brooke Street, Brentwood, CM14 5NG  
**Audit Conducted:** November 18, 2026  
**Auditor:** Senior Technical SEO Engineer, WordPress Specialist & Website Auditor  
**Audit Status:** Complete Read-Only Audit (Live Site Unmodified)

---

## 1. Audit Scope & Methodology

This audit evaluated all publicly discoverable assets associated with `savetimeconcretemix.com`. Discovery and analysis were conducted via:
1. **XML Sitemap Parsing:** Extraction and inspection of `sitemap_index.xml`, `page-sitemap.xml`, `post-sitemap.xml`, `elementor-hf-sitemap.xml`, and `category-sitemap.xml`.
2. **WordPress REST API Inspection:** Endpoint enumeration across `/wp-json/wp/v2/pages`, `/posts`, `/categories`, `/tags`, `/types`, `/taxonomies`, and `/users`.
3. **Recursive Site-Wide Spidering:** Headless HTML extraction, link-graph calculation, depth tracking, and orphan identification.
4. **Google Lighthouse Audits:** Local headless Chromium audits (v13.6.0) across Mobile and Desktop form factors measuring Core Web Vitals (LCP, FCP, CLS, TBT, TTFB).
5. **Protocol & Server Configuration Probing:** Testing HTTP/HTTPS, www/non-www, trailing slashes, case sensitivity, 404 response codes, and HTTP caching headers.
6. **Schema Validation:** Parsing all `application/ld+json` blocks against Schema.org standards.

---

## 2. Master Issue Register

The following register documents every verified SEO defect, ranked by severity.

### Category Overview:
- **Technical SEO (TEC)**
- **On-Page SEO (ONP)**
- **Local SEO (LOC)**
- **Performance & Infrastructure (PERF)**
- **WordPress & CMS Configuration (WP)**
- **Content Quality & Architecture (CONT)**

---

### Issue TEC-01: 14 Broken Location Links on Homepage (HTTP 404 Errors)
- **Category:** Technical SEO / Crawlability
- **Severity:** **CRITICAL**
- **Affected URL:** `https://savetimeconcretemix.com/`
- **Target Broken URLs:**
  1. `https://savetimeconcretemix.com/areas/london/` (HTTP 404)
  2. `https://savetimeconcretemix.com/areas/windsor/` (HTTP 404)
  3. `https://savetimeconcretemix.com/areas/maidenhead/` (HTTP 404)
  4. `https://savetimeconcretemix.com/areas/slough/` (HTTP 404)
  5. `https://savetimeconcretemix.com/areas/ascot/` (HTTP 404)
  6. `https://savetimeconcretemix.com/areas/bracknell/` (HTTP 404)
  7. `https://savetimeconcretemix.com/areas/staines-egham/` (HTTP 404)
  8. `https://savetimeconcretemix.com/areas/west-london-heathrow/` (HTTP 404)
  9. `https://savetimeconcretemix.com/areas/brentwood/` (HTTP 404)
  10. `https://savetimeconcretemix.com/areas/romford/` (HTTP 404)
  11. `https://savetimeconcretemix.com/areas/billericay/` (HTTP 404)
  12. `https://savetimeconcretemix.com/areas/basildon/` (HTTP 404)
  13. `https://savetimeconcretemix.com/areas/chelmsford/` (HTTP 404)
  14. `https://savetimeconcretemix.com/areas/dartford-north-kent/` (HTTP 404)
- **Description:** On the homepage, 14 prominent geographic service cards link to `/areas/[location]/`. None of these routes exist on the WordPress installation. The actual pages were created under the prefix `/awc-[location]/` (e.g. `/awc-london/`).
- **Evidence:** Running `curl -ILs https://savetimeconcretemix.com/areas/london/` returns `HTTP/2 404`. Running `curl -ILs https://savetimeconcretemix.com/awc-london/` returns `HTTP/2 200`.
- **Recommended Solution:**
  1. Option A (Immediate Fix): Update the href targets in the Elementor homepage template to point to the actual URLs.
  2. Option B (Recommended Architecture): Change the WordPress slugs from `/awc-[slug]/` to `/areas/[slug]/`, implement 301 redirects from old `/awc-*` to new `/areas/*`, and ensure all homepage links point to `/areas/*`.
- **Implementation Method:** WordPress Admin > Elementor Page Editor on Homepage, OR WordPress Permalinks / Redirection plugin.
- **Verification Method:** `curl -ILs https://savetimeconcretemix.com/areas/london/` must return `HTTP/2 200` or `301`.

---

### Issue TEC-02: Live Indexable Duplicate Homepage (`/nd-home/`)
- **Category:** Technical SEO / Indexation & Duplicate Content
- **Severity:** **CRITICAL**
- **Affected URL:** `https://savetimeconcretemix.com/nd-home/`
- **Description:** A duplicate homepage exists at `/nd-home/` (New Design Home). It is published with HTTP 200, contains 1,966 words of content, has a self-referential canonical tag, and is actively submitted to search engines in `page-sitemap.xml`.
- **Evidence:**
  - Status: `HTTP/2 200`
  - Canonical: `<link rel="canonical" href="https://savetimeconcretemix.com/nd-home/" />`
  - Meta Robots: `index, follow`
  - Title: Identical to homepage: `Ready Mix Concrete Supplier UK | SaveTime Concrete – Fast Delivery`
  - Meta Description: Identical to homepage.
- **Recommended Solution:** Add a permanent 301 redirect in Nginx or WordPress Redirection from `/nd-home/` to `https://savetimeconcretemix.com/`, then delete or draft the page in WordPress admin and purge from the XML sitemap.
- **Implementation Method:** Nginx redirect directive or Rank Math / Redirection plugin.
- **Verification Method:** `curl -sI https://savetimeconcretemix.com/nd-home/` must return `HTTP/2 301` with `Location: https://savetimeconcretemix.com/`.

---

### Issue TEC-03: Broken Internal Terms & Conditions Link (`/t&c/`)
- **Category:** Technical SEO / Broken Links
- **Severity:** **MEDIUM**
- **Affected URLs:**
  - `https://savetimeconcretemix.com/` (Footer link)
  - `https://savetimeconcretemix.com/areas-we-cover/` (Footer link)
- **Target URL:** `https://savetimeconcretemix.com/t&c/`
- **Description:** The site-wide footer link labeled "Terms & Conditions" points to `/t&c/`, which does not exist and returns a 404 error.
- **Evidence:** `curl -ILs https://savetimeconcretemix.com/t&c/` returns `HTTP/2 404`.
- **Recommended Solution:** Create a published "Terms & Conditions" page at `/terms-and-conditions/` (avoid ampersand `&` in slugs as it causes URL encoding issues) and update the footer menu link.
- **Implementation Method:** WordPress Admin > Pages > Add New, and Appearance > Menus / Elementor Footer Builder.
- **Verification Method:** `curl -ILs https://savetimeconcretemix.com/terms-and-conditions/` returns `200`.

---

### Issue TEC-04: Elementor Header & Footer Template Parts Exposed in XML Sitemap
- **Category:** Technical SEO / Sitemaps
- **Severity:** **HIGH**
- **Affected URL:** `https://savetimeconcretemix.com/elementor-hf-sitemap.xml`
- **Internal Entries:**
  - `https://savetimeconcretemix.com/elementor-hf/home-2-2/` (HTTP 301 -> `/`)
  - `https://savetimeconcretemix.com/elementor-hf/home-2-2-2/` (HTTP 301 -> `/`)
- **Description:** Rank Math SEO is configured to generate an XML sitemap for the custom post type `elementor-hf` (Elementor Header & Footer Builder). These are internal theme layout templates, not public pages. Both URLs currently 301 redirect back to the homepage.
- **Evidence:**
  - `sitemap_index.xml` links to `elementor-hf-sitemap.xml`.
  - Fetching either URL returns `HTTP/2 301 Location: https://savetimeconcretemix.com`.
  - Submitting 301 redirect URLs in an XML sitemap wastes crawl budget and causes Google Search Console sitemap warnings.
- **Recommended Solution:** In Rank Math SEO Settings > Sitemap Settings > Post Types > `elementor-hf`, toggle **Include in Sitemap** to **OFF**.
- **Implementation Method:** WordPress Admin > Rank Math > Sitemap Settings.
- **Verification Method:** Fetching `https://savetimeconcretemix.com/sitemap_index.xml` must not contain `<loc>https://savetimeconcretemix.com/elementor-hf-sitemap.xml</loc>`.

---

### Issue TEC-05: Redirect Chain on HTTP www Request (2-Hop 301 Chain)
- **Category:** Technical SEO / URL Normalization
- **Severity:** **LOW**
- **Affected URL:** `http://www.savetimeconcretemix.com/`
- **Description:** Requesting the HTTP www version triggers two successive 301 redirects before landing on the final canonical HTTPS non-www homepage:
  - Step 1: `http://www.savetimeconcretemix.com/` -> 301 to `https://www.savetimeconcretemix.com/`
  - Step 2: `https://www.savetimeconcretemix.com/` -> 301 to `https://savetimeconcretemix.com/`
- **Evidence:** Verified via Python redirect tracker and curl:
  ```
  http://www.savetimeconcretemix.com/ (301)
   -> https://www.savetimeconcretemix.com/ (301)
   -> https://savetimeconcretemix.com/ (200)
  ```
- **Recommended Solution:** Update Nginx server configuration so that all `http://*` and `https://www.*` requests redirect in a single hop directly to `https://savetimeconcretemix.com$request_uri`.
- **Implementation Method:** Nginx server block configuration.
- **Verification Method:** `curl -sIL http://www.savetimeconcretemix.com/` must show exactly one 301 response.

---

### Issue TEC-06: Case Sensitivity & Lack of Canonical 301 Redirect for Uppercase URLs
- **Category:** Technical SEO / URL Canonicalization
- **Severity:** **LOW**
- **Affected URL:** `https://savetimeconcretemix.com/ABOUT-US/`
- **Description:** Requesting uppercase or mixed-case URLs returns `HTTP 200 OK` directly without issuing a 301 redirect to the standard lowercase URL. While a lowercase canonical tag is present in the HTML, serving 200 on multiple URL variations creates unnecessary crawl duplication.
- **Evidence:** `curl -sIL https://savetimeconcretemix.com/ABOUT-US/` returns `HTTP/2 200`.
- **Recommended Solution:** Implement an Nginx lowercase rewrite rule or use WordPress redirect handling to enforce lowercase URLs via 301 redirect.
- **Implementation Method:** Nginx configuration or WordPress rewrite rules.
- **Verification Method:** `curl -sI https://savetimeconcretemix.com/ABOUT-US/` returns `301` to `/about-us/`.

---

### Issue ONP-01: Blanket Title Tag & Meta Description Duplication Across 18 Pages
- **Category:** On-Page SEO / Metadata
- **Severity:** **CRITICAL**
- **Affected URLs (18 Pages Total):**
  - Core Pages: `/about-us/`, `/areas-we-cover/`, `/concrete-calculator/`, `/screed-calculator/`
  - All 14 Location Pages: `/awc-london/`, `/awc-windsor/`, `/awc-maidenhead/`, `/awc-slough/`, `/awc-ascot/`, `/awc-bracknell/`, `/awc-staines-egham/`, `/awc-west-london-heathrow/`, `/awc-brentwood/`, `/awc-romford/`, `/awc-billericay/`, `/awc-basildon/`, `/awc-chelmsford/`, `/awc-dartford-north-kent/`
- **Identical Title Tag (55 chars):**
  `About SaveTime Concrete – Trusted Ready Mix Supplier UK`
- **Identical Meta Description (179 chars):**
  `Learn about SaveTime Concrete — a UK ready mix concrete supplier focused on quality, reliability, and exceptional customer service. Discover our mission and why builders trust us.`
- **Description:** 18 distinct pages on the website have the exact same title tag and meta description copied across them. The title describes "About SaveTime Concrete", meaning every single local landing page in London, Essex, and Berkshire presents itself to Google as an "About Us" page.
- **Recommended Solution:** Write unique, keyword-optimized titles and meta descriptions for all 18 pages.
  - *Example London:* `Ready Mix Concrete Supplier London | SaveTime Concrete Mix` | `Fast, reliable ready mix and volumetric concrete delivery in London. Boom & line pump hire, same-day delivery. Call 03330 521330 for an instant quote.`
  - *Example Windsor:* `Concrete Supplier in Windsor | Ready Mix & Pump Hire | SaveTime` | `Prompt volumetric and ready mix concrete delivered across Windsor & Berkshire. Pay only for what you lay. Order your concrete delivery today.`
- **Implementation Method:** WordPress Admin > Rank Math SEO meta box on each page.
- **Verification Method:** Re-crawl with Python audit script and check `reports/seo-audit/04-on-page-seo.csv`.

---

### Issue ONP-02: Double H1 Headings on 18 Pages & Non-Descriptive H1 Text
- **Category:** On-Page SEO / Heading Hierarchy
- **Severity:** **HIGH**
- **Affected URLs:**
  - All 14 location pages: Each contains TWO H1 tags:
    - Tag 1: Internal codename e.g. `<h1>AWC-Chelmsford</h1>`
    - Tag 2: `<h1>Concrete Supplier in Chelmsford</h1>`
  - `/about-us/`: `['About Us', 'Reliable Concrete.Delivered When You Need It.']`
  - `/areas-we-cover/`: `['Areas We Cover', 'Concrete Delivery Across London, Windsor, Brentwood & Surrounding Areas']`
  - `/privacy-statement/`: `['Privacy Statement', 'Privacy Statement']`
  - `/privacy-policy/`: `['Privacy Policy', 'Privacy Policy']`
  - `/contact-us/`: Single H1, but reads `['Contact Info']` (poor keyword relevance)
  - `/contact-us-2/`: **Zero H1 tags** (`H1s: []`)
  - Homepage (`/`): H1 has missing spaces: `['Reliable Ready-Mix Concrete,Delivered Across Londonand Surrounding Areas']`
- **Description:** Multiple H1 tags confuse search engine parsing of the page's primary topical focus. Exposing internal acronyms ("AWC-") in the primary heading degrades user experience and keyword prominence.
- **Recommended Solution:**
  1. Enforce exactly ONE H1 tag per page.
  2. For location pages, remove the "AWC-" heading or convert it to a styled `<span>` or sub-heading, setting the primary H1 to: `<h1>Concrete Supplier in [Location]</h1>`.
  3. Fix the homepage H1 spacing error (`"Concrete, Delivered"` and `"London and"`).
  4. Change `/contact-us/` H1 from `Contact Info` to `<h1>Contact SaveTime Concrete | London, Berkshire & Essex</h1>`.
- **Implementation Method:** WordPress Elementor template editor.
- **Verification Method:** Parse HTML with BeautifulSoup; confirm `len(soup.find_all('h1')) == 1`.

---

### Issue LOC-01: 94.4% Duplicate Content Across Local Landing Pages (Doorway Page Risk)
- **Category:** Local SEO / Content Uniqueness
- **Severity:** **HIGH**
- **Affected URLs:** All 14 `/awc-*` location pages.
- **Description:** Textual comparison between location pages demonstrates up to 94.40% word-for-word identity. Only town names are swapped in the body paragraphs.
- **Evidence:** SequenceMatcher similarity between `/awc-london/` and `/awc-windsor/` is **94.40%**. Similarity between `/awc-london/` and `/awc-chelmsford/` is **78.59%**.
- **Recommended Solution:**
  1. Add depot proximity details (e.g. Windsor depot serves Windsor within 15 minutes; Brentwood depot serves Brentwood, Basildon, Chelmsford).
  2. Mention specific local borough/district coverage (e.g. in London: West London, Heathrow, Hounslow, Ealing, Kensington; in Essex: Chelmsford city centre, Springfield, Great Baddow).
  3. Highlight typical local applications (e.g., tight access driveway pours in historic Windsor, commercial slab pours in London, residential extension footings in Chelmsford).
  4. Showcase local project photos from that specific area.
- **Implementation Method:** Content rewrite in WordPress page editor.
- **Verification Method:** Diff comparison text similarity must drop below 50%.

---

### Issue LOC-02: Zero LocalBusiness Schema & Missing Structured Depot Data
- **Category:** Local SEO / Structured Data
- **Severity:** **CRITICAL**
- **Affected URLs:** Site-wide (`https://savetimeconcretemix.com/`)
- **Description:** The website operates two distinct physical batching yards/depots:
  1. Windsor Depot: `Mount Apollo Yard, Mount Hills, Windsor, SL4 4RH`
  2. Brentwood Depot: `Grove Farm, Brooke Street, Brentwood, CM14 5NG`
  However, there is **zero LocalBusiness schema** on the entire website. Instead, all pages have `@type: "Article"`. Google cannot parse the company's physical addresses, phone numbers, geo-coordinates, or operating hours for Google Maps and Local Pack ranking.
- **Evidence:** JSON-LD schema inspects as `['Person', 'Organization']`, `'WebSite'`, `'WebPage'`, `'Article'`. No `LocalBusiness`, `ConcreteContractor`, `address`, `geo`, or `telephone` properties exist.
- **Recommended Solution:** Deploy custom JSON-LD schema defining:
  - Parent Organization: `SaveTime Concrete`
  - Two `LocalBusiness` / `ConcreteContractor` department branches:
    - Windsor Branch (SL4 4RH, +44 7377 611717)
    - Brentwood Branch (CM14 5NG, +44 7917 633338)
- **Implementation Method:** Rank Math Local SEO module OR custom script injected into `header.php` / functions.php.
- **Verification Method:** Google Rich Results Test & Schema Validator must confirm valid `LocalBusiness` entities without errors.

---

### Issue LOC-03: Contaminated Production Schema (Localhost URL & 404 Logo Asset)
- **Category:** Technical SEO / Structured Data Integrity
- **Severity:** **HIGH**
- **Affected URLs:** Site-wide JSON-LD on all 51 pages
- **Description:**
  1. Rank Math's Person schema contains `"sameAs": ["http://localhost/wordpress"]`. This development staging URL is indexed by Google.
  2. The organization logo in schema points to `https://savetimeconcretemix.com/wordpress-website/wp-content/uploads/2025/10/savetimeconcrete-logo.jpg`, which returns **HTTP 404 Not Found**.
  3. The schema publisher name is `"Concrete Plus"` instead of `"SaveTime Concrete"`.
  4. The language is declared as `"inLanguage": "en-US"` instead of `"en-GB"`.
- **Evidence:** Verified by dumping the raw JSON-LD schema of `https://savetimeconcretemix.com/`.
- **Recommended Solution:**
  1. Go to Rank Math > General Settings / Titles & Meta > Local SEO & Social Meta.
  2. Update Business Name to `SaveTime Concrete`.
  3. Upload the current production logo URL to replace the broken 404 path.
  4. Remove the `http://localhost/wordpress` entry from the user profile website field (Users > concrete-plus).
  5. Set WordPress site language to `English (UK)` (Settings > General).
- **Implementation Method:** WordPress Admin Settings.
- **Verification Method:** Inspect page source JSON-LD; confirm no localhost, valid 200 OK logo URL, and `en-GB`.

---

### Issue PERF-01: Server TTFB Delay of 3.07 Seconds (No Server Page Caching)
- **Category:** Performance / Core Web Vitals
- **Severity:** **CRITICAL**
- **Affected URLs:** Site-wide (Homepage, Services, Contact, Location pages)
- **Measured Metrics (Google Lighthouse v13.6.0):**
  - **Server Response Time (TTFB):** **3,070 ms (Mobile)** / **2,640 ms (Desktop)** (Target: < 200 ms)
  - **Largest Contentful Paint (LCP):** **11.8 seconds (Mobile)** / **3.4 seconds (Desktop)** (Target: < 2.5s)
  - **First Contentful Paint (FCP):** **3.2 seconds (Mobile)** / **1.9 seconds (Desktop)** (Target: < 1.8s)
  - **Mobile Performance Score:** **59 / 100**
- **Root Cause:** Response header `cache-control: max-age=0` confirms that zero page caching is active. Every visit requires PHP to execute core WordPress, 15+ plugins (Elementor, Contact Form 7, CookieAdmin, Rank Math, etc.), and issue multiple MySQL database queries before sending the first byte of HTML.
- **Recommended Solution:**
  1. Install and configure a premier WordPress caching plugin (e.g. WP Rocket, LiteSpeed Cache, or WP Super Cache).
  2. Enable Nginx FastCGI microcaching if VPS access is available.
  3. Set proper HTTP browser caching headers (`Cache-Control: public, max-age=31536000` for static assets; `stale-while-revalidate` for HTML).
- **Implementation Method:** WordPress Plugin installation or Nginx fastcgi_cache configuration.
- **Verification Method:** Re-run curl timing: `curl -o /dev/null -s -w 'TTFB: %{time_starttransfer}\n' https://savetimeconcretemix.com/`. TTFB must drop below 0.5s.

---

### Issue WP-01: Redundant & Conflicting Plugin Bloat
- **Category:** WordPress CMS / Asset Optimization
- **Severity:** **HIGH**
- **Affected URLs:** Site-wide
- **Description:** Inspection of the WordPress REST API namespaces and frontend assets revealed redundant and conflicting plugins running simultaneously:
  1. **Analytics Conflict:** Both `Google Site Kit` (`google-site-kit/v1`) AND `MonsterInsights` (`monsterinsights/v1`) are installed and firing tracking scripts.
  2. **SMTP Redundancy:** Both `GoSMTP` (`gosmtp-smtp`) AND `WP Mail SMTP` (`wp-mail-smtp/setup-wizard/v1`) are installed.
  3. **Forms Redundancy:** Both `Contact Form 7` (`contact-form-7/v1`) AND `WPForms` (`wpforms/v1`) are installed.
  4. **Migration Leftovers:** `Duplicator` (`duplicator/v1`) migration plugin is left active in production.
- **Evidence:** REST API namespaces list at `https://savetimeconcretemix.com/wp-json/`. Unused JavaScript savings identified by Lighthouse: **199 KiB**.
- **Recommended Solution:**
  - Deactivate and delete `MonsterInsights` (retain `Google Site Kit`).
  - Deactivate and delete `GoSMTP` (standardize on one SMTP client).
  - Deactivate and delete `WPForms` (standardize on `Contact Form 7`).
  - Deactivate and delete `Duplicator` (security best practice after site migration).
- **Implementation Method:** WordPress Admin > Plugins.
- **Verification Method:** Check `/wp-json/` namespaces; verify unneeded plugin endpoints are gone.

---

### Issue WP-02: Public User Enumeration via REST API
- **Category:** WordPress / Technical Security
- **Severity:** **MEDIUM**
- **Affected URL:** `https://savetimeconcretemix.com/wp-json/wp/v2/users`
- **Description:** Querying the WP REST API users endpoint exposes the administrator's username: `concrete-plus` (ID: 1). Exposing usernames assists brute-force attackers in targeting `/wp-login.php`.
- **Evidence:** `curl -s https://savetimeconcretemix.com/wp-json/wp/v2/users` returns `[{"id":1,"name":"concrete-plus","slug":"concrete-plus"...}]`.
- **Recommended Solution:** Disable REST API user enumeration for unauthenticated requests via Rank Math (Security settings) or via a custom filter in `functions.php`:
  ```php
  add_filter('rest_endpoints', function($endpoints) {
      if (!is_user_logged_in() && isset($endpoints['/wp/v2/users'])) {
          unset($endpoints['/wp/v2/users']);
      }
      return $endpoints;
  });
  ```
- **Implementation Method:** WordPress theme `functions.php` or Rank Math Security module.
- **Verification Method:** `curl -s https://savetimeconcretemix.com/wp-json/wp/v2/users` returns 401 Unauthorized or 403 Forbidden.

---

### Issue CONT-01: Flat Service Architecture with Broken In-Page Anchor Links
- **Category:** Content SEO / Site Architecture
- **Severity:** **HIGH**
- **Affected URLs:**
  - `https://savetimeconcretemix.com/our-services/`
  - Homepage navigation menu
- **Description:** SaveTime Concrete offers 9 commercial services:
  1. Ready Mix Concrete
  2. Volumetric / On-Site Mixed Concrete
  3. Floor Screed
  4. Line Pump Hire
  5. Boom Pump Hire
  6. Wheelbarrow Service
  7. Fibre Reinforced Concrete
  8. Concrete Accelerator Admixtures
  9. Concrete Retarder Admixtures
  All 9 services are crammed into a single 483-word page (`/our-services/`). The navigation menu links to anchor IDs (e.g. `href="/our-services/#line-pump-hire"`), but **none of these HTML IDs exist in the page DOM**. Users clicking "Line Pump Hire" are taken to the top of `/our-services/`.
- **SEO Impact:** The site cannot rank for high-intent queries like *"concrete pump hire London"*, *"boom pump rental Berkshire"*, or *"liquid floor screed Essex"*, because there are no dedicated landing pages matching the search intent.
- **Recommended Solution:**
  1. Fix the anchor IDs immediately on `/our-services/` so in-page navigation functions.
  2. Plan dedicated sub-service pages for the primary revenue drivers:
     - `/services/ready-mix-concrete/`
     - `/services/volumetric-concrete/`
     - `/services/concrete-pumping/` (with subsections for Boom Pump & Ground Line Pump)
     - `/services/floor-screed/`
- **Implementation Method:** WordPress Page Editor & Navigation Menu.
- **Verification Method:** Inspect DOM; verify ID attributes exist and dedicated pages return 200 OK.

---

### Issue CONT-02: Staging Artifacts, Lorem Ipsum & Dummy Pages in Production
- **Category:** Content SEO / Content Hygiene
- **Severity:** **HIGH**
- **Affected URLs:**
  1. `https://savetimeconcretemix.com/contact-us-2/` (Contains: *"Add Your Heading Text Here"*, *"30/4, lorem ipsum"*)
  2. `https://savetimeconcretemix.com/sample-page/` (Default WordPress sample text)
  3. `https://savetimeconcretemix.com/coming-soon/` (148 words thin placeholder)
- **Description:** Incomplete development pages remain published, indexable, and submitted in XML sitemaps. Search engines crawling these pages index low-quality placeholder text.
- **Recommended Solution:**
  - 301 redirect `/contact-us-2/` to `/contact-us/`.
  - Delete or set to Draft / Noindex: `/sample-page/` and `/coming-soon/`.
- **Implementation Method:** WordPress Admin > Pages.
- **Verification Method:** Verify URLs return 301 or 404/410, and are absent from XML sitemaps.

---

### Issue CONT-03: Mismatched & Truncated Blog Post Slugs
- **Category:** Content SEO / Blog
- **Severity:** **MEDIUM**
- **Affected URLs:**
  1. `https://savetimeconcretemix.com/choosing-the-right-concrete-pump-boom-pump-vs-line-pump-explained-2/`
     - **Page Title:** `What Is Volumetric Concrete? Benefits, Process & Why It Saves Money`
     - **Issue:** Slug refers to concrete pumps with `-2`, but article is about Volumetric Concrete!
  2. `https://savetimeconcretemix.com/choosing-the-right-concr-what-is-ready-mix-concrete/`
     - **Issue:** Slug was truncated mid-word (`concr-`).
- **Description:** A blog post about Volumetric Concrete was created by duplicating a concrete pump post, but the permalink was never updated. Another slug was cut off. Furthermore, all 5 posts reside in the default `Uncategorized` category (`/category/uncategorized/`).
- **Recommended Solution:**
  1. Change slug 1 to: `/what-is-volumetric-concrete-guide/` and 301 redirect the old `-2` URL.
  2. Change slug 2 to: `/what-is-ready-mix-concrete-guide/` and 301 redirect the truncated URL.
  3. Create meaningful blog categories: `Concrete Guides`, `Pumping & Equipment`, `Mix Types & Screed`, and assign posts accordingly.
- **Implementation Method:** WordPress Admin > Posts & Redirection.
- **Verification Method:** Test 301 redirects and check updated sitemap entries.

---

## 3. Summary of Issues by Status

| Status | Count | Key Examples |
| :--- | :---: | :--- |
| **Confirmed Issues** | **18** | 14 broken location links, duplicate homepage, 18 duplicate titles, 3.07s TTFB, localhost in schema, 404 logo asset, fake anchor IDs. |
| **Potential Issues** | **4** | Google Business Profile sync, Google Search Console coverage indexation status, Bing Webmaster tools integration, CDN configuration. |
| **Not Tested / Gated** | **3** | Direct Google Search Console search performance / CTR data, server MySQL slow query log, hosting control panel / SSH configuration. |
