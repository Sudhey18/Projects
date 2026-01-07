import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time

def is_valid_link(link, base_domain):
    # Only crawl links within the same domain and skip common binary file types
    return (
        base_domain in urlparse(link).netloc
        and not link.endswith(('.jpg', '.jpeg', '.png', '.pdf', '.gif', '.svg', '.zip', '.tar', '.gz', '.mp4', '.mp3'))
        and link.startswith('http')
    )

def crawl_website(base_url, max_pages=30):
    visited = set()
    to_visit = [base_url]
    base_domain = urlparse(base_url).netloc
    pages = []

    print(f"[Crawler] Starting crawl at {base_url} (max {max_pages} pages)")
    while to_visit and len(pages) < max_pages:
        url = to_visit.pop(0)
        if url in visited:
            continue
        try:
            print(f"[Crawler] Fetching: {url}")
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                print(f"[Crawler] Skipping {url} (status {response.status_code})")
                visited.add(url)
                continue
            soup = BeautifulSoup(response.text, 'html.parser')
            pages.append((url, soup))
            visited.add(url)

            # Find and queue new links
            for a_tag in soup.find_all("a", href=True):
                link = urljoin(url, a_tag["href"])
                if is_valid_link(link, base_domain) and link not in visited and link not in to_visit:
                    to_visit.append(link)
            time.sleep(0.5)  # Be polite to servers
        except Exception as e:
            print(f"[Crawler] Failed to fetch {url}: {e}")
            visited.add(url)
    print(f"[Crawler] Finished crawling {len(pages)} pages.")
    return pages
