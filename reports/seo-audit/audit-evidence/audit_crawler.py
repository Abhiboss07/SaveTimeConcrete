import urllib.request
import urllib.error
import urllib.parse
from bs4 import BeautifulSoup
import json
import time
import re
import xml.etree.ElementTree as ET

BASE_URL = "https://savetimeconcretemix.com"
DOMAIN = "savetimeconcretemix.com"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

headers = {'User-Agent': USER_AGENT}

def normalize_url(url):
    if not url:
        return None
    url = url.split('#')[0] # remove fragment
    if url.startswith('//'):
        url = 'https:' + url
    elif url.startswith('/'):
        url = urllib.parse.urljoin(BASE_URL, url)
    return url

# 1. Fetch XML sitemaps
sitemap_urls = set()
sitemap_sources = {}
sitemaps_to_check = [
    f"{BASE_URL}/sitemap_index.xml",
    f"{BASE_URL}/page-sitemap.xml",
    f"{BASE_URL}/post-sitemap.xml",
    f"{BASE_URL}/elementor-hf-sitemap.xml",
    f"{BASE_URL}/category-sitemap.xml"
]

print("Fetching XML sitemaps...")
for sm in sitemaps_to_check:
    try:
        req = urllib.request.Request(sm, headers=headers)
        resp = urllib.request.urlopen(req, timeout=10)
        content = resp.read().decode('utf-8', errors='ignore')
        root = ET.fromstring(content)
        ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        for loc in root.findall('.//ns:loc', ns):
            u = loc.text.strip()
            if u.endswith('.xml'):
                continue
            sitemap_urls.add(u)
            sitemap_sources.setdefault(u, []).append(sm)
        print(f"  Processed {sm} -> total sitemap URLs now: {len(sitemap_urls)}")
    except Exception as e:
        print(f"  Error fetching {sm}: {e}")

# 2. Fetch WP REST API URLs
rest_api_urls = set()
print("\nFetching WP REST API URLs...")
for endpoint in ['pages?per_page=100', 'posts?per_page=100', 'categories?per_page=100']:
    try:
        req = urllib.request.Request(f"{BASE_URL}/wp-json/wp/v2/{endpoint}", headers=headers)
        resp = urllib.request.urlopen(req, timeout=10)
        data = json.loads(resp.read().decode('utf-8'))
        for item in data:
            if 'link' in item:
                u = item['link']
                rest_api_urls.add(u)
        print(f"  Endpoint {endpoint} -> total REST API URLs now: {len(rest_api_urls)}")
    except Exception as e:
        print(f"  Error fetching {endpoint}: {e}")

# 3. Crawler starting at homepage
print("\nStarting recursive crawl from homepage...")
queue = [(f"{BASE_URL}/", 0)]
visited = set()
crawl_data = {}
all_discovered_links = [] # list of dicts: source, target, text, is_internal

class RedirectTracker(urllib.request.HTTPRedirectHandler):
    def __init__(self):
        self.chain = []
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append({'code': code, 'target': newurl})
        return super().redirect_request(req, fp, code, msg, headers, newurl)

while queue:
    current_url, depth = queue.pop(0)
    norm_url = normalize_url(current_url)
    if not norm_url or norm_url in visited:
        continue
    # only crawl internal html pages within domain
    parsed = urllib.parse.urlparse(norm_url)
    if parsed.netloc != DOMAIN:
        continue
    # skip wp-json, wp-admin, feed, assets
    if any(norm_url.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.gif', '.pdf', '.css', '.js', '.xml', '.svg', '.webp']):
        continue
    if '/wp-json/' in norm_url or '/wp-admin/' in norm_url or '/feed/' in norm_url:
        continue

    visited.add(norm_url)
    print(f"Crawling ({len(visited)}): {norm_url} (depth: {depth})")

    tracker = RedirectTracker()
    opener = urllib.request.build_opener(tracker)
    req = urllib.request.Request(norm_url, headers=headers)
    status_code = None
    final_url = norm_url
    error_msg = None
    html_content = ""
    headers_dict = {}

    try:
        resp = opener.open(req, timeout=10)
        status_code = resp.getcode()
        final_url = resp.geturl()
        headers_dict = dict(resp.headers)
        content_type = headers_dict.get('Content-Type', '')
        if 'text/html' in content_type:
            html_content = resp.read().decode('utf-8', errors='ignore')
    except urllib.error.HTTPError as e:
        status_code = e.code
        headers_dict = dict(e.headers)
        error_msg = str(e)
        if e.fp:
            try:
                html_content = e.fp.read().decode('utf-8', errors='ignore')
            except Exception:
                pass
    except Exception as e:
        status_code = 0
        error_msg = str(e)

    page_info = {
        'url': norm_url,
        'final_url': final_url,
        'status_code': status_code,
        'redirect_chain': tracker.chain,
        'depth': depth,
        'headers': {k: v for k, v in headers_dict.items() if k.lower() in ['content-type', 'cache-control', 'x-robots-tag', 'server', 'vary']},
        'error': error_msg,
        'in_sitemap': norm_url in sitemap_urls or final_url in sitemap_urls,
        'in_rest_api': norm_url in rest_api_urls or final_url in rest_api_urls,
    }

    if html_content and status_code == 200:
        soup = BeautifulSoup(html_content, 'html.parser')

        # Title
        title_el = soup.find('title')
        page_info['title'] = title_el.get_text(strip=True) if title_el else None
        page_info['title_length'] = len(page_info['title']) if page_info['title'] else 0

        # Meta description
        mdesc = soup.find('meta', attrs={'name': re.compile(r'^description$', re.I)})
        page_info['meta_description'] = mdesc['content'].strip() if mdesc and mdesc.get('content') else None
        page_info['meta_description_length'] = len(page_info['meta_description']) if page_info['meta_description'] else 0

        # Canonical
        canon = soup.find('link', attrs={'rel': 'canonical'})
        page_info['canonical'] = canon['href'].strip() if canon and canon.get('href') else None
        page_info['canonical_match'] = (page_info['canonical'] == final_url) if page_info['canonical'] else False

        # Robots
        mrobots = soup.find('meta', attrs={'name': re.compile(r'^robots$', re.I)})
        page_info['meta_robots'] = mrobots['content'].strip() if mrobots and mrobots.get('content') else None

        # OpenGraph
        og = {}
        for prop in ['title', 'description', 'url', 'image', 'type', 'site_name']:
            el = soup.find('meta', property=f"og:{prop}")
            if el and el.get('content'):
                og[prop] = el['content'].strip()
        page_info['open_graph'] = og

        # Twitter
        tw = {}
        for name in ['card', 'title', 'description', 'image']:
            el = soup.find('meta', attrs={'name': f"twitter:{name}"})
            if el and el.get('content'):
                tw[name] = el['content'].strip()
        page_info['twitter'] = tw

        # Headings
        h1s = [h.get_text(strip=True) for h in soup.find_all('h1')]
        page_info['h1'] = h1s
        page_info['h1_count'] = len(h1s)

        h2s = [h.get_text(strip=True) for h in soup.find_all('h2')]
        page_info['h2'] = h2s
        page_info['h2_count'] = len(h2s)

        h3s = [h.get_text(strip=True) for h in soup.find_all('h3')]
        page_info['h3_count'] = len(h3s)

        # Word count
        body = soup.find('body')
        if body:
            # remove scripts and styles
            for s in body(['script', 'style', 'nav', 'footer']):
                s.extract()
            body_text = body.get_text(separator=' ', strip=True)
            words = [w for w in body_text.split() if len(w) > 0]
            page_info['word_count'] = len(words)
        else:
            page_info['word_count'] = 0

        # Viewport
        vp = soup.find('meta', attrs={'name': 'viewport'})
        page_info['has_viewport'] = vp is not None

        # Schema JSON-LD
        schema_scripts = soup.find_all('script', attrs={'type': 'application/ld+json'})
        schemas = []
        for s in schema_scripts:
            try:
                js = json.loads(s.string)
                schemas.append(js)
            except Exception:
                pass
        page_info['schemas'] = schemas

        # Images
        imgs = soup.find_all('img')
        images_data = []
        missing_alt = 0
        empty_alt = 0
        for img in imgs:
            src = img.get('src') or img.get('data-src') or ''
            alt = img.get('alt')
            is_missing = (alt is None)
            is_empty = (alt == '')
            if is_missing:
                missing_alt += 1
            elif is_empty:
                empty_alt += 1
            images_data.append({
                'src': src,
                'alt': alt,
                'loading': img.get('loading'),
                'width': img.get('width'),
                'height': img.get('height')
            })
        page_info['images_total'] = len(imgs)
        page_info['images_missing_alt'] = missing_alt
        page_info['images_empty_alt'] = empty_alt
        page_info['images'] = images_data[:15] # sample first 15

        # Links extraction
        outbound_internal = set()
        outbound_external = set()
        for a in soup.find_all('a', href=True):
            raw_href = a['href'].strip()
            if not raw_href or raw_href.startswith(('javascript:', 'mailto:', 'tel:', '#')):
                continue
            target_url = normalize_url(raw_href)
            if not target_url:
                continue
            parsed_target = urllib.parse.urlparse(target_url)
            is_internal = (parsed_target.netloc == DOMAIN or parsed_target.netloc == '')
            link_text = a.get_text(strip=True)
            rel = a.get('rel', [])
            if isinstance(rel, list):
                rel = ' '.join(rel)

            all_discovered_links.append({
                'source': norm_url,
                'target': target_url,
                'text': link_text,
                'is_internal': is_internal,
                'rel': rel
            })

            if is_internal:
                outbound_internal.add(target_url)
                if target_url not in visited and not any(target_url == item[0] for item in queue):
                    queue.append((target_url, depth + 1))
            else:
                outbound_external.add(target_url)

        page_info['outbound_internal_count'] = len(outbound_internal)
        page_info['outbound_external_count'] = len(outbound_external)

    crawl_data[norm_url] = page_info

# Also crawl any URLs from sitemaps and rest API that were NOT visited!
unvisited_discovered = (sitemap_urls | rest_api_urls) - visited
print(f"\nDiscovered {len(unvisited_discovered)} unvisited URLs from sitemaps/REST API (potential orphan pages)...")
for orphan_candidate in unvisited_discovered:
    norm_url = normalize_url(orphan_candidate)
    if norm_url in visited:
        continue
    visited.add(norm_url)
    print(f"Auditing orphan candidate: {norm_url}")
    tracker = RedirectTracker()
    opener = urllib.request.build_opener(tracker)
    req = urllib.request.Request(norm_url, headers=headers)
    status_code = None
    final_url = norm_url
    error_msg = None
    html_content = ""
    headers_dict = {}
    try:
        resp = opener.open(req, timeout=10)
        status_code = resp.getcode()
        final_url = resp.geturl()
        headers_dict = dict(resp.headers)
        if 'text/html' in headers_dict.get('Content-Type', ''):
            html_content = resp.read().decode('utf-8', errors='ignore')
    except urllib.error.HTTPError as e:
        status_code = e.code
        headers_dict = dict(e.headers)
        error_msg = str(e)
        if e.fp:
            try:
                html_content = e.fp.read().decode('utf-8', errors='ignore')
            except Exception:
                pass
    except Exception as e:
        status_code = 0
        error_msg = str(e)

    page_info = {
        'url': norm_url,
        'final_url': final_url,
        'status_code': status_code,
        'redirect_chain': tracker.chain,
        'depth': 999, # unlinked in main crawl
        'headers': {k: v for k, v in headers_dict.items() if k.lower() in ['content-type', 'cache-control', 'x-robots-tag', 'server']},
        'error': error_msg,
        'in_sitemap': norm_url in sitemap_urls or final_url in sitemap_urls,
        'in_rest_api': norm_url in rest_api_urls or final_url in rest_api_urls,
        'is_orphan': True
    }
    if html_content and status_code == 200:
        soup = BeautifulSoup(html_content, 'html.parser')
        title_el = soup.find('title')
        page_info['title'] = title_el.get_text(strip=True) if title_el else None
        page_info['title_length'] = len(page_info['title']) if page_info['title'] else 0
        mdesc = soup.find('meta', attrs={'name': re.compile(r'^description$', re.I)})
        page_info['meta_description'] = mdesc['content'].strip() if mdesc and mdesc.get('content') else None
        page_info['meta_description_length'] = len(page_info['meta_description']) if page_info['meta_description'] else 0
        canon = soup.find('link', attrs={'rel': 'canonical'})
        page_info['canonical'] = canon['href'].strip() if canon and canon.get('href') else None
        page_info['canonical_match'] = (page_info['canonical'] == final_url) if page_info['canonical'] else False
        mrobots = soup.find('meta', attrs={'name': re.compile(r'^robots$', re.I)})
        page_info['meta_robots'] = mrobots['content'].strip() if mrobots and mrobots.get('content') else None
        h1s = [h.get_text(strip=True) for h in soup.find_all('h1')]
        page_info['h1'] = h1s
        page_info['h1_count'] = len(h1s)
        h2s = [h.get_text(strip=True) for h in soup.find_all('h2')]
        page_info['h2'] = h2s
        page_info['h2_count'] = len(h2s)
        body = soup.find('body')
        if body:
            for s in body(['script', 'style', 'nav', 'footer']):
                s.extract()
            body_text = body.get_text(separator=' ', strip=True)
            words = [w for w in body_text.split() if len(w) > 0]
            page_info['word_count'] = len(words)
        else:
            page_info['word_count'] = 0
        schema_scripts = soup.find_all('script', attrs={'type': 'application/ld+json'})
        schemas = []
        for s in schema_scripts:
            try:
                schemas.append(json.loads(s.string))
            except Exception:
                pass
        page_info['schemas'] = schemas
        imgs = soup.find_all('img')
        page_info['images_total'] = len(imgs)
        page_info['images_missing_alt'] = sum(1 for img in imgs if img.get('alt') is None)
        page_info['images_empty_alt'] = sum(1 for img in imgs if img.get('alt') == '')

    crawl_data[norm_url] = page_info

# Calculate inbound internal links count for each page
inbound_counts = {}
for link in all_discovered_links:
    if link['is_internal']:
        t = link['target']
        inbound_counts[t] = inbound_counts.get(t, 0) + 1

for u, p in crawl_data.items():
    p['inbound_internal_links_count'] = inbound_counts.get(u, 0) + inbound_counts.get(p.get('final_url'), 0)

output_path = "reports/seo-audit/audit-evidence/crawl_data.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump({
        'total_crawled': len(crawl_data),
        'sitemap_urls_count': len(sitemap_urls),
        'rest_api_urls_count': len(rest_api_urls),
        'pages': crawl_data,
        'discovered_links': all_discovered_links
    }, f, indent=2)

print(f"\nSUCCESS: Crawled {len(crawl_data)} pages, collected {len(all_discovered_links)} link references. Saved to {output_path}")
