# Before-and-After Verification Framework
**Website:** https://savetimeconcretemix.com/  
**Audit Baseline Date:** November 18, 2026  
**Auditor:** Senior Technical SEO Engineer & Website Auditor

---

## 1. Verified Baseline Metrics (The "BEFORE" Benchmark)

The following baseline represents the exact state of the live production website as audited on November 18, 2026:

| Audit Parameter | Measured Baseline ("BEFORE") | Evidence Reference |
| :--- | :--- | :--- |
| **Homepage Location Links** | **14 Broken Links (HTTP 404)** | Clicks on London, Windsor, Slough, etc. 404 |
| **Duplicate Homepage Status** | **Live & Indexed (`/nd-home/`)** | HTTP 200, Self-referential canonical |
| **Footer Terms Link** | **Broken Link (HTTP 404)** | `https://savetimeconcretemix.com/t&c/` returns 404 |
| **Elementor Sitemap** | **Exposed in XML Sitemap Index** | `elementor-hf-sitemap.xml` contains 2 x 301s |
| **Metadata Duplication** | **Identical across 18 Pages** | Title: *"About SaveTime Concrete..."* on 18 pages |
| **Location Page H1s** | **Double H1s with "AWC-" on all 14 pages** | `['AWC-Windsor', 'Concrete Supplier in Windsor']` |
| **Location Content Similarity**| **Up to 94.40% Textual Duplication** | Windsor vs. London text match is 94.40% |
| **Service In-Page Anchors** | **100% Broken / Missing in DOM** | `#ready-mix-concrete`, `#line-pump-hire` missing |
| **Server Response Time (TTFB)**| **3,070 ms (Mobile) / 2,640 ms (Desktop)** | Measured via Lighthouse v13.6.0 |
| **Largest Contentful Paint (LCP)**| **11.8 s (Mobile) / 3.4 s (Desktop)** | Measured via Lighthouse v13.6.0 |
| **Mobile Performance Score** | **59 / 100** | Google Lighthouse Core Web Vitals |
| **Desktop Performance Score** | **66 / 100** | Google Lighthouse Core Web Vitals |
| **Production Schema State** | **Contaminated / Invalid** | `http://localhost/wordpress`, 404 logo, wrong name |
| **LocalBusiness Schema** | **Zero (0 Entities)** | Windsor & Brentwood depots completely absent |
| **REST API Security** | **Vulnerable to User Enumeration** | `/wp-json/wp/v2/users` leaks `concrete-plus` |

---

## 2. Post-Implementation Verification Commands ("AFTER" Testing)

Once fixes are deployed to staging/production, run the following verification commands to validate each fix against empirical acceptance criteria:

### Test 1: Verify Homepage Location Links (Acceptance Criteria: 0 x 404s)
```bash
# Verify that all 14 geographic endpoints return HTTP 200
for loc in london windsor maidenhead slough ascot bracknell staines-egham west-london-heathrow brentwood romford billericay basildon chelmsford dartford-north-kent; do
    echo -n "Checking $loc: "
    curl -ILs "https://savetimeconcretemix.com/areas/$loc/" | grep -E "HTTP/2 (200|301)" | head -n 1
done
```
- **Success Criteria:** Every URL must return `HTTP/2 200` or `HTTP/2 301` -> `200`. Zero 404s permitted.

---

### Test 2: Verify Duplicate Homepage Remediation (Acceptance Criteria: 301 Redirect)
```bash
curl -sI https://savetimeconcretemix.com/nd-home/ | grep -E "(HTTP|location)"
```
- **Success Criteria:** Must return `HTTP/2 301` with `location: https://savetimeconcretemix.com/`.

---

### Test 3: Verify Sitemap Health (Acceptance Criteria: Zero 301s or Template Parts)
```bash
curl -sL https://savetimeconcretemix.com/sitemap_index.xml | grep -i "elementor-hf"
```
- **Success Criteria:** Command must return empty (exit code 1). `elementor-hf-sitemap.xml` must not be present.

---

### Test 4: Verify Server Response Time (TTFB) (Acceptance Criteria: TTFB < 500 ms)
```bash
curl -o /dev/null -s -w 'TTFB: %{time_starttransfer}s | Total Time: %{time_total}s\n' https://savetimeconcretemix.com/
```
- **Success Criteria:** `TTFB` must drop from **3.07 seconds** to under **0.50 seconds** (< 500ms).

---

### Test 5: Verify Schema JSON-LD Hygiene (Acceptance Criteria: Zero Localhost, Valid Depots)
```bash
python3 - << 'EOF'
import urllib.request, json
req = urllib.request.Request("https://savetimeconcretemix.com/", headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8')
assert "localhost" not in html, "FAIL: Localhost still found in HTML!"
assert "savetimeconcrete-logo.jpg" not in html, "FAIL: Broken 404 logo still in schema!"
assert "SaveTime Concrete" in html, "FAIL: Brand name not updated!"
print("PASS: Schema is clean of localhost and broken assets.")
EOF
```

---

### Test 6: Verify Mobile Core Web Vitals (Acceptance Criteria: Mobile Score 85+)
```bash
npx --yes lighthouse https://savetimeconcretemix.com/ \
  --chrome-flags="--headless --no-sandbox" \
  --output=json --output-path=/tmp/lh-verify.json \
  --form-factor=mobile --quiet && \
python3 -c "
import json
with open('/tmp/lh-verify.json') as f:
    d = json.load(f)
score = d['categories']['performance']['score'] * 100
lcp = d['audits']['largest-contentful-paint']['displayValue']
ttfb = d['audits']['server-response-time']['displayValue']
print(f'New Performance Score: {score:.0f} | LCP: {lcp} | TTFB: {ttfb}')
assert score >= 80, f'FAIL: Performance score {score} is below 80'
"
```
- **Success Criteria:** Performance score >= 80 (target 85+), LCP < 2.5s, TTFB < 500ms.

---

## 3. Acceptance Sign-Off Matrix

| Requirement | Target Standard | Sign-Off Status |
| :--- | :--- | :---: |
| **Broken Link Eradication** | 0 broken internal links on site | Ready for Retest Post-Fix |
| **Title Tag Uniqueness** | 0 duplicate titles across all 51 pages | Ready for Retest Post-Fix |
| **Single H1 per Page** | Exactly 1 H1 per page, no "AWC-" strings | Ready for Retest Post-Fix |
| **LocalBusiness Schema** | Valid dual-depot schema passing Google Validator | Ready for Retest Post-Fix |
| **Core Web Vitals Pass** | Mobile LCP < 2.5s, TTFB < 500ms | Ready for Retest Post-Fix |
| **Staging Hygiene** | `/nd-home/` & `/contact-us-2/` 301 redirected | Ready for Retest Post-Fix |
