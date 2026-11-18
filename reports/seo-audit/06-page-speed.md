# PageSpeed & Core Web Vitals Performance Audit
**Website:** https://savetimeconcretemix.com/  
**Audit Tool:** Google Lighthouse v13.6.0 (Chromium Headless Environment)  
**Test URL:** Homepage (`https://savetimeconcretemix.com/`)  
**Audited Profiles:** Mobile (Moto G Power emulation, simulated 4G throttling) & Desktop  
**Date of Audit:** November 18, 2026  
**Auditor:** Senior WordPress Performance Engineer & Website Auditor

---

## 1. Executive Performance Summary & Scores

| Category | Mobile Score | Desktop Score | Target Standard | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Performance** | **59 / 100** | **66 / 100** | **90+** | **FAIL (Needs Urgent Work)** |
| **Accessibility** | **96 / 100** | **96 / 100** | **90+** | **PASS (Strong)** |
| **Best Practices** | **77 / 100** | **77 / 100** | **90+** | **NEEDS WORK** |
| **SEO** | **100 / 100** | **100 / 100** | **90+** | **PASS (Technical Checks)** |

*Note: While Lighthouse technical SEO checks score 100/100 (due to presence of viewport, title tag, and crawlable links), this does NOT measure content uniqueness, keyword targeting, or the 14 broken location links identified in our deep crawl.*

---

## 2. Core Web Vitals (CWV) & Key Timing Metrics

### Mobile Performance Results (Lighthouse v13.6.0)

| Metric | Measured Value | Lighthouse Score | Google Threshold (Good) | Evaluation |
| :--- | :---: | :---: | :---: | :--- |
| **Server Response Time (TTFB)** | **3,070 ms (3.07 s)** | **0 / 100** | **< 800 ms (Ideally < 200 ms)** | **CRITICAL FAILURE** |
| **First Contentful Paint (FCP)** | **3.2 s** | **43 / 100** | **< 1.8 s** | **POOR** |
| **Largest Contentful Paint (LCP)** | **11.8 s** | **0 / 100** | **< 2.5 s** | **CRITICAL FAILURE** |
| **Speed Index** | **9.8 s** | **10 / 100** | **< 3.4 s** | **POOR** |
| **Time to Interactive (TTI)** | **11.8 s** | **17 / 100** | **< 3.8 s** | **POOR** |
| **Total Blocking Time (TBT)** | **160 ms** | **94 / 100** | **< 200 ms** | **GOOD** |
| **Cumulative Layout Shift (CLS)** | **0.000** | **100 / 100** | **< 0.10** | **PERFECT** |

### Desktop Performance Results (Lighthouse v13.6.0)

| Metric | Measured Value | Lighthouse Score | Google Threshold (Good) | Evaluation |
| :--- | :---: | :---: | :---: | :--- |
| **Server Response Time (TTFB)** | **2,640 ms (2.64 s)** | **0 / 100** | **< 800 ms** | **CRITICAL FAILURE** |
| **First Contentful Paint (FCP)** | **1.9 s** | **34 / 100** | **< 1.0 s** | **NEEDS IMPROVEMENT** |
| **Largest Contentful Paint (LCP)** | **3.4 s** | **25 / 100** | **< 1.2 s** | **POOR** |
| **Speed Index** | **3.6 s** | **15 / 100** | **< 1.3 s** | **POOR** |
| **Time to Interactive (TTI)** | **3.4 s** | **72 / 100** | **< 2.0 s** | **ACCEPTABLE** |
| **Total Blocking Time (TBT)** | **0 ms** | **100 / 100** | **< 50 ms** | **PERFECT** |
| **Cumulative Layout Shift (CLS)** | **0.003** | **100 / 100** | **< 0.10** | **PERFECT** |

---

## 3. Root Cause Analysis: The 3.07-Second TTFB Bottleneck

The primary bottleneck crushing this website's performance is **Server Response Time (TTFB = 3,070 ms)**. When TTFB takes 3.07 seconds, it is mathematically impossible to achieve a sub-2.5s LCP on mobile devices.

### Why is TTFB so slow?
1. **Zero Server Page Caching:**
   - Probing the HTTP response headers reveals:
     ```http
     cache-control: max-age=0
     expires: Wed, 18 Nov 2026 03:13:56 GMT
     ```
   - No caching plugin (WP Rocket, LiteSpeed, W3 Total Cache, Cache Enabler) is active on the WordPress instance.
   - No Nginx FastCGI microcaching or reverse proxy cache is configured.
2. **Heavy PHP Execution Stack on Every Hit:**
   - Every single page request triggers WordPress core initialization, 15+ active plugins, theme files, and multiple database queries before the server can output the first byte of HTML.
3. **Database Query Latency:**
   - Multiple Elementor global kits, header/footer templates, custom typography settings, and testimonial queries execute dynamically on every visitor hit.

---

## 4. Asset Weight & Code Bloat Analysis

### JavaScript Bloat
- **Unused JavaScript:** Google Lighthouse identified **199 KiB** of unexecuted JavaScript transferred on the initial load.
- **Redundant Script Execution:**
  - `Google Site Kit` (`googlesitekit-events-provider-...`) AND `MonsterInsights` (`monsterinsights/...`) both load Google Analytics libraries and event handlers simultaneously.
  - Multiple form handlers: `Contact Form 7` scripts (`swv.js`, `contact-form-7.js`) AND `WPForms` providers load concurrently.
  - Elementor animation libraries (`e-animation-zoomIn`, `slideInUp`, `fadeInUp`, `slideInRight`) and Swiper carousel scripts load on the homepage even where native CSS animations would suffice.
  - jQuery migration scripts (`jquery-migrate.js`) load synchronously.

### CSS Bloat
- **Unused CSS:** Over 12 KiB of unused stylesheets.
- **Render-Blocking Stylesheets in `<head>`:**
  - `header-footer-elementor` CSS
  - `elementor-frontend` custom CSS
  - `elementor-post-85.css`, `elementor-post-151.css`, `elementor-post-185.css`
  - `hello-elementor` theme style and reset CSS
  - `eael-general.css` (Essential Addons for Elementor)
  - `cookieadmin-style.css`

### Google Fonts Loading
The site loads four Google font families via external stylesheets:
- `Barlow Condensed`
- `Inter`
- `Roboto`
- `Poppins`
Loading 4 separate font families from `fonts.googleapis.com` causes multiple render-blocking DNS lookups and layout reflows during text rendering.

---

## 5. Image Loading & Asset Optimization Opportunities

### 1. Modern Image Format Delivery (WebP / AVIF)
- **Current State:** The website serves predominantly legacy JPEG and uncompressed PNG images from `wp-content/uploads/`.
- **Finding:** A hero image uploaded at `https://savetimeconcretemix.com/wp-content/uploads/2026/07/ChatGPT-Image-Jul-31-2026-05_06_14-AM.png` is served as a 1536x1024 raw PNG image with default AI export naming.
- **Opportunity:** Converting existing PNG and JPEG assets to WebP or AVIF will reduce page weight by 45–65% without visual loss.

### 2. Explicit Image Dimensions (`width` and `height`)
- CLS scored a perfect 0.000 because Elementor explicitly renders dimensions on most image containers. This is a positive finding that should be maintained.

### 3. Native Lazy Loading
- Modern WordPress natively injects `loading="lazy"` on below-the-fold images. However, hero images above the fold must NOT be lazy-loaded. Ensure the primary hero banner image has `fetchpriority="high"` and `loading="eager"` to pull the LCP metric down.

---

## 6. Step-by-Step Performance Remediation Plan

```
[Target: Mobile Performance 85+ | Desktop Performance 95+ | TTFB < 400ms | LCP < 2.5s]

Step 1: Implement Server-Side Page Caching (Immediate Impact: -2,500ms TTFB)
├── Option A (Recommended): Install and configure WP Rocket.
│   ├── Enable Page Caching (Cache mobile devices separately).
│   ├── Set Cache Lifespan to 10 hours.
│   └── Enable Gzip / Brotli compression.
└── Option B (Free Alternative): Configure WP Super Cache or LiteSpeed Cache (if on LiteSpeed/OpenLiteSpeed).

Step 2: Plugin De-Bloat & Redundancy Removal
├── Deactivate and delete MonsterInsights (retain Google Site Kit).
├── Deactivate and delete GoSMTP (standardize on one SMTP client).
├── Deactivate and delete WPForms (standardize on Contact Form 7).
└── Deactivate and delete Duplicator migration plugin.

Step 3: CSS & JavaScript Delivery Optimization
├── Enable Minification of HTML, CSS, and JavaScript.
├── Enable "Remove Unused CSS" (or Critical CSS generation).
├── Enable "Load JavaScript deferred" with jQuery exclusions.
└── Remove jQuery Migrate (`jquery-migrate.min.js`) via asset cleanup.

Step 4: WebP Image Conversion & Preloading
├── Install an image optimization engine (e.g. Imagify, Smush, or Converter for Media).
├── Bulk-convert existing JPEG and PNG uploads to WebP.
├── Assign `fetchpriority="high"` to the homepage hero LCP image element.
└── Rename raw filenames (e.g. rename ChatGPT-Image-Jul-31-2026-... to ready-mix-concrete-delivery-london.webp).

Step 5: Google Fonts Optimization
├── Consolidate font families: standardize on Inter (body) and Barlow Condensed (headings); remove unused Roboto and Poppins weights.
├── Host fonts locally to avoid third-party requests to fonts.googleapis.com.
└── Ensure `font-display: swap` is active on all font definitions.
```

---

## 7. Projected Performance After Remediation

| Metric | Current Measured (Mobile) | Projected Post-Fix (Mobile) | Google Status |
| :--- | :---: | :---: | :--- |
| **Performance Score** | **59 / 100** | **85 – 92 / 100** | **Pass** |
| **Server Response Time (TTFB)** | **3,070 ms** | **250 – 450 ms** | **Good** |
| **First Contentful Paint (FCP)** | **3.2 s** | **1.2 – 1.6 s** | **Good** |
| **Largest Contentful Paint (LCP)** | **11.8 s** | **2.1 – 2.4 s** | **Good (Passes CWV)** |
| **Speed Index** | **9.8 s** | **2.5 – 3.2 s** | **Good** |
| **Total Blocking Time (TBT)** | **160 ms** | **< 100 ms** | **Good** |
| **Cumulative Layout Shift (CLS)** | **0.000** | **0.000** | **Good** |
