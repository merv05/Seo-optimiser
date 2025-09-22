# seo_suggester.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def seo_suggestions(url):
    print(f"\n🔎 Analyzing {url} ...\n")

    try:
        response = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(response.text, "html.parser")
    except Exception as e:
        print("❌ Error fetching page:", e)
        return

    suggestions = []

    # --- Title ---
    if soup.title and soup.title.string.strip():
        if len(soup.title.string) < 30 or len(soup.title.string) > 65:
            suggestions.append("⚠️ Title length should be between 30–65 characters.")
    else:
        suggestions.append("❌ Missing <title> tag.")

    # --- Meta Description ---
    meta_desc = soup.find("meta", attrs={"name": "description"})
    if not meta_desc or not meta_desc.get("content"):
        suggestions.append("❌ Missing meta description.")
    elif len(meta_desc["content"]) < 50 or len(meta_desc["content"]) > 160:
        suggestions.append("⚠️ Meta description should be 50–160 characters.")

    # --- Headings ---
    h1_tags = soup.find_all("h1")
    if len(h1_tags) == 0:
        suggestions.append("❌ Missing H1 tag.")
    elif len(h1_tags) > 1:
        suggestions.append("⚠️ Multiple H1 tags found (should usually be 1).")

    # --- Images ALT ---
    imgs = soup.find_all("img")
    missing_alt = [img for img in imgs if not img.get("alt")]
    if missing_alt:
        suggestions.append(f"⚠️ {len(missing_alt)} images missing alt text.")

    # --- Links ---
    all_links = [a["href"] for a in soup.find_all("a", href=True)]
    broken_links = [link for link in all_links if link.startswith("http") and not is_link_ok(link)]
    if broken_links:
        suggestions.append(f"⚠️ {len(broken_links)} broken external links found.")

    # --- Canonical ---
    if not soup.find("link", rel="canonical"):
        suggestions.append("⚠️ Missing canonical link.")

    # --- Report ---
    if suggestions:
        print("📋 SEO Suggestions:")
        for s in suggestions:
            print(" -", s)
    else:
        print("✅ No major SEO issues found! Page looks good.")

def is_link_ok(link):
    """Check if link returns status 200"""
    try:
        res = requests.head(link, timeout=5)
        return res.status_code == 200
    except:
        return False

if __name__ == "__main__":
    test_url = input("Enter a website URL: ")
    seo_suggestions(test_url)
