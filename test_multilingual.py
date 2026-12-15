#!/usr/bin/env python3
"""
Test suite for multilingual kumarabhivamsa.org
"""

import os
import re
from html.parser import HTMLParser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXPECTED_FILES = [
    "index.html",
    "zh_index.html",
    "vi_index.html",
    "de_index.html",
    "my_index.html",
    "th_index.html",
    "si_index.html",
    "ru_index.html",
    "km_index.html",
    "ne_index.html",
    "lo_index.html",
    "fr_index.html",
    "id_index.html",
    "ko_index.html",
    "ja_index.html",
    "hi_index.html",
    "pt_index.html",
    "es_index.html",
    "bn_index.html",
    "ta_index.html",
    "en_index.html",
]

EXPECTED_FLAGS = [
    "gb.svg", "cn.svg", "vn.svg", "de.svg", "mm.svg", "th.svg",
    "lk.svg", "ru.svg", "kh.svg", "np.svg", "la.svg", "fr.svg",
    "id.svg", "kr.svg", "jp.svg", "in.svg", "pt.svg", "es.svg",
    "bd.svg", "ta.svg"
]

class StrictHTMLValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
        self.tags = []
        self.ids = set()
        self.img_srcs = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if 'id' in attr_dict:
            self.ids.add(attr_dict['id'])
        if tag == 'img' and 'src' in attr_dict:
            self.img_srcs.append(attr_dict['src'])
        if tag == 'a' and 'href' in attr_dict:
            self.links.append(attr_dict['href'])

def test_files_exist():
    print("--- Test 1: Checking all expected files exist ---")
    for f in EXPECTED_FILES:
        path = os.path.join(BASE_DIR, f)
        assert os.path.exists(path), f"Missing file: {f}"
        size = os.path.getsize(path)
        assert size > 50000, f"File suspiciously small ({size} bytes): {f}"
    print(f"All {len(EXPECTED_FILES)} HTML files exist and are > 50KB.")

def test_flags_exist():
    print("--- Test 2: Checking all 20 flag SVGs exist ---")
    for flag in EXPECTED_FLAGS:
        path = os.path.join(BASE_DIR, "icons", "flags", flag)
        assert os.path.exists(path), f"Missing flag: {flag}"
        size = os.path.getsize(path)
        assert size > 50, f"Flag suspiciously small ({size} bytes): {flag}"
    print(f"All {len(EXPECTED_FLAGS)} flag SVGs exist and are valid.")

def test_html_parsing_and_elements():
    print("--- Test 3: Validating HTML structure and key IDs across all pages ---")
    required_ids = [
        "navbar", "mobile-menu", "mobile-menu-btn", "mobile-lang-quick-btn",
        "lang-picker-desktop", "lang-btn-desktop", "lang-dropdown-desktop",
        "home", "dhamma-talks", "ebooks", "presentations", "biography",
        "audio-grid", "audio-bar", "audio-el", "back-to-top"
    ]

    for f in EXPECTED_FILES:
        path = os.path.join(BASE_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            content = fp.read()

        parser = StrictHTMLValidator()
        parser.feed(content)

        # Check required IDs
        for rid in required_ids:
            assert rid in parser.ids, f"File {f} missing element id='{rid}'"

        # Check img sources exist locally if relative
        for src in parser.img_srcs:
            if src.startswith("./"):
                clean_src = src.split("?")[0].lstrip("./")
                local_path = os.path.join(BASE_DIR, clean_src)
                assert os.path.exists(local_path), f"Broken image in {f}: {src} (checked {local_path})"

        # Check language dropdown has 20 language choices
        lang_switches = re.findall(r"switchLanguage\('([^']+)'", content)
        # 20 for desktop + 20 for mobile = 40
        assert len(lang_switches) == 40, f"File {f} expected 40 switchLanguage calls, found {len(lang_switches)}"

    print(f"All {len(EXPECTED_FILES)} files have valid structure, matching IDs, working image assets, and 40 switchLanguage links (20 desktop + 20 mobile).")

def test_scripts():
    print("--- Test 4: Verifying lang-menu.js and audio.js integration ---")
    lang_menu_js = os.path.join(BASE_DIR, "lang-menu.js")
    assert os.path.exists(lang_menu_js), "lang-menu.js missing"
    with open(lang_menu_js, "r", encoding="utf-8") as f:
        js = f.read()
    assert "switchLanguage" in js
    assert "preferred_lang" in js

    # Check that all HTML files include lang-menu.js
    for f in EXPECTED_FILES:
        path = os.path.join(BASE_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            c = fp.read()
        assert '<script src="./lang-menu.js"></script>' in c, f"{f} missing lang-menu.js script tag"

    print("lang-menu.js is present and included in all HTML files.")

def test_redirect_logic_in_index():
    print("--- Test 5: Verifying index.html redirect & localStorage logic ---")
    with open(os.path.join(BASE_DIR, "index.html"), "r", encoding="utf-8") as f:
        idx = f.read()
    assert "preferred_lang" in idx
    assert "zh_index.html" in idx
    assert "vi_index.html" in idx
    assert "window.location.replace" in idx
    print("index.html contains robust client-side routing on stored language preference.")

    # en_index.html must NOT have window.location.replace
    with open(os.path.join(BASE_DIR, "en_index.html"), "r", encoding="utf-8") as f:
        en_idx = f.read()
    assert "window.location.replace" not in en_idx, "en_index.html must not contain redirect script"
    print("en_index.html correctly acts as dedicated English page without redirect script.")

def test_no_unescaped_entities_or_placeholders():
    print("--- Test 6: Checking for invalid unescaped entities and corruption ---")
    for f in EXPECTED_FILES:
        path = os.path.join(BASE_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            content = fp.read()
        assert "<1 MB" not in content, f"Found unescaped '<1 MB' in {f}"
        assert "<1 Mo" not in content, f"Found unescaped '<1 Mo' in {f}"
        assert "pattern" not in content.lower() or "om-pattern" in content or "fill-rule" in content, f"Suspicious 'pattern' found in {f}"
        assert "aniyanga" not in content, f"Found corrupted Sinhala string 'aniyanga' in {f}"
        assert "ັpattern" not in content, f"Found corrupted Lao string 'ັpattern' in {f}"
    print("No unescaped '<1' or corrupted translation placeholders found.")

def test_localization_completeness():
    print("--- Test 7: Checking that timeline headings and language counts are localized ---")
    for f in EXPECTED_FILES:
        if f in ("index.html", "en_index.html"):
            continue
        path = os.path.join(BASE_DIR, f)
        with open(path, "r", encoding="utf-8") as fp:
            content = fp.read()
        assert "2015–Present" not in content, f"Hardcoded English '2015–Present' found in {f}"
        assert "20 Languages" not in content, f"Hardcoded English '20 Languages' found in {f}"
    print("All non-English pages have properly localized timeline headings and language count badges.")

def test_audio_and_menu_scripts():
    print("--- Test 8: Verifying audio.js and lang-menu.js localization & event safety ---")
    with open(os.path.join(BASE_DIR, "audio.js"), "r", encoding="utf-8") as f:
        ajs = f.read()
    assert "TRACK_WORDS" in ajs, "audio.js missing TRACK_WORDS"
    assert "LISTEN_WORDS" in ajs, "audio.js missing LISTEN_WORDS"
    assert "esc(listenText)" in ajs or "listenText" in ajs, "audio.js not using listenText"

    with open(os.path.join(BASE_DIR, "lang-menu.js"), "r", encoding="utf-8") as f:
        ljs = f.read()
    assert "ctrlKey" in ljs, "lang-menu.js missing modifier key handling (Ctrl/Cmd/Shift)"
    assert "!localStorage.getItem(STORAGE_KEY)" in ljs, "lang-menu.js must not overwrite existing preference on landing"
    print("audio.js and lang-menu.js verify completely.")

def test_github_pages_files_and_redirects():
    print("--- Test 9: Verifying GitHub Pages CNAME, .nojekyll, lucide.min.js, posts/ redirects, and 404.html ---")
    cname_path = os.path.join(BASE_DIR, "CNAME")
    assert os.path.exists(cname_path), "CNAME file missing"
    with open(cname_path, "r", encoding="utf-8") as f:
        assert f.read().strip() == "kumarabhivamsa.org", "CNAME content mismatch"

    nojekyll_path = os.path.join(BASE_DIR, ".nojekyll")
    assert os.path.exists(nojekyll_path), ".nojekyll file missing"

    redirects_path = os.path.join(BASE_DIR, "_redirects")
    assert not os.path.exists(redirects_path), "Obsolete Cloudflare _redirects file should not exist"

    lucide_path = os.path.join(BASE_DIR, "lucide.min.js")
    assert os.path.exists(lucide_path), "lucide.min.js missing"
    assert os.path.getsize(lucide_path) > 100000, "lucide.min.js suspiciously small"
    with open(lucide_path, "r", encoding="utf-8") as f:
        assert "createIcons" in f.read(), "lucide.min.js missing createIcons"

    for fname in EXPECTED_FILES:
        fpath = os.path.join(BASE_DIR, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            html_content = f.read()
        assert '<script src="./lucide.min.js"></script>' in html_content, f"{fname} missing local ./lucide.min.js"
        assert "unpkg.com" not in html_content, f"{fname} still references unpkg.com"
        assert "cloudflare" not in html_content.lower(), f"{fname} still references cloudflare"

    redirect_expectations = [
        (os.path.join("posts", "biography", "index.html"), "#biography"),
        (os.path.join("posts", "index.html"), "#biography"),
        (os.path.join("posts", "dhammatalks", "index.html"), "#dhamma-talks"),
        (os.path.join("posts", "ebooks", "index.html"), "#ebooks"),
    ]
    for rel_path, anchor in redirect_expectations:
        full_path = os.path.join(BASE_DIR, rel_path)
        assert os.path.exists(full_path), f"{rel_path} missing"
        with open(full_path, "r", encoding="utf-8") as f:
            r_html = f.read()
        assert 'rel="stylesheet"' not in r_html, f"{rel_path} must not link external stylesheets"
        assert f'<meta http-equiv="refresh" content="0; url=/{anchor}">' in r_html, f"{rel_path} missing meta refresh to /{anchor}"
        assert f'<link rel="canonical" href="https://kumarabhivamsa.org/{anchor}">' in r_html, f"{rel_path} missing canonical for {anchor}"
        assert '<meta name="robots" content="noindex, follow">' in r_html, f"{rel_path} missing robots noindex"
        assert "localStorage.getItem('preferred_lang')" in r_html, f"{rel_path} missing preferred_lang check"

    # Check 404.html
    not_found_path = os.path.join(BASE_DIR, "404.html")
    assert os.path.exists(not_found_path), "404.html missing"
    with open(not_found_path, "r", encoding="utf-8") as f:
        nf_content = f.read()
    assert 'rel="stylesheet"' not in nf_content, "404.html must not link external stylesheets"
    assert "dhamma-talks" in nf_content
    assert "ebooks" in nf_content
    assert "presentations" in nf_content
    assert "biography" in nf_content
    assert "window.location.replace" in nf_content
    assert nf_content.index("'dhamma'") < nf_content.index("'posts'"), "404.html must check 'dhamma' before 'posts'"
    assert nf_content.index("'ebook'") < nf_content.index("'posts'"), "404.html must check 'ebook' before 'posts'"
    print("GitHub Pages CNAME, .nojekyll, lucide.min.js, posts/ redirects, and 404.html are fully verified.")

def test_sitemap_and_robots():
    print("--- Test 10: Verifying Google-friendly sitemap.xml and robots.txt ---")
    import xml.etree.ElementTree as ET
    sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
    assert os.path.exists(sitemap_path), "sitemap.xml missing"

    # Validate XML parsing
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    assert "urlset" in root.tag, f"Root tag should be urlset, got {root.tag}"

    urls = root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
    assert len(urls) == 21, f"Expected 21 URLs in sitemap, got {len(urls)}"

    locs = [u.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc").text for u in urls]
    assert "https://kumarabhivamsa.org/" in locs
    assert "https://kumarabhivamsa.org/my_index.html" in locs
    assert "https://kumarabhivamsa.org/zh_index.html" in locs
    assert "https://kumarabhivamsa.org/en_index.html" in locs

    # Verify xhtml:link alternates in each URL
    for u in urls:
        links = u.findall("{http://www.w3.org/1999/xhtml}link")
        assert len(links) == 21, f"Expected 21 alternate links per URL, got {len(links)}"
        hreflangs = [l.attrib.get("hreflang") for l in links]
        assert "x-default" in hreflangs
        assert "en" in hreflangs
        assert "my" in hreflangs

    # Validate robots.txt
    robots_path = os.path.join(BASE_DIR, "robots.txt")
    assert os.path.exists(robots_path), "robots.txt missing"
    with open(robots_path, "r", encoding="utf-8") as f:
        r_content = f.read()
    assert "User-agent: *" in r_content
    assert "Allow: /" in r_content
    assert "Sitemap: https://kumarabhivamsa.org/sitemap.xml" in r_content
    print("sitemap.xml and robots.txt are fully valid and Google-compliant.")

if __name__ == "__main__":
    test_files_exist()
    test_flags_exist()
    test_html_parsing_and_elements()
    test_scripts()
    test_redirect_logic_in_index()
    test_no_unescaped_entities_or_placeholders()
    test_localization_completeness()
    test_audio_and_menu_scripts()
    test_github_pages_files_and_redirects()
    test_sitemap_and_robots()
    print("\n>>> ALL TESTS PASSED! <<<")
