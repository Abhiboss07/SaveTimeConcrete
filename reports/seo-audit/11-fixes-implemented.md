# Fix Implementation Status & Staged Fixes
**Website:** https://savetimeconcretemix.com/  
**Audit Phase:** Post-Discovery Audit Completed (Read-Only Mandate Enforced)  
**Date:** November 18, 2026  
**Auditor:** Senior Technical SEO Engineer & WordPress Infrastructure Specialist

---

## 1. Compliance with Audit Mandates

Per project rules and safe production practices:
1. **Zero Unauthorized Production Modifications:** In strict compliance with Rule 3 (*"Do not make changes during the initial audit"*) and Rule 10 (*"Never make production changes without authorization"*), **no changes were made to the live production server or WordPress database during this audit**.
2. **Read-Only Inspection:** All findings are based on non-invasive HTTP requests, headless browser crawls, REST API queries, and local Google Lighthouse emulation.
3. **Prepared & Staged Fixes:** To accelerate remediation once authorization and WordPress administrator credentials are provided, all necessary code snippets, JSON-LD schemas, redirection maps, and configuration rules have been authored, validated, and staged below.

---

## 2. Staged Fixes Ready for Immediate Deployment

The following technical assets are prepared for deployment immediately upon receiving WordPress Administrator and server access:

### Fix Asset 1: Dual-Depot LocalBusiness JSON-LD Schema
- **Target Location:** WordPress Child Theme `functions.php` OR Rank Math Schema Generator.
- **Code:**
```php
/**
 * Inject Production Multi-Location Schema for SaveTime Concrete
 */
add_action('wp_head', function() {
    if (is_front_page() || is_page(['contact-us', 'about-us', 'areas-we-cover'])) {
        ?>
        <script type="application/ld+json">
        {
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "Organization",
              "@id": "https://savetimeconcretemix.com/#organization",
              "name": "SaveTime Concrete",
              "url": "https://savetimeconcretemix.com/",
              "logo": "https://savetimeconcretemix.com/wp-content/uploads/2026/01/cropped-fav-icon-1-192x192.png",
              "email": "info@savetimeconcretemix.com",
              "telephone": "+443330521330",
              "sameAs": [
                "https://www.facebook.com/SaveTimeConcrete/",
                "https://x.com/savetimeconc",
                "https://www.instagram.com/savetimeconcretemix/"
              ]
            },
            {
              "@type": ["LocalBusiness", "ConcreteContractor"],
              "@id": "https://savetimeconcretemix.com/#depot-windsor",
              "name": "SaveTime Concrete - Windsor Depot",
              "parentOrganization": { "@id": "https://savetimeconcretemix.com/#organization" },
              "image": "https://savetimeconcretemix.com/wp-content/uploads/2026/01/cropped-fav-icon-1-192x192.png",
              "telephone": "+447377611717",
              "priceRange": "££",
              "address": {
                "@type": "PostalAddress",
                "streetAddress": "Mount Apollo Yard, Mount Hills",
                "addressLocality": "Windsor",
                "addressRegion": "Berkshire",
                "postalCode": "SL4 4RH",
                "addressCountry": "GB"
              },
              "geo": {
                "@type": "GeoCoordinates",
                "latitude": 51.4479546,
                "longitude": -0.6627172
              },
              "hasMap": "https://maps.app.goo.gl/jWYxrHsuk1ESXqkG7",
              "areaServed": ["Windsor", "Slough", "Maidenhead", "Ascot", "Bracknell", "Staines", "Egham", "West London", "Heathrow"],
              "openingHoursSpecification": [
                {
                  "@type": "OpeningHoursSpecification",
                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                  "opens": "06:00",
                  "closes": "18:00"
                }
              ]
            },
            {
              "@type": ["LocalBusiness", "ConcreteContractor"],
              "@id": "https://savetimeconcretemix.com/#depot-brentwood",
              "name": "SaveTime Concrete - Brentwood Depot",
              "parentOrganization": { "@id": "https://savetimeconcretemix.com/#organization" },
              "image": "https://savetimeconcretemix.com/wp-content/uploads/2026/01/cropped-fav-icon-1-192x192.png",
              "telephone": "+447917633338",
              "priceRange": "££",
              "address": {
                "@type": "PostalAddress",
                "streetAddress": "Grove Farm, Brooke Street",
                "addressLocality": "Brentwood",
                "addressRegion": "Essex",
                "postalCode": "CM14 5NG",
                "addressCountry": "GB"
              },
              "geo": {
                "@type": "GeoCoordinates",
                "latitude": 51.6090207,
                "longitude": 0.2600541
              },
              "hasMap": "https://maps.app.goo.gl/KgG6EWvyrXpFmCbP6",
              "areaServed": ["Brentwood", "Romford", "Billericay", "Basildon", "Chelmsford", "Dartford", "North Kent", "East London"],
              "openingHoursSpecification": [
                {
                  "@type": "OpeningHoursSpecification",
                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                  "opens": "06:00",
                  "closes": "18:00"
                }
              ]
            }
          ]
        }
        </script>
        <?php
    }
});
```

---

### Fix Asset 2: Nginx Fast Redirection & Protocol Normalization Map
- **Target Location:** Server Nginx Configuration (`/etc/nginx/sites-available/savetimeconcretemix.com`).
- **Code:**
```nginx
# 1. Enforce single-hop HTTPS non-www
server {
    listen 80;
    listen [::]:80;
    server_name www.savetimeconcretemix.com savetimeconcretemix.com;
    return 301 https://savetimeconcretemix.com$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name www.savetimeconcretemix.com;
    return 301 https://savetimeconcretemix.com$request_uri;
}

# 2. Redirect Map for Duplicate & Broken URLs
server {
    listen 443 ssl http2;
    server_name savetimeconcretemix.com;

    # Immediate 301 redirects for broken/staging pages
    rewrite ^/nd-home/?$ https://savetimeconcretemix.com/ permanent;
    rewrite ^/contact-us-2/?$ https://savetimeconcretemix.com/contact-us/ permanent;
    rewrite ^/t&c/?$ https://savetimeconcretemix.com/terms-and-conditions/ permanent;
    rewrite ^/choosing-the-right-concrete-pump-boom-pump-vs-line-pump-explained-2/?$ https://savetimeconcretemix.com/what-is-volumetric-concrete/ permanent;

    # Security Headers
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
}
```

---

### Fix Asset 3: WordPress Security Hardening (Disable User Enumeration)
- **Target Location:** `functions.php` or custom plugin.
- **Code:**
```php
/**
 * Block WP REST API user enumeration for unauthenticated visitors
 */
add_filter('rest_endpoints', function($endpoints) {
    if (!is_user_logged_in() && isset($endpoints['/wp/v2/users'])) {
        unset($endpoints['/wp/v2/users']);
    }
    return $endpoints;
});

/**
 * Remove WordPress Version Generator Meta Tag
 */
remove_action('wp_head', 'wp_generator');
```

---

## 3. Work Authorization Breakdown

| Fix Item | Complexity | Classification | Prerequisites |
| :--- | :---: | :--- | :--- |
| **Fix 14 Homepage Location Links** | Low | WP Admin / Elementor | WP Admin Credentials |
| **301 Redirect /nd-home/ & Trash Page** | Low | WP Admin / Rank Math | WP Admin Credentials |
| **301 Redirect /contact-us-2/** | Low | WP Admin / Rank Math | WP Admin Credentials |
| **Create /terms-and-conditions/ Page** | Low | WP Admin | Client Terms Text Approval |
| **Disable elementor-hf in XML Sitemap** | Low | WP Admin / Rank Math | WP Admin Credentials |
| **Deploy 18 Custom Titles & Descriptions** | Medium | WP Admin / Rank Math | Content Approval |
| **Deploy Multi-Location Local Schema** | Medium | WP Theme / functions.php | WP Admin / FTP Access |
| **Configure Server Page Caching (WP Rocket)** | Medium | WP Admin / Plugin | WP Admin Credentials |
| **Deactivate Redundant Plugins** | Low | WP Admin / Plugins | WP Admin Credentials |
| **Nginx Single-Hop 301 & Security Headers** | Medium | Server Infrastructure | SSH / Root Server Access |
| **WebP Conversion & Asset Optimization** | Medium | WP Admin / Plugins | WP Admin Credentials |
| **Create Dedicated Service Landing Pages** | High | Content & Design | Copywriting Approval |
