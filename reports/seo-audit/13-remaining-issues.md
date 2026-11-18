# Remaining Issues, Potential Risks & Access Prerequisites
**Website:** https://savetimeconcretemix.com/  
**Audit Stage:** Read-Only Technical Audit Complete  
**Date:** November 18, 2026  
**Auditor:** Senior Technical SEO Engineer & Website Auditor

---

## 1. Issue Status Classification Framework

To maintain absolute transparency and prevent speculation, all findings identified during this audit are formally segregated into three distinct categories:
1. **Confirmed Issues:** Empirically verified through HTTP response headers, crawl data, DOM inspection, schema validation, and local Google Lighthouse execution.
2. **Potential Issues:** Highly probable SEO risks suggested by codebase patterns, but requiring search engine dashboard or analytics verification.
3. **Not Tested / Access-Gated:** Areas that cannot be examined without private platform credentials (e.g., Google Search Console, Google Business Profile, Hosting cPanel/SSH).

---

## 2. Inventory of Confirmed Issues (18 Verified Items)

| Issue ID | Title | Verified Evidence | Severity |
| :--- | :--- | :--- | :---: |
| **TEC-01** | 14 Broken Location Links on Homepage | Clicks to `/areas/*` return HTTP 404 | **CRITICAL** |
| **TEC-02** | Live Duplicate Homepage (`/nd-home/`) | HTTP 200, self-referential canonical, in sitemap | **CRITICAL** |
| **TEC-03** | Broken Site-Wide Terms Link (`/t&c/`) | `curl -ILs https://savetimeconcretemix.com/t&c/` = 404 | **MEDIUM** |
| **TEC-04** | Elementor Template Parts in Sitemap Index | `elementor-hf-sitemap.xml` contains 2 x 301s | **HIGH** |
| **TEC-05** | HTTP www 2-Hop Redirect Chain | `http://www.` -> `https://www.` -> `https://` | **LOW** |
| **TEC-06** | Uppercase URLs Return 200 without 301 | `/ABOUT-US/` returns HTTP 200 | **LOW** |
| **ONP-01** | Blanket Title/Meta Description Duplication | Exactly identical metadata across 18 pages | **CRITICAL** |
| **ONP-02** | Double H1 Headings with `AWC-` Acronym | All 14 area pages contain two H1 tags | **HIGH** |
| **ONP-03** | Homepage H1 Spacing Syntax Defect | `"Concrete,Delivered"` and `"Londonand"` | **MEDIUM** |
| **LOC-01** | 94.4% Duplicate Text on Location Pages | Doorway page penalty risk across 14 towns | **HIGH** |
| **LOC-02** | Zero LocalBusiness Schema on Site | No LocalBusiness entities for Windsor or Brentwood | **CRITICAL** |
| **LOC-03** | Contaminated Schema (Localhost & 404 Logo) | `"http://localhost/wordpress"` & 404 logo URL | **HIGH** |
| **PERF-01** | Server TTFB Delay of 3,070 ms | Response header `cache-control: max-age=0` | **CRITICAL** |
| **PERF-02** | Mobile LCP Failure (11.8 Seconds) | Lighthouse v13.6.0 mobile measurement | **CRITICAL** |
| **PERF-03** | Unoptimized AI Image Filename & Format | `ChatGPT-Image-Jul-31-2026-05_06_14-AM.png` | **MEDIUM** |
| **WP-01** | Redundant & Conflicting Plugins | MonsterInsights + Site Kit; GoSMTP + WP Mail | **HIGH** |
| **WP-02** | WP REST API User Enumeration | `/wp-json/wp/v2/users` leaks `concrete-plus` | **MEDIUM** |
| **CONT-01**| Broken In-Page Service Anchors | `#ready-mix-concrete` etc. do not exist in DOM | **HIGH** |

---

## 3. Potential Issues (Requiring Dashboard Verification)

The following items are flagged as potential risks based on code patterns:

1. **Google Indexation Coverage Discrepancies:**
   - *Hypothesis:* Due to the self-referential canonical tag on `/nd-home/` and the 14 broken location links, Google may have indexed `/nd-home/` instead of `/`, or excluded several `/awc-*` pages under "Crawled - currently not indexed" or "Discovered - currently not indexed".
   - *Verification Required:* Inspect Google Search Console Index Coverage report.
2. **Double-Tracking in Google Analytics:**
   - *Hypothesis:* Because both `Google Site Kit` and `MonsterInsights` are active, pageviews and conversion events may be double-counted in Google Analytics 4 (GA4).
   - *Verification Required:* Inspect Google Tag Assistant / GA4 Real-Time DebugView.
3. **Google Business Profile (GBP) Disconnect:**
   - *Hypothesis:* The website's two physical batching depots (Windsor and Brentwood) may not be verified as distinct GBP profiles, or their primary category and website links may be inconsistent with the website URLs.
   - *Verification Required:* Direct inspection of Google Business Profile dashboard.
4. **Keyword Cannibalization between Blog & Service Pages:**
   - *Hypothesis:* Blog posts titled *"What Is Ready Mix Concrete?"* and *"What Is Volumetric Concrete?"* may be competing against the commercial service pages for high-intent search terms.
   - *Verification Required:* Google Search Console query-to-page performance mapping.

---

## 4. Not Tested / Out of Scope Without Client Access

In strict accordance with the rules of this audit, the following areas were NOT tested because they require private, authenticated access:

1. **Google Search Console Search Analytics:** Organic click volume, impressions, CTR, average ranking positions, and manual actions.
2. **Google Business Profile Backend:** Review response rates, suspension status, direct messaging, and local call analytics.
3. **Server MySQL Slow Query Log:** Query execution times, missing database indexes, and database table bloat.
4. **Hosting Environment & FastCGI Configuration:** Direct Nginx/Apache virtual host configurations, PHP-FPM worker pools, and memory limits.
5. **Private Conversion Tracking:** Lead form submission delivery rates and WhatsApp click conversion data.

---

## 5. Client Access Prerequisites for Phase 10 Remediation

To begin implementing the prioritized fixes outlined in `10-prioritized-fix-plan.md`, the following access credentials must be provided:

| System / Tool | Access Level Required | Fixes Enabled |
| :--- | :--- | :--- |
| **WordPress CMS** | Administrator Account | Fix homepage 404 links, 301 redirect `/nd-home/` and `/contact-us-2/`, deploy unique metadata, clean schema, remove elementor sitemap, install caching plugin. |
| **Hosting / Server** | SSH / Nginx / cPanel Access | Enforce single-hop 301 redirects, implement security headers (HSTS, CSP), configure server FastCGI microcaching. |
| **Google Search Console** | Full User / Owner Delegation | Request re-indexing of corrected pages, inspect index coverage errors, submit cleaned sitemap index. |
| **Google Business Profile** | Manager / Owner Access | Align NAP consistency, update primary categories, link to verified local landing pages. |
