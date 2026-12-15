#!/usr/bin/env python3
"""
Site Builder for kumarabhivamsa.org
Generates multilingual versions of the website for 20 languages.
"""

import os
import datetime
from translations_data_1 import LANG_1
from translations_data_2 import LANG_2
from translations_data_3 import LANG_3

ALL_TRANSLATIONS = {**LANG_1, **LANG_2, **LANG_3}

LANGUAGES = [
    # Top featured languages
    {"code": "en", "file": "index.html", "name": "English", "native": "English", "flag": "gb.svg"},
    {"code": "my", "file": "my_index.html", "name": "Myanmar", "native": "မြန်မာဘာသာ", "flag": "mm.svg"},
    {"code": "zh", "file": "zh_index.html", "name": "Chinese", "native": "中文 (简体)", "flag": "cn.svg"},
    {"code": "th", "file": "th_index.html", "name": "Thai", "native": "ไทย", "flag": "th.svg"},
    {"code": "vi", "file": "vi_index.html", "name": "Vietnamese", "native": "Tiếng Việt", "flag": "vn.svg"},
    # Remaining languages in alphabetical order
    {"code": "bn", "file": "bn_index.html", "name": "Bengali", "native": "বাংলা", "flag": "bd.svg"},
    {"code": "de", "file": "de_index.html", "name": "Deutsch", "native": "Deutsch", "flag": "de.svg"},
    {"code": "fr", "file": "fr_index.html", "name": "French", "native": "Français", "flag": "fr.svg"},
    {"code": "hi", "file": "hi_index.html", "name": "Hindi", "native": "हिन्दी", "flag": "in.svg"},
    {"code": "id", "file": "id_index.html", "name": "Indonesian", "native": "Bahasa Indonesia", "flag": "id.svg"},
    {"code": "ja", "file": "ja_index.html", "name": "Japanese", "native": "日本語", "flag": "jp.svg"},
    {"code": "km", "file": "km_index.html", "name": "Khmer Cambodia", "native": "ភាសាខ្មែរ", "flag": "kh.svg"},
    {"code": "ko", "file": "ko_index.html", "name": "Korean", "native": "한국어", "flag": "kr.svg"},
    {"code": "lo", "file": "lo_index.html", "name": "Lao", "native": "ພາສາລາວ", "flag": "la.svg"},
    {"code": "ne", "file": "ne_index.html", "name": "Nepali", "native": "नेपाली", "flag": "np.svg"},
    {"code": "pt", "file": "pt_index.html", "name": "Portuguese", "native": "Português", "flag": "pt.svg"},
    {"code": "ru", "file": "ru_index.html", "name": "Russian", "native": "Русский", "flag": "ru.svg"},
    {"code": "si", "file": "si_index.html", "name": "Sinhala", "native": "සිංဟလ", "flag": "lk.svg"},
    {"code": "es", "file": "es_index.html", "name": "Spanish", "native": "Español", "flag": "es.svg"},
    {"code": "ta", "file": "ta_index.html", "name": "Tamil", "native": "தமிழ்", "flag": "ta.svg"},
]
LANG_MAP = {l["code"]: l for l in LANGUAGES}

FONT_CONFIGS = {
    "my": {
        "google_family": "family=Noto+Sans+Myanmar:wght@300;400;500;600;700&family=Noto+Serif+Myanmar:wght@400;600;700",
        "body_font": "'Noto Sans Myanmar', -apple-system, sans-serif",
        "heading_font": "'Noto Serif Myanmar', 'Noto Sans Myanmar', serif",
        "line_height": "1.8",
        "heading_line_height": "1.35",
        "hero_line_height": "1.7",
    },
    "th": {
        "google_family": "family=Sarabun:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&family=Noto+Serif+Thai:wght@400;600;700",
        "body_font": "'Sarabun', 'Noto Sans Thai', sans-serif",
        "heading_font": "'Noto Serif Thai', 'Sarabun', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "si": {
        "google_family": "family=Noto+Sans+Sinhala:wght@300;400;500;600;700&family=Noto+Serif+Sinhala:wght@400;600;700",
        "body_font": "'Noto Sans Sinhala', sans-serif",
        "heading_font": "'Noto Serif Sinhala', 'Noto Sans Sinhala', serif",
        "line_height": "1.8",
        "heading_line_height": "1.35",
    },
    "km": {
        "google_family": "family=Noto+Sans+Khmer:wght@300;400;500;600;700&family=Noto+Serif+Khmer:wght@400;600;700",
        "body_font": "'Noto Sans Khmer', sans-serif",
        "heading_font": "'Noto Serif Khmer', 'Noto Sans Khmer', serif",
        "line_height": "1.8",
        "heading_line_height": "1.35",
    },
    "lo": {
        "google_family": "family=Noto+Sans+Lao:wght@300;400;500;600;700&family=Noto+Serif+Lao:wght@400;600;700",
        "body_font": "'Noto Sans Lao', sans-serif",
        "heading_font": "'Noto Serif Lao', 'Noto Sans Lao', serif",
        "line_height": "1.8",
        "heading_line_height": "1.35",
    },
    "hi": {
        "google_family": "family=Noto+Sans+Devanagari:wght@300;400;500;600;700&family=Noto+Serif+Devanagari:wght@400;600;700",
        "body_font": "'Noto Sans Devanagari', sans-serif",
        "heading_font": "'Noto Serif Devanagari', 'Noto Sans Devanagari', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "ne": {
        "google_family": "family=Noto+Sans+Devanagari:wght@300;400;500;600;700&family=Noto+Serif+Devanagari:wght@400;600;700",
        "body_font": "'Noto Sans Devanagari', sans-serif",
        "heading_font": "'Noto Serif Devanagari', 'Noto Sans Devanagari', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "bn": {
        "google_family": "family=Noto+Sans+Bengali:wght@300;400;500;600;700&family=Noto+Serif+Bengali:wght@400;600;700",
        "body_font": "'Noto Sans Bengali', sans-serif",
        "heading_font": "'Noto Serif Bengali', 'Noto Sans Bengali', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "ta": {
        "google_family": "family=Noto+Sans+Tamil:wght@300;400;500;600;700&family=Noto+Serif+Tamil:wght@400;600;700",
        "body_font": "'Noto Sans Tamil', sans-serif",
        "heading_font": "'Noto Serif Tamil', 'Noto Sans Tamil', serif",
        "line_height": "1.8",
        "heading_line_height": "1.35",
    },
    "zh": {
        "google_family": "family=Noto+Sans+SC:wght@300;400;500;600;700&family=Noto+Serif+SC:wght@400;600;700",
        "body_font": "'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif",
        "heading_font": "'Noto Serif SC', 'Noto Sans SC', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "ja": {
        "google_family": "family=Noto+Sans+JP:wght@300;400;500;600;700&family=Noto+Serif+JP:wght@400;600;700",
        "body_font": "'Noto Sans JP', 'Hiragino Sans', 'Meiryo', sans-serif",
        "heading_font": "'Noto Serif JP', 'Noto Sans JP', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
    "ko": {
        "google_family": "family=Noto+Sans+KR:wght@300;400;500;600;700&family=Noto+Serif+KR:wght@400;600;700",
        "body_font": "'Noto Sans KR', 'Malgun Gothic', sans-serif",
        "heading_font": "'Noto Serif KR', 'Noto Sans KR', serif",
        "line_height": "1.75",
        "heading_line_height": "1.35",
    },
}

DEFAULT_FONT = {
    "google_family": "",
    "body_font": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
    "heading_font": "'Crimson Pro', Georgia, serif",
    "line_height": "1.65",
    "heading_line_height": "1.25",
    "hero_line_height": "1.25",
}


def render_page(lang_code, is_root=False):
    t = ALL_TRANSLATIONS[lang_code]
    cur = LANG_MAP[lang_code]

    font_cfg = FONT_CONFIGS.get(lang_code, DEFAULT_FONT)
    google_fonts_extra = f"&{font_cfg['google_family']}" if font_cfg.get('google_family') else ""
    fonts_url = f"https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,300;0,400;0,500;0,600;1,300&family=Inter:wght@300;400;500;600{google_fonts_extra}&display=swap"
    font_link_html = f'<link href="{fonts_url}" rel="stylesheet">'

    if lang_code == "my":
        vid_1 = "EcWFp0VE2us"
        vid_2 = "KcvzWqiD7m4"
        vid_3 = "XaNaDGlaQlQ"
        vid_4 = "lyTctLHNOjk"
    else:
        vid_1 = "so0TnGm6Kdc"
        vid_2 = "dHuYtz0zLUQ"
        vid_3 = "OnsG1BBsE-Q"
        vid_4 = "ei_DSTDvOiw"

    # Pre-render hreflang tags
    hreflangs = []
    for l in LANGUAGES:
        hreflangs.append(f'    <link rel="alternate" hreflang="{l["code"]}" href="https://kumarabhivamsa.org/{l["file"]}">' )
    hreflangs.append('    <link rel="alternate" hreflang="x-default" href="https://kumarabhivamsa.org/index.html">')
    hreflang_html = "\n".join(hreflangs)

    # Pre-render desktop language dropdown items
    desktop_items = []
    for l in LANGUAGES:
        is_active = (l["code"] == lang_code)
        active_class = "text-saffron-300 bg-saffron-500/20 font-semibold" if is_active else "text-white/90 hover:bg-white/10 hover:text-white"
        check_icon = '<i data-lucide="check" class="w-4 h-4 text-saffron-400"></i>' if is_active else ''
        target_url = f"{l['file']}?lang=en" if l["code"] == "en" else l["file"]
        desktop_items.append(f'''            <a href="{target_url}" onclick="switchLanguage('{l["code"]}', '{target_url}', event)" class="flex items-center justify-between px-3.5 py-2 text-xs {active_class} transition-colors group">
                <span class="flex items-center space-x-2.5">
                    <img src="./icons/flags/{l["flag"]}" alt="" class="w-4 h-3 object-cover rounded-xs shadow-xs">
                    <span>{l["native"]}</span>
                    <span class="text-[10px] text-white/50 group-hover:text-white/70">({l["name"]})</span>
                </span>
                {check_icon}
            </a>''')
    desktop_items_html = "\n".join(desktop_items)

    # Pre-render mobile language items
    mobile_items = []
    for l in LANGUAGES:
        is_active = (l["code"] == lang_code)
        active_class = "bg-saffron-600/30 border border-saffron-500/50 text-saffron-300 font-medium" if is_active else "bg-white/5 hover:bg-white/10 text-white/80"
        target_url = f"{l['file']}?lang=en" if l["code"] == "en" else l["file"]
        mobile_items.append(f'''            <a href="{target_url}" onclick="switchLanguage('{l["code"]}', '{target_url}', event)" class="flex items-center space-x-2 px-2.5 py-2 rounded-lg {active_class} text-xs transition-colors">
                <img src="./icons/flags/{l["flag"]}" alt="" class="w-4 h-3 object-cover rounded-xs flex-shrink-0 shadow-xs">
                <span class="truncate">{l["native"]}</span>
            </a>''')
    mobile_items_html = "\n".join(mobile_items)

    # Redirect script only for root index.html
    redirect_script = ""
    if is_root:
        redirect_script = """    <script>
        (function () {
            try {
                var params = new URLSearchParams(window.location.search);
                if (params.get('lang') === 'en' || params.get('noredirect') === '1') {
                    localStorage.setItem('preferred_lang', 'en');
                    return;
                }
                var savedLang = localStorage.getItem('preferred_lang');
                var routes = {
                    'zh': 'zh_index.html',
                    'vi': 'vi_index.html',
                    'de': 'de_index.html',
                    'my': 'my_index.html',
                    'th': 'th_index.html',
                    'si': 'si_index.html',
                    'ru': 'ru_index.html',
                    'km': 'km_index.html',
                    'ne': 'ne_index.html',
                    'lo': 'lo_index.html',
                    'fr': 'fr_index.html',
                    'id': 'id_index.html',
                    'ko': 'ko_index.html',
                    'ja': 'ja_index.html',
                    'hi': 'hi_index.html',
                    'pt': 'pt_index.html',
                    'es': 'es_index.html',
                    'bn': 'bn_index.html',
                    'ta': 'ta_index.html'
                };
                if (savedLang && routes[savedLang]) {
                    if (!document.referrer || document.referrer.indexOf(routes[savedLang]) === -1) {
                        var target = routes[savedLang] + (window.location.search || '') + (window.location.hash || '');
                        window.location.replace(target);
                    }
                }
            } catch (e) {}
        })();
    </script>"""

    # Format center with line breaks
    sayadaw_center_html = t['sayadaw_center'].replace('\n', '<br>')

    html = f'''<!DOCTYPE html>
<html lang="{lang_code}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#513229">
    <title>{t["page_title"]}</title>
    <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>☸️</text></svg>">
    <meta name="description" content="{t["meta_desc"]}">
{hreflang_html}
{redirect_script}
    <link href="./style.css" rel="stylesheet">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    {font_link_html}
    <style>
        body {{
            font-family: {font_cfg["body_font"]};
            line-height: {font_cfg["line_height"]};
        }}
        h1, h2, h3, h4, h5, h6 {{
            font-family: {font_cfg["heading_font"]};
            line-height: {font_cfg["heading_line_height"]};
        }}
        .hero-title {{
            line-height: {font_cfg.get("hero_line_height", "1.25")} !important;
        }}
        #lang-dropdown-desktop, #mobile-lang-section {{
            font-family: 'Inter', 'Noto Sans Myanmar', 'Sarabun', 'Noto Sans Sinhala', 'Noto Sans Khmer', 'Noto Sans Lao', 'Noto Sans Devanagari', 'Noto Sans Bengali', 'Noto Sans Tamil', 'Noto Sans SC', 'Noto Sans JP', 'Noto Sans KR', sans-serif !important;
        }}
        html {{ scroll-behavior: smooth; }}
        .no-scrollbar::-webkit-scrollbar {{ display: none; }}
        .no-scrollbar {{ -ms-overflow-style: none; scrollbar-width: none; }}

        .hero-gradient {{
            background: linear-gradient(135deg, rgba(114, 72, 46, 0.9) 0%, rgba(42, 28, 20, 0.8) 50%, rgba(0, 0, 0, 0.9) 100%);
        }}

        .om-pattern {{
            background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23E8922A' fill-opacity='0.04'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
        }}

        @keyframes float {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-10px); }}
        }}
        .float-animation {{ animation: float 6s ease-in-out infinite; }}

        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(30px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .animate-fade-in-up {{
            opacity: 0;
            animation: fadeInUp 0.8s ease-out forwards;
        }}
        .delay-100 {{ animation-delay: 0.1s; }}
        .delay-200 {{ animation-delay: 0.2s; }}
        .delay-400 {{ animation-delay: 0.4s; }}

        @keyframes spin-slow {{
            from {{ transform: rotate(0deg); }}
            to {{ transform: rotate(360deg); }}
        }}
        .spin-slow {{ animation: spin-slow 30s linear infinite; }}

        .mandala-bg {{
            opacity: 0.05;
        }}

        .nav-link {{
            position: relative;
        }}
        .nav-link::after {{
            content: '';
            position: absolute;
            bottom: -2px;
            left: 0;
            width: 0;
            height: 2px;
            background: #C9701A;
            transition: width 0.3s ease;
        }}
        .nav-link:hover::after {{
            width: 100%;
        }}

        section[id] {{ scroll-margin-top: 72px; }}
        @media (min-width: 768px) {{ section[id] {{ scroll-margin-top: 88px; }} }}

        .video-wrapper {{
            position: relative;
            padding-bottom: 56.25%;
            height: 0;
            overflow: hidden;
            background: #1c100b;
        }}
        .video-wrapper iframe {{
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            border: 0;
        }}
        .yt-facade {{ padding-bottom: 56.25%; }}
        .yt-facade-btn {{
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            padding: 0;
            border: 0;
            background: #1c100b;
            cursor: pointer;
            display: block;
        }}
        .yt-facade-btn img {{
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            object-fit: cover;
        }}
        .yt-facade-play {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 68px;
            height: 48px;
            background: rgba(0, 0, 0, 0.75);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            transition: background 0.2s ease, transform 0.2s ease;
        }}
        .yt-facade-btn:hover .yt-facade-play,
        .yt-facade-btn:focus-visible .yt-facade-play {{
            background: #f00;
            transform: translate(-50%, -50%) scale(1.06);
        }}
        .yt-facade-btn:focus-visible {{ outline: 2px solid #C9701A; outline-offset: -2px; }}

        .audio-tracklist {{ scrollbar-width: thin; scrollbar-color: rgba(232, 146, 42, 0.35) transparent; }}
        .audio-tracklist::-webkit-scrollbar {{ width: 6px; }}
        .audio-tracklist::-webkit-scrollbar-thumb {{ background: rgba(232, 146, 42, 0.35); border-radius: 3px; }}
        .audio-tracklist::-webkit-scrollbar-track {{ background: transparent; }}

        .audio-eq {{ display: flex; align-items: flex-end; gap: 2px; width: 14px; height: 12px; }}
        .audio-eq span {{ width: 3px; height: 4px; border-radius: 1px; background: #C9701A; animation: eq-bounce 1s ease-in-out infinite; }}
        .audio-eq span:nth-child(2) {{ animation-delay: 0.2s; }}
        .audio-eq span:nth-child(3) {{ animation-delay: 0.4s; }}
        .audio-eq.paused span {{ animation-play-state: paused; }}
        @keyframes eq-bounce {{
            0%, 100% {{ height: 4px; }}
            50% {{ height: 12px; }}
        }}

        /* Language Dropdown & Button Backgrounds */
        #lang-dropdown-desktop {{
            background-color: #2b1711 !important;
            border-color: rgba(232, 146, 42, 0.35) !important;
            box-shadow: 0 20px 45px -10px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(232, 146, 42, 0.25) !important;
        }}
        #lang-btn-desktop, #mobile-lang-quick-btn {{
            background-color: #3b2219 !important;
            border-color: rgba(232, 146, 42, 0.4) !important;
            color: #ffffff !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3) !important;
        }}
        #lang-btn-desktop:hover, #mobile-lang-quick-btn:hover {{
            background-color: #4c2c20 !important;
            border-color: rgba(232, 146, 42, 0.65) !important;
        }}
    </style>
</head>
<body class="bg-temple-900 text-gray-800">

    <!-- Navigation -->
    <nav id="navbar" class="fixed top-0 left-0 right-0 z-50 transition-all duration-300 bg-temple-900/95 backdrop-blur-md shadow-lg md:bg-transparent md:shadow-none md:backdrop-blur-none">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-16 md:h-20">
                <!-- Logo -->
                <a href="#home" class="flex items-center space-x-2 group">
                    <svg class="text-saffron-500 group-hover:text-saffron-400 transition-colors" viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
                        <circle cx="20" cy="20" r="18" fill="none" stroke="currentColor" stroke-width="1.5"/>
                        <circle cx="20" cy="20" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/>
                        <line x1="20" y1="2" x2="20" y2="15" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="20" y1="25" x2="20" y2="38" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="2" y1="20" x2="15" y2="20" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="25" y1="20" x2="38" y2="20" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="7.27" y1="7.27" x2="16.46" y2="16.46" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="23.54" y1="23.54" x2="32.73" y2="32.73" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="32.73" y1="7.27" x2="23.54" y2="16.46" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="16.46" y1="23.54" x2="7.27" y2="32.73" stroke="currentColor" stroke-width="1.2"/>
                    </svg>
                    <span class="font-serif text-xl font-medium text-white nav-brand-text transition-colors">Kumārābhivaṃsa</span>
                </a>

                <!-- Desktop Nav -->
                <div class="hidden md:flex items-center space-x-6 lg:space-x-8">
                    <a href="#dhamma-talks" class="nav-link text-sm font-medium text-white/90 hover:text-white transition-colors">{t["nav_talks"]}</a>
                    <a href="#ebooks" class="nav-link text-sm font-medium text-white/90 hover:text-white transition-colors">{t["nav_ebooks"]}</a>
                    <a href="#presentations" class="nav-link text-sm font-medium text-white/90 hover:text-white transition-colors">{t["nav_presentations"]}</a>
                    <a href="#biography" class="nav-link text-sm font-medium text-white/90 hover:text-white transition-colors">{t["nav_bio"]}</a>

                    <!-- Desktop Language Selector Dropdown -->
                    <div class="relative" id="lang-picker-desktop">
                        <button type="button" id="lang-btn-desktop" aria-expanded="false" aria-haspopup="true" class="flex items-center space-x-2 px-3 py-1.5 rounded-full bg-[#3b2219] hover:bg-[#4c2c20] text-white text-xs font-medium border border-saffron-500/40 shadow-md backdrop-blur-sm transition-all focus:outline-none focus:ring-2 focus:ring-saffron-400" aria-label="{t["select_lang"]}">
                            <img src="./icons/flags/{cur["flag"]}" alt="" class="w-4 h-3 object-cover rounded-xs border border-white/20 shadow-xs">
                            <span class="font-medium tracking-wide">{cur["native"]}</span>
                            <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-white/70 transition-transform duration-200"></i>
                        </button>
                        <div id="lang-dropdown-desktop" class="hidden absolute right-0 mt-2 w-64 max-h-[75vh] overflow-y-auto bg-[#2b1711] border border-saffron-500/35 rounded-2xl shadow-2xl py-2 z-50 audio-tracklist" style="background-color: #2b1711 !important;">
                            <div class="py-1">
{desktop_items_html}
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Mobile menu buttons -->
                <div class="flex items-center space-x-2 md:hidden">
                    <!-- Quick Language button on mobile navbar -->
                    <button type="button" id="mobile-lang-quick-btn" class="flex items-center space-x-1.5 px-2.5 py-1 rounded-full bg-[#3b2219] hover:bg-[#4c2c20] text-white text-xs border border-saffron-500/40 shadow-sm" aria-label="{t["select_lang"]}">
                        <img src="./icons/flags/{cur["flag"]}" alt="" class="w-4 h-3 object-cover rounded-xs shadow-xs">
                        <span class="text-[11px] font-semibold uppercase">{cur["code"]}</span>
                    </button>
                    <!-- Mobile Hamburger button -->
                    <button id="mobile-menu-btn" class="text-white p-2" aria-label="Open menu">
                        <i data-lucide="menu" class="w-6 h-6"></i>
                    </button>
                </div>
            </div>
        </div>

        <!-- Mobile Nav -->
        <div id="mobile-menu" class="hidden md:hidden bg-temple-900/95 backdrop-blur-md border-t border-white/10">
            <div class="px-4 py-4 space-y-3">
                <a href="#dhamma-talks" class="block text-white/90 hover:text-white py-2 text-sm font-medium mobile-nav-link">{t["nav_talks"]}</a>
                <a href="#ebooks" class="block text-white/90 hover:text-white py-2 text-sm font-medium mobile-nav-link">{t["nav_ebooks"]}</a>
                <a href="#presentations" class="block text-white/90 hover:text-white py-2 text-sm font-medium mobile-nav-link">{t["nav_presentations"]}</a>
                <a href="#biography" class="block text-white/90 hover:text-white py-2 text-sm font-medium mobile-nav-link">{t["nav_bio"]}</a>
            </div>
            <!-- Mobile Language Selector Section -->
            <div id="mobile-lang-section" class="px-4 pb-4 pt-3 border-t border-white/10">
                <div class="flex items-center justify-between mb-2">
                    <span class="text-xs font-semibold tracking-wider uppercase text-saffron-400">{t["select_lang"]}</span>
                    <span class="text-[10px] text-white/50">{t["lang_count_label"]}</span>
                </div>
                <div class="grid grid-cols-2 gap-1.5 max-h-56 overflow-y-auto pr-1 audio-tracklist">
{mobile_items_html}
                </div>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section id="home" class="relative h-screen min-h-[600px] flex items-center justify-center overflow-hidden bg-temple-900">
        <div class="hero-gradient absolute inset-0"></div>

        <!-- Decorative Mandala / Dhamma Wheel -->
        <div class="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] md:w-[800px] md:h-[800px] mandala-bg spin-slow pointer-events-none">
            <svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" fill="#C9701A">
                <circle cx="100" cy="100" r="95" fill="none" stroke="#C9701A" stroke-width="0.5"/>
                <circle cx="100" cy="100" r="75" fill="none" stroke="#C9701A" stroke-width="0.5"/>
                <circle cx="100" cy="100" r="55" fill="none" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="100" y1="5" x2="100" y2="195" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="5" y1="100" x2="195" y2="100" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="32.8" y1="32.8" x2="167.2" y2="167.2" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="32.8" y1="167.2" x2="167.2" y2="32.8" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="13.4" y1="63.4" x2="186.6" y2="136.6" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="63.4" y1="13.4" x2="136.6" y2="186.6" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="13.4" y1="136.6" x2="186.6" y2="63.4" stroke="#C9701A" stroke-width="0.5"/>
                <line x1="136.6" y1="13.4" x2="63.4" y2="186.6" stroke="#C9701A" stroke-width="0.5"/>
            </svg>
        </div>

        <div class="relative z-10 text-center px-4 sm:px-6 max-w-4xl mx-auto">
            <div class="animate-fade-in-up">
                <p class="text-saffron-300 text-sm md:text-base font-medium tracking-widest uppercase mb-4">{t["hero_sub"]}</p>
            </div>
            <h1 class="hero-title animate-fade-in-up delay-100 text-4xl md:text-6xl lg:text-7xl font-serif font-medium text-white tracking-tight">
                {t["hero_title_1"]}<br>
                <span class="text-saffron-300">{t["hero_title_2"]}</span>
            </h1>
            <p class="animate-fade-in-up delay-200 mt-6 md:mt-8 text-base md:text-lg text-white/80 max-w-2xl mx-auto leading-relaxed font-light">
                {t["hero_desc"]}
            </p>
            <div class="animate-fade-in-up delay-400 mt-8 md:mt-10 flex flex-col sm:flex-row items-center justify-center gap-4">
                <a href="#dhamma-talks" class="bg-saffron-600 hover:bg-saffron-700 text-white px-8 py-3.5 rounded-full font-medium shadow-lg hover:shadow-xl transition-all flex items-center space-x-2">
                    <span>{t["hero_btn_talks"]}</span>
                    <i data-lucide="play-circle" class="w-5 h-5"></i>
                </a>
                <a href="#ebooks" class="border border-white/30 hover:border-white/60 text-white px-8 py-3.5 rounded-full font-medium transition-all hover:bg-white/10">
                    {t["hero_btn_ebooks"]}
                </a>
            </div>
        </div>

        <!-- Scroll indicator -->
        <div class="absolute bottom-8 left-1/2 -translate-x-1/2 animate-bounce">
            <i data-lucide="chevron-down" class="w-6 h-6 text-white/60"></i>
        </div>
    </section>

    <!-- Quote Section -->
    <section class="py-16 md:py-20 bg-saffron-50 om-pattern">
        <div class="max-w-4xl mx-auto px-4 sm:px-6 text-center">
            <div class="inline-block mb-4">
                <i data-lucide="quote" class="w-10 h-10 text-saffron-300"></i>
            </div>
            <blockquote class="font-serif text-2xl md:text-3xl font-light text-temple-800 italic leading-relaxed">
                "{t["quote_pali"]}"<br>
                <span class="text-xl md:text-2xl mt-2 block text-temple-600">{t["quote_trans"]}</span>
            </blockquote>
            <p class="mt-6 text-saffron-600 font-medium">{t["quote_ref"]}</p>
        </div>
    </section>

    <!-- Dhamma Talks Section -->
    <section id="dhamma-talks" class="py-20 md:py-28 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="mb-12">
                <p class="text-saffron-600 text-sm font-medium tracking-widest uppercase mb-3">{t["talks_sub"]}</p>
                <h2 class="text-3xl md:text-4xl font-serif font-medium text-temple-900 tracking-tight mb-4">{t["talks_title"]}</h2>
                <div class="flex flex-wrap items-center gap-x-6 gap-y-2">
                    <a href="https://youtube.com/@DT-UKMRBVS" target="_blank" rel="noopener noreferrer" class="text-saffron-600 hover:text-saffron-700 font-medium text-sm inline-flex items-center space-x-1 transition-colors">
                        <span>{t["yt_en"]}</span>
                        <i data-lucide="external-link" class="w-4 h-4"></i>
                    </a>
                    <a href="https://www.youtube.com/@sayadawkumarabhivamsa-myan2984/videos" target="_blank" rel="noopener noreferrer" class="text-saffron-600 hover:text-saffron-700 font-medium text-sm inline-flex items-center space-x-1 transition-colors">
                        <span>{t["yt_my"]}</span>
                        <i data-lucide="external-link" class="w-4 h-4"></i>
                    </a>
                </div>
            </div>

            <div class="mb-12">
                <h3 class="font-serif text-2xl text-temple-800 mb-6 flex items-center">
                    <i data-lucide="wind" class="w-6 h-6 mr-2 text-saffron-500"></i>
                    {t["anapana_title"]}
                </h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div class="bg-temple-50 rounded-2xl overflow-hidden shadow-sm border border-saffron-100 group">
                        <div class="video-wrapper yt-facade" data-yt-id="{vid_1}" data-yt-title="{t["video_1_title"]}">
                            <a href="https://www.youtube.com/watch?v={vid_1}" target="_blank" rel="noopener" class="yt-facade-btn" data-yt-btn aria-label="{t["video_1_title"]}">
                                <img src="https://i.ytimg.com/vi/{vid_1}/hqdefault.jpg" alt="{t["video_1_title"]}" loading="lazy" decoding="async" width="480" height="360">
                                <span class="yt-facade-play" aria-hidden="true">
                                    <svg width="24" height="24" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>
                                </span>
                            </a>
                        </div>
                        <div class="p-6">
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2 group-hover:text-saffron-700 transition-colors">{t["video_1_title"]}</h4>
                            <p class="text-gray-500 text-sm leading-relaxed">{t["video_1_desc"]}</p>
                        </div>
                    </div>
                    <div class="bg-temple-50 rounded-2xl overflow-hidden shadow-sm border border-saffron-100 group">
                        <div class="video-wrapper yt-facade" data-yt-id="{vid_2}" data-yt-title="{t["video_2_title"]}">
                            <a href="https://www.youtube.com/watch?v={vid_2}" target="_blank" rel="noopener" class="yt-facade-btn" data-yt-btn aria-label="{t["video_2_title"]}">
                                <img src="https://i.ytimg.com/vi/{vid_2}/hqdefault.jpg" alt="{t["video_2_title"]}" loading="lazy" decoding="async" width="480" height="360">
                                <span class="yt-facade-play" aria-hidden="true">
                                    <svg width="24" height="24" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>
                                </span>
                            </a>
                        </div>
                        <div class="p-6">
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2 group-hover:text-saffron-700 transition-colors">{t["video_2_title"]}</h4>
                            <p class="text-gray-500 text-sm leading-relaxed">{t["video_2_desc"]}</p>
                        </div>
                    </div>
                </div>
            </div>

            <div>
                <h3 class="font-serif text-2xl text-temple-800 mb-6 flex items-center">
                    <i data-lucide="eye" class="w-6 h-6 mr-2 text-saffron-500"></i>
                    {t["samatha_title"]}
                </h3>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
                    <div class="bg-temple-50 rounded-2xl overflow-hidden shadow-sm border border-saffron-100 group">
                        <div class="video-wrapper yt-facade" data-yt-id="{vid_3}" data-yt-title="{t["video_3_title"]}">
                            <a href="https://www.youtube.com/watch?v={vid_3}" target="_blank" rel="noopener" class="yt-facade-btn" data-yt-btn aria-label="{t["video_3_title"]}">
                                <img src="https://i.ytimg.com/vi/{vid_3}/hqdefault.jpg" alt="{t["video_3_title"]}" loading="lazy" decoding="async" width="480" height="360">
                                <span class="yt-facade-play" aria-hidden="true">
                                    <svg width="24" height="24" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>
                                </span>
                            </a>
                        </div>
                        <div class="p-6">
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2 group-hover:text-saffron-700 transition-colors">{t["video_3_title"]}</h4>
                            <p class="text-gray-500 text-sm leading-relaxed">{t["video_3_desc"]}</p>
                        </div>
                    </div>
                    <div class="bg-temple-50 rounded-2xl overflow-hidden shadow-sm border border-saffron-100 group">
                        <div class="video-wrapper yt-facade" data-yt-id="{vid_4}" data-yt-title="{t["video_4_title"]}">
                            <a href="https://www.youtube.com/watch?v={vid_4}" target="_blank" rel="noopener" class="yt-facade-btn" data-yt-btn aria-label="{t["video_4_title"]}">
                                <img src="https://i.ytimg.com/vi/{vid_4}/hqdefault.jpg" alt="{t["video_4_title"]}" loading="lazy" decoding="async" width="480" height="360">
                                <span class="yt-facade-play" aria-hidden="true">
                                    <svg width="24" height="24" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>
                                </span>
                            </a>
                        </div>
                        <div class="p-6">
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2 group-hover:text-saffron-700 transition-colors">{t["video_4_title"]}</h4>
                            <p class="text-gray-500 text-sm leading-relaxed">{t["video_4_desc"]}</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Audio Talks -->
            <div class="mt-16">
                <h3 class="font-serif text-2xl text-temple-800 mb-3 flex items-center">
                    <i data-lucide="headphones" class="w-6 h-6 mr-2 text-saffron-500"></i>
                    {t["audio_title"]}
                </h3>
                <p class="text-gray-500 text-sm leading-relaxed max-w-3xl mb-4">
                    {t["audio_desc"]}
                </p>
                <a href="https://archive.org/details/@nanadhamma?and%5B%5D=subject%3A%22Sayadaw+U+Kumarabhivamsa%22" target="_blank" rel="noopener noreferrer" class="text-saffron-600 hover:text-saffron-700 font-medium text-sm inline-flex items-center space-x-1 transition-colors">
                    <span>{t["audio_link"]}</span>
                    <i data-lucide="external-link" class="w-4 h-4"></i>
                </a>

                <div id="audio-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mt-8"></div>
                <noscript>
                    <p class="text-sm text-gray-500 mt-4">{t["audio_noscript"]} <a class="text-saffron-600 underline" href="https://archive.org/details/@nanadhamma?and%5B%5D=subject%3A%22Sayadaw+U+Kumarabhivamsa%22" target="_blank" rel="noopener noreferrer">{t["audio_noscript_link"]}</a>.</p>
                </noscript>
            </div>

            <div class="mt-12 flex flex-col sm:flex-row items-center justify-center gap-4">
                <a href="https://youtube.com/@DT-UKMRBVS" target="_blank" rel="noopener noreferrer" class="inline-flex items-center space-x-2 bg-saffron-600 hover:bg-saffron-700 text-white px-8 py-3.5 rounded-full font-medium shadow-lg hover:shadow-xl transition-all">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"></path></svg>
                    <span>{t["yt_btn_en"]}</span>
                </a>
                <a href="https://www.youtube.com/@sayadawkumarabhivamsa-myan2984/videos" target="_blank" rel="noopener noreferrer" class="inline-flex items-center space-x-2 bg-temple-900 hover:bg-temple-800 text-white px-8 py-3.5 rounded-full font-medium shadow-lg hover:shadow-xl transition-all">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"></path></svg>
                    <span>{t["yt_btn_my"]}</span>
                </a>
            </div>
        </div>
    </section>

    <!-- eBooks Section -->
    <section id="ebooks" class="py-20 md:py-28 bg-temple-50">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="text-center mb-16">
                <p class="text-saffron-600 text-sm font-medium tracking-widest uppercase mb-3">{t["ebooks_sub"]}</p>
                <h2 class="text-3xl md:text-4xl font-serif font-medium text-temple-900 tracking-tight">{t["ebooks_title"]}</h2>
                <p class="mt-4 text-gray-500 max-w-2xl mx-auto leading-relaxed">{t["ebooks_desc"]}</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
                <!-- Book 1 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/paaukmeditationmanual.webp" alt="Pa-Auk Tawya Meditation Manual cover" class="w-full h-full object-cover">
                        <div class="absolute top-2 right-2 bg-saffron-600 text-white text-xs px-2 py-1 rounded">{t["book_1_badge"]}</div>
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_1_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_1_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="https://vpnry.github.io/paauk/docs/Pa-Auk_Meditation_Manual.zip" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_1_btn"]}</span>
                        </a>
                    </div>
                </div>

                <!-- Book 2 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/patimokkhabrief.webp" alt="Pātimokkha Rules in Brief cover" class="w-full h-full object-cover">
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_2_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_2_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="./ebooks/P%C4%81timokkha%20Rules%20in%20Brief%20Ver%202023.pdf" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_2_btn"]}</span>
                        </a>
                    </div>
                </div>

                <!-- Book 3 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/The_Buddha_and_His_Great_Disciples_Book_1.webp" alt="The Buddha and His Great Disciples Book 1 cover" class="w-full h-full object-cover">
                        <div class="absolute top-2 right-2 bg-temple-600 text-white text-xs px-2 py-1 rounded">{t["book_3_badge"]}</div>
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_3_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_3_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="./ebooks/The_Buddha_and_His_Great_Disciples_Book_1.pdf" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_3_btn"]}</span>
                        </a>
                    </div>
                </div>

                <!-- Book 4 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/Essential_Factors_For_Meditation_Practice_2nd.webp" alt="Essential Factors for Meditation Practice 2nd Edition cover" class="w-full h-full object-cover">
                        <div class="absolute top-2 right-2 bg-temple-600 text-white text-xs px-2 py-1 rounded">{t["book_4_badge"]}</div>
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_4_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_4_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="./ebooks/Essential_Factors_For_Meditation_Practice_2nd.pdf" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_4_btn"]}</span>
                        </a>
                    </div>
                </div>

                <!-- Book 5 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/Essential_Factors_For_Meditation_Practice_2nd_Viet.webp" alt="Essential Factors for Meditation Practice Vietnamese cover" class="w-full h-full object-cover">
                        <div class="absolute top-2 right-2 bg-temple-600 text-white text-xs px-2 py-1 rounded">{t["book_5_badge"]}</div>
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_5_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_5_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="./ebooks/Essential_Factors_For_Meditation_Practice_2nd_Viet.pdf" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_5_btn"]}</span>
                        </a>
                    </div>
                </div>

                <!-- Book 6 -->
                <div class="bg-white p-6 rounded-2xl shadow-sm hover:shadow-lg transition-shadow border border-saffron-100 flex flex-col h-full">
                    <div class="relative w-full aspect-[2/3] mb-4 bg-gray-100 rounded-lg overflow-hidden">
                        <img src="./images/tonibbanmm.webp" alt="နိဗ္ဗာန်ရောက်ကြောင်း အကျင့်ကောင်း cover" class="w-full h-full object-cover">
                        <div class="absolute top-2 right-2 bg-temple-600 text-white text-xs px-2 py-1 rounded">{t["book_6_badge"]}</div>
                    </div>
                    <h3 class="font-serif text-lg font-medium text-temple-900 mb-2">{t["book_6_title"]}</h3>
                    <p class="text-gray-500 text-xs leading-relaxed mb-4 flex-grow">{t["book_6_desc"]}</p>
                    <div class="mt-auto pt-4 border-t border-gray-100">
                        <a href="./ebooks/%E1%80%94%E1%80%AD%E1%80%97%E1%80%B9%E1%80%97%E1%80%AC%E1%80%94%E1%80%BA%E1%80%9B%E1%80%B1%E1%80%AC%E1%80%80%E1%80%BA%E1%80%80%E1%80%BC%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%B8%20%E1%80%A1%E1%80%80%E1%80%BB%E1%80%84%E1%80%B7%E1%80%BA%E1%80%80%E1%80%B1%E1%80%AC%E1%80%84%E1%80%BA%E1%80%B8%20(%E1%80%93%E1%80%99%E1%80%B9%E1%80%99%E1%80%92%E1%80%AB%E1%80%94).pdf" class="flex items-center justify-center space-x-2 w-full bg-temple-900 hover:bg-temple-800 text-white py-2 rounded-lg text-sm transition-colors" target="_blank" rel="noopener noreferrer">
                            <i data-lucide="download" class="w-4 h-4"></i>
                            <span>{t["book_6_btn"]}</span>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Presentations Section -->
    <section id="presentations" class="py-20 md:py-28 bg-white om-pattern">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="text-center mb-16">
                <p class="text-saffron-600 text-sm font-medium tracking-widest uppercase mb-3">{t["pres_sub"]}</p>
                <h2 class="text-3xl md:text-4xl font-serif font-medium text-temple-900 tracking-tight">{t["pres_title"]}</h2>
                <p class="mt-4 text-gray-500 max-w-2xl mx-auto leading-relaxed">{t["pres_desc"]}</p>
            </div>

            <div class="mb-12">
                <h3 class="font-serif text-2xl text-temple-800 mb-6">{t["metta_title"]}</h3>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
                    <div class="flex items-center p-4 bg-temple-50 rounded-xl border border-saffron-100 hover:shadow-md transition-shadow">
                        <img src="./images/Metta_bhavana_Slice.webp" alt="Mettā Bhāvanā" class="w-16 h-16 object-cover rounded mr-4">
                        <div class="flex-grow">
                            <h4 class="font-serif text-lg font-medium text-temple-900 leading-tight">{t["slide_1_title"]}</h4>
                            <p class="text-xs text-gray-500 mt-1">~3.6 MB</p>
                        </div>
                        <a href="./ebooks/Metta_bhavana_Slice.pdf" class="text-saffron-600 hover:text-saffron-700" target="_blank" rel="noopener noreferrer" title="{t["download_title"]}">
                            <i data-lucide="download-cloud" class="w-6 h-6"></i>
                        </a>
                    </div>
                    <div class="flex items-center p-4 bg-temple-50 rounded-xl border border-saffron-100 hover:shadow-md transition-shadow">
                        <img src="./images/Mettabhavana_according_to_mettasutta_Slice.webp" alt="Mettā Bhāvanā According to Mettasutta" class="w-16 h-16 object-cover rounded mr-4">
                        <div class="flex-grow">
                            <h4 class="font-serif text-lg font-medium text-temple-900 leading-tight">{t["slide_2_title"]}</h4>
                            <p class="text-xs text-gray-500 mt-1">~4.1 MB</p>
                        </div>
                        <a href="./ebooks/Mettabhavana_according_to_mettasutta_Slice.pdf" class="text-saffron-600 hover:text-saffron-700" target="_blank" rel="noopener noreferrer" title="{t["download_title"]}">
                            <i data-lucide="download-cloud" class="w-6 h-6"></i>
                        </a>
                    </div>
                    <div class="flex items-center p-4 bg-temple-50 rounded-xl border border-saffron-100 hover:shadow-md transition-shadow">
                        <img src="./images/Mettabhavana_benefits_Slice.webp" alt="Benefits of Mettā Bhāvanā" class="w-16 h-16 object-cover rounded mr-4">
                        <div class="flex-grow">
                            <h4 class="font-serif text-lg font-medium text-temple-900 leading-tight">{t["slide_3_title"]}</h4>
                            <p class="text-xs text-gray-500 mt-1">~2.6 MB</p>
                        </div>
                        <a href="./ebooks/Mettabhavana_benefits_Slice.pdf" class="text-saffron-600 hover:text-saffron-700" target="_blank" rel="noopener noreferrer" title="{t["download_title"]}">
                            <i data-lucide="download-cloud" class="w-6 h-6"></i>
                        </a>
                    </div>
                </div>
            </div>

            <div>
                <h3 class="font-serif text-2xl text-temple-800 mb-6">{t["other_talks_title"]}</h3>
                <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
                    <div class="flex items-center p-4 bg-temple-50 rounded-xl border border-saffron-100 hover:shadow-md transition-shadow">
                        <img src="./images/TheNewYear2024DhammaTalk_Slice.webp" alt="New Year 2024 Dhamma Talk" class="w-16 h-16 object-cover rounded mr-4">
                        <div class="flex-grow">
                            <h4 class="font-serif text-lg font-medium text-temple-900 leading-tight">{t["slide_4_title"]}</h4>
                            <p class="text-xs text-gray-500 mt-1">~4.8 MB</p>
                        </div>
                        <a href="./ebooks/TheNewYear2024DhammaTalk_Slice.pdf" class="text-saffron-600 hover:text-saffron-700" target="_blank" rel="noopener noreferrer" title="{t["download_title"]}">
                            <i data-lucide="download-cloud" class="w-6 h-6"></i>
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Biography Section -->
    <section id="biography" class="py-20 md:py-28 bg-white om-pattern">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="text-center mb-16">
                <p class="text-saffron-600 text-sm font-medium tracking-widest uppercase mb-3">{t["bio_sub"]}</p>
                <h2 class="text-3xl md:text-4xl font-serif font-medium text-temple-900 tracking-tight">{t["bio_title"]}</h2>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-12 lg:gap-20 items-start">
                <div class="lg:col-span-1 text-center lg:sticky lg:top-28">
                    <div class="relative inline-block mx-auto">
                        <img src="./images/kumarabhivamsa.jpg" alt="Sayadaw U Kumārābhivaṃsa" class="w-64 h-[22rem] object-cover rounded-2xl shadow-2xl border-4 border-white mx-auto">
                    </div>
                    
                    <div class="mt-10">
                        <p class="text-saffron-600 text-sm font-medium tracking-widest uppercase mb-2">{t["venerable"]}</p>
                        <h3 class="font-serif text-3xl font-medium mb-3 text-temple-900">{t["sayadaw_title"]}</h3>
                        <p class="text-saffron-600 mb-2 font-medium">{t["sayadaw_role"]}</p>
                        <p class="text-gray-500 text-sm">{sayadaw_center_html}</p>
                    </div>
                </div>

                <div class="lg:col-span-2">
                    <div class="relative border-l border-saffron-200 ml-3 md:ml-0">
                        
                        <!-- Timeline Items -->
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-500 rounded-full flex items-center justify-center border-4 border-white group-hover:scale-125 transition-transform"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1975</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1975"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1988</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1988"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1988–1993</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1988_1993"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1994–1998</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1994_1998"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1995</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1995"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1998</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1998"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">1999</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_1999"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2000–2004</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2000_2004"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2004–2005</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2004_2005"]}</p>
                        </div>

                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2005–2010</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2005_2010"]}</p>
                        </div>
                        
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2010–2011</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2010_2011"]}</p>
                        </div>
                        
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2012</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2012"]}</p>
                        </div>
                        
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2013</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2013"]}</p>
                        </div>
                        
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-100 rounded-full flex items-center justify-center border-4 border-white group-hover:bg-saffron-500 transition-colors"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">2013–2014</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2013_2014"]}</p>
                        </div>
                        
                        <div class="mb-10 ml-8 relative group">
                            <span class="absolute -left-10 top-1 w-4 h-4 bg-saffron-500 rounded-full flex items-center justify-center border-4 border-white group-hover:scale-125 transition-transform"></span>
                            <h4 class="font-serif text-xl font-medium text-temple-900 mb-2">{t["timeline_present_heading"]}</h4>
                            <p class="text-gray-600 leading-relaxed text-sm">{t["timeline_2015_present_1"]}</p>
                            <p class="text-gray-600 leading-relaxed text-sm mt-2">{t["timeline_2015_present_2"]}</p>
                        </div>

                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="bg-temple-900 text-white pt-16 pb-8 border-t border-white/10">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex flex-col md:flex-row justify-between items-center md:items-start mb-12">
                <div class="flex items-center space-x-3 mb-10 md:mb-0">
                    <svg class="text-saffron-500" viewBox="0 0 40 40" width="32" height="32" aria-hidden="true">
                        <circle cx="20" cy="20" r="18" fill="none" stroke="currentColor" stroke-width="1.5"/>
                        <circle cx="20" cy="20" r="5" fill="none" stroke="currentColor" stroke-width="1.5"/>
                        <line x1="20" y1="2" x2="20" y2="15" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="20" y1="25" x2="20" y2="38" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="2" y1="20" x2="15" y2="20" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="25" y1="20" x2="38" y2="20" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="7.27" y1="7.27" x2="16.46" y2="16.46" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="23.54" y1="23.54" x2="32.73" y2="32.73" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="32.73" y1="7.27" x2="23.54" y2="16.46" stroke="currentColor" stroke-width="1.2"/>
                        <line x1="16.46" y1="23.54" x2="7.27" y2="32.73" stroke="currentColor" stroke-width="1.2"/>
                    </svg>
                    <div class="text-left">
                        <p class="font-serif text-lg font-medium">{t["sayadaw_title"]}</p>
                        <p class="text-saffron-400 text-xs">{t["footer_center"]}</p>
                    </div>
                </div>
                
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-8 md:gap-16 w-full md:w-auto">
                    <div class="flex flex-col space-y-3 text-center sm:text-left">
                        <h4 class="text-saffron-500 font-medium text-xs tracking-widest uppercase mb-1">{t["footer_sections"]}</h4>
                        <a href="#dhamma-talks" class="text-gray-400 hover:text-white text-sm transition-colors">{t["nav_talks"]}</a>
                        <a href="#ebooks" class="text-gray-400 hover:text-white text-sm transition-colors">{t["nav_ebooks"]}</a>
                        <a href="#presentations" class="text-gray-400 hover:text-white text-sm transition-colors">{t["nav_presentations"]}</a>
                        <a href="#biography" class="text-gray-400 hover:text-white text-sm transition-colors">{t["nav_bio"]}</a>
                    </div>
                    <div class="flex flex-col space-y-3 text-center sm:text-left">
                        <h4 class="text-saffron-500 font-medium text-xs tracking-widest uppercase mb-1">{t["footer_links"]}</h4>
                        <a href="https://www.paaukforestmonastery.org" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white text-sm transition-colors inline-flex items-center justify-center sm:justify-start space-x-1">
                            <span>{t["footer_link_monastery"]}</span>
                            <i data-lucide="external-link" class="w-3 h-3"></i>
                        </a>
                        <a href="https://paauksociety.org" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white text-sm transition-colors inline-flex items-center justify-center sm:justify-start space-x-1">
                            <span>{t["footer_link_society"]}</span>
                            <i data-lucide="external-link" class="w-3 h-3"></i>
                        </a>
                        <a href="https://www.pamc.org.sg" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white text-sm transition-colors inline-flex items-center justify-center sm:justify-start space-x-1">
                            <span>{t["footer_link_pamc"]}</span>
                            <i data-lucide="external-link" class="w-3 h-3"></i>
                        </a>

                        <a href="https://tipitakapali.org" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white text-sm transition-colors inline-flex items-center justify-center sm:justify-start space-x-1">
                            <span>{t["footer_link_tipitaka"]}</span>
                            <i data-lucide="external-link" class="w-3 h-3"></i>
                        </a>
                        <a href="https://www.youtube.com/@sayadawkumarabhivamsa-myan2984/videos" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white text-sm transition-colors inline-flex items-center justify-center sm:justify-start space-x-1">
                            <span>{t["footer_link_my_channel"]}</span>
                            <i data-lucide="external-link" class="w-3 h-3"></i>
                        </a>
                    </div>
                </div>
            </div>

            <div class="border-t border-white/10 pt-8 flex flex-col md:flex-row justify-between items-center">
                <p class="text-gray-400 text-xs text-center md:text-left">{t["footer_copyright"]}</p>
                <div class="flex items-center space-x-4 mt-4 md:mt-0">
                    <a href="https://youtube.com/@DT-UKMRBVS" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white transition-colors flex items-center space-x-1.5 text-xs" aria-label="YouTube Channel (English)">
                        <svg class="w-5 h-5" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"></path></svg>
                        <span>English</span>
                    </a>
                    <span class="text-white/20">|</span>
                    <a href="https://www.youtube.com/@sayadawkumarabhivamsa-myan2984/videos" target="_blank" rel="noopener noreferrer" class="text-gray-400 hover:text-white transition-colors flex items-center space-x-1.5 text-xs" aria-label="YouTube Channel (Myanmar)">
                        <svg class="w-5 h-5" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"></path></svg>
                        <span>မြန်မာ (Myanmar)</span>
                    </a>
                </div>
            </div>
        </div>
    </footer>

    <!-- Back to top -->
    <button id="back-to-top" class="fixed bottom-6 left-6 w-12 h-12 bg-saffron-600 hover:bg-saffron-700 text-white rounded-full shadow-lg flex items-center justify-center transition-all opacity-0 translate-y-4 z-40" aria-label="{t["back_to_top"]}">
        <i data-lucide="chevron-up" class="w-5 h-5"></i>
    </button>

    <!-- Audio player bar -->
    <div id="audio-bar" class="hidden fixed bottom-4 left-1/2 -translate-x-1/2 z-50 w-[min(92vw,26rem)]">
        <div class="relative bg-temple-900/95 backdrop-blur-md text-white rounded-full shadow-2xl border border-white/10 flex items-center gap-3 px-2 py-2">
            <div id="audio-bar-seek" class="absolute top-0 left-5 right-5 h-3 cursor-pointer">
                <div class="w-full h-1 mt-1 bg-white/20 rounded-full overflow-hidden">
                    <div id="audio-bar-progress" class="h-full bg-saffron-400 rounded-full" style="width:0%"></div>
                </div>
            </div>
            <img id="audio-bar-thumb" src="" alt="" class="w-10 h-10 rounded-full object-cover flex-shrink-0">
            <div class="flex-1 min-w-0 ml-1">
                <p id="audio-bar-title" class="text-xs font-medium truncate">—</p>
                <p id="audio-bar-sub" class="text-[10px] text-gray-300 truncate"></p>
                <p id="audio-bar-time" class="text-[10px] text-saffron-300 mt-0.5">0:00 / 0:00</p>
            </div>
            <button id="audio-bar-toggle" class="w-9 h-9 rounded-full bg-saffron-600 hover:bg-saffron-700 flex items-center justify-center flex-shrink-0 transition-colors" aria-label="{t["play_or_pause"]}">
                <i data-lucide="play" id="audio-ico-play" class="w-4 h-4 ml-0.5"></i>
                <i data-lucide="pause" id="audio-ico-pause" class="w-4 h-4 hidden"></i>
            </button>
            <button id="audio-bar-close" class="w-8 h-8 rounded-full hover:bg-white/10 flex items-center justify-center flex-shrink-0 transition-colors" aria-label="{t["close_player"]}">
                <i data-lucide="x" class="w-4 h-4"></i>
            </button>
        </div>
    </div>
    <audio id="audio-el" preload="none"></audio>

    <script src="./lucide.min.js"></script>
    <script src="./audio-data.js"></script>
    <script src="./audio.js"></script>
    <script src="./lang-menu.js"></script>
    <script>
        // Initialize Lucide icons
        if (window.lucide && window.lucide.createIcons) {{
            lucide.createIcons();
        }}

        // Navbar scroll behavior
        const navbar = document.getElementById('navbar');
        const backToTop = document.getElementById('back-to-top');
        let lastScroll = 0;

        function updateNavbar() {{
            const currentScroll = window.pageYOffset;

            // Navbar background
            if (currentScroll > 80) {{
                navbar.classList.add('bg-temple-900/95', 'backdrop-blur-md', 'shadow-lg');
                navbar.classList.remove('md:bg-transparent', 'md:shadow-none', 'md:backdrop-blur-none');
            }} else {{
                navbar.classList.remove('bg-temple-900/95', 'backdrop-blur-md', 'shadow-lg');
                navbar.classList.add('md:bg-transparent', 'md:shadow-none', 'md:backdrop-blur-none');
            }}

            // Back to top button
            if (currentScroll > 500) {{
                backToTop.classList.remove('opacity-0', 'translate-y-4');
                backToTop.classList.add('opacity-100', 'translate-y-0');
            }} else {{
                backToTop.classList.add('opacity-0', 'translate-y-4');
                backToTop.classList.remove('opacity-100', 'translate-y-0');
            }}

            lastScroll = currentScroll;
        }}

        window.addEventListener('scroll', updateNavbar, {{ passive: true }});
        updateNavbar(); // Ensure navbar has background when opened at an anchor like #dhamma-talks

        backToTop.addEventListener('click', () => {{
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }});

        // Mobile menu toggle
        const mobileMenuBtn = document.getElementById('mobile-menu-btn');
        const mobileMenu = document.getElementById('mobile-menu');
        let menuOpen = false;

        mobileMenuBtn.addEventListener('click', () => {{
            menuOpen = !menuOpen;
            mobileMenu.classList.toggle('hidden');
        }});

        // Close mobile menu on link click
        document.querySelectorAll('.mobile-nav-link').forEach(link => {{
            link.addEventListener('click', () => {{
                mobileMenu.classList.add('hidden');
                menuOpen = false;
            }});
        }});

        // Click-to-load YouTube players (mobile-safe thumbnails)
        document.querySelectorAll('.yt-facade').forEach(facade => {{
            const btn = facade.querySelector('[data-yt-btn]');
            if (!btn) return;
            btn.addEventListener('click', (e) => {{
                e.preventDefault();
                const id = facade.dataset.ytId;
                const title = facade.dataset.ytTitle || 'YouTube video';
                if (!id || facade.querySelector('iframe')) return;
                const iframe = document.createElement('iframe');
                iframe.src = 'https://www.youtube.com/embed/' + id + '?autoplay=1&rel=0';
                iframe.title = title;
                iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
                iframe.allowFullscreen = true;
                facade.innerHTML = '';
                facade.appendChild(iframe);
            }}, {{ once: true }});
        }});

        // Scroll-triggered animations
        const revealSections = document.querySelectorAll('section:not(#home)');
        if (!('IntersectionObserver' in window)) {{
            // No observer: leave visible
        }} else {{
            const observerOptions = {{
                threshold: 0.1,
                rootMargin: '0px 0px -50px 0px'
            }};

            const observer = new IntersectionObserver((entries) => {{
                entries.forEach(entry => {{
                    if (entry.isIntersecting) {{
                        entry.target.style.opacity = '1';
                        entry.target.style.transform = 'translateY(0)';
                        observer.unobserve(entry.target);
                    }}
                }});
            }}, observerOptions);

            revealSections.forEach(section => {{
                section.style.opacity = '0';
                section.style.transform = 'translateY(20px)';
                section.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
                observer.observe(section);
            }});

            setTimeout(() => {{
                revealSections.forEach(section => {{
                    if (section.style.opacity === '0') {{
                        const rect = section.getBoundingClientRect();
                        const inView = rect.top < window.innerHeight && rect.bottom > 0;
                        if (inView || section.id === 'dhamma-talks') {{
                            section.style.opacity = '1';
                            section.style.transform = 'translateY(0)';
                            observer.unobserve(section);
                        }}
                    }}
                }});
            }}, 3000);
        }}
    </script>
</body>
</html>
'''
    return html

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Building pages for {len(LANGUAGES)} languages...")
    
    for l in LANGUAGES:
        code = l["code"]
        filename = l["file"]
        filepath = os.path.join(base_dir, filename)
        is_root = (filename == "index.html")
        content = render_page(code, is_root=is_root)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  [OK] Generated {filename} ({l['name']}) - {len(content)} bytes")

    # Also generate en_index.html that mirrors English without root redirect
    en_index_path = os.path.join(base_dir, "en_index.html")
    en_content = render_page("en", is_root=False)
    with open(en_index_path, "w", encoding="utf-8") as f:
        f.write(en_content)
    print(f"  [OK] Generated en_index.html (English alias) - {len(en_content)} bytes")

    # Generate GitHub Pages hosting files, redirects, and 404 page
    print("\nGenerating GitHub Pages files, redirects, and 404...")
    generate_redirect_pages(base_dir)

    # Generate Google-friendly multilingual sitemap.xml and robots.txt
    print("\nGenerating Google-friendly sitemap.xml and robots.txt...")
    generate_sitemap_and_robots(base_dir)

    print("\nAll language HTML, redirects, sitemap, and robots files generated successfully.")


def generate_redirect_pages(base_dir):
    """
    Generate GitHub Pages hosting files and legacy URL redirects:
    - CNAME (custom domain for GitHub Pages)
    - .nojekyll (skip Jekyll processing)
    - Physical redirect pages under posts/ (biography, dhammatalks, ebooks, index)
    - 404.html (GitHub Pages fallback with inline styles & smart recovery)
    """
    # 1. GitHub Pages CNAME and .nojekyll
    cname_path = os.path.join(base_dir, "CNAME")
    with open(cname_path, "w", encoding="utf-8") as f:
        f.write("kumarabhivamsa.org\n")
    print(f"  [OK] Generated CNAME")

    nojekyll_path = os.path.join(base_dir, ".nojekyll")
    with open(nojekyll_path, "w", encoding="utf-8") as f:
        f.write("")
    print(f"  [OK] Generated .nojekyll")

    # 2. Physical redirect pages under posts/
    redirect_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>__TITLE__</title>
    <meta name="description" content="Official website of Venerable Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa - Biography & Dhamma teachings.">
    <meta name="robots" content="noindex, follow">
    <meta name="theme-color" content="#513229">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>\u2638\ufe0f</text></svg>">
    <link rel="canonical" href="https://kumarabhivamsa.org/#__ANCHOR__">
    <meta http-equiv="refresh" content="0; url=/#__ANCHOR__">
    <script>
        (function () {
            try {
                var routes = {
                    'zh': '/zh_index.html#__ANCHOR__',
                    'vi': '/vi_index.html#__ANCHOR__',
                    'de': '/de_index.html#__ANCHOR__',
                    'my': '/my_index.html#__ANCHOR__',
                    'th': '/th_index.html#__ANCHOR__',
                    'si': '/si_index.html#__ANCHOR__',
                    'ru': '/ru_index.html#__ANCHOR__',
                    'km': '/km_index.html#__ANCHOR__',
                    'ne': '/ne_index.html#__ANCHOR__',
                    'lo': '/lo_index.html#__ANCHOR__',
                    'fr': '/fr_index.html#__ANCHOR__',
                    'id': '/id_index.html#__ANCHOR__',
                    'ko': '/ko_index.html#__ANCHOR__',
                    'ja': '/ja_index.html#__ANCHOR__',
                    'hi': '/hi_index.html#__ANCHOR__',
                    'pt': '/pt_index.html#__ANCHOR__',
                    'es': '/es_index.html#__ANCHOR__',
                    'bn': '/bn_index.html#__ANCHOR__',
                    'ta': '/ta_index.html#__ANCHOR__'
                };
                var lang = localStorage.getItem('preferred_lang');
                var target = (lang && routes[lang]) ? routes[lang] : '/#__ANCHOR__';
                window.location.replace(target);
            } catch (e) {
                window.location.replace('/#__ANCHOR__');
            }
        })();
    </script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #2b1711 0%, #150b07 100%);
            color: #f7f3ee;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            padding: 1.5rem;
            text-align: center;
        }
        .card {
            max-width: 480px;
            width: 100%;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(232, 146, 42, 0.35);
            border-radius: 20px;
            padding: 2.5rem 2rem;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
        }
        .icon {
            font-size: 3rem;
            margin-bottom: 1rem;
            display: inline-block;
        }
        h1 {
            font-size: 1.35rem;
            font-weight: 600;
            margin-bottom: 0.75rem;
            color: #ffffff;
        }
        p {
            font-size: 0.95rem;
            line-height: 1.6;
            color: rgba(255, 255, 255, 0.75);
            margin-bottom: 1.5rem;
        }
        a.btn {
            display: inline-block;
            background: #c9701a;
            color: #ffffff;
            padding: 0.75rem 1.5rem;
            border-radius: 9999px;
            text-decoration: none;
            font-weight: 500;
            font-size: 0.9rem;
            transition: background 0.2s ease;
        }
        a.btn:hover { background: #e8922a; }
    </style>
</head>
<body>
    <main class="card">
        <div class="icon" aria-hidden="true">\u2638\ufe0f</div>
        <h1>__HEADING__</h1>
        <p>__MESSAGE__</p>
        <a class="btn" href="/#__ANCHOR__">__BUTTON_LABEL__</a>
    </main>
</body>
</html>
"""

    def make_redirect_html(title, heading, message, button_label, anchor):
        return (
            redirect_template
            .replace("__TITLE__", title)
            .replace("__HEADING__", heading)
            .replace("__MESSAGE__", message)
            .replace("__BUTTON_LABEL__", button_label)
            .replace("__ANCHOR__", anchor)
        )

    bio_redirect_html = make_redirect_html(
        title="Redirecting to Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa\u2019s Biography...",
        heading="Redirecting to Sayadaw\u2019s Biography...",
        message="The biography page has moved to our updated official website. If you are not redirected automatically, please click below:",
        button_label="Proceed to Biography",
        anchor="biography",
    )
    dhamma_redirect_html = make_redirect_html(
        title="Redirecting to Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa\u2019s Dhamma Talks...",
        heading="Redirecting to Dhamma Talks...",
        message="The Dhamma Talks page has moved to our updated official website. If you are not redirected automatically, please click below:",
        button_label="Proceed to Dhamma Talks",
        anchor="dhamma-talks",
    )
    ebooks_redirect_html = make_redirect_html(
        title="Redirecting to Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa\u2019s eBooks...",
        heading="Redirecting to eBooks...",
        message="The eBooks page has moved to our updated official website. If you are not redirected automatically, please click below:",
        button_label="Proceed to eBooks",
        anchor="ebooks",
    )

    posts_dir = os.path.join(base_dir, "posts")
    redirect_targets = [
        (os.path.join(posts_dir, "biography"), bio_redirect_html),
        (posts_dir, bio_redirect_html),
        (os.path.join(posts_dir, "dhammatalks"), dhamma_redirect_html),
        (os.path.join(posts_dir, "ebooks"), ebooks_redirect_html),
    ]
    for target_dir, html_content in redirect_targets:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html_content)
    print("  [OK] Generated posts/biography, posts/dhammatalks, posts/ebooks & posts/index.html")

    # 3. Custom 404.html for GitHub Pages (100% self-contained inline CSS & smart recovery)
    not_found_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Page Not Found - Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa</title>
    <meta name="robots" content="noindex, follow">
    <meta name="theme-color" content="#513229">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>\u2638\ufe0f</text></svg>">
    <script>
        (function () {
            try {
                var pathname = (window.location.pathname || '').toLowerCase();
                var routes = {
                    'zh': 'zh_index.html',
                    'vi': 'vi_index.html',
                    'de': 'de_index.html',
                    'my': 'my_index.html',
                    'th': 'th_index.html',
                    'si': 'si_index.html',
                    'ru': 'ru_index.html',
                    'km': 'km_index.html',
                    'ne': 'ne_index.html',
                    'lo': 'lo_index.html',
                    'fr': 'fr_index.html',
                    'id': 'id_index.html',
                    'ko': 'ko_index.html',
                    'ja': 'ja_index.html',
                    'hi': 'hi_index.html',
                    'pt': 'pt_index.html',
                    'es': 'es_index.html',
                    'bn': 'bn_index.html',
                    'ta': 'ta_index.html'
                };
                var lang = localStorage.getItem('preferred_lang');
                var basePath = (lang && routes[lang]) ? ('/' + routes[lang]) : '/';

                // Smart path recovery for old URLs (specific sections before generic /posts fallback)
                if (pathname.indexOf('dhamma') !== -1 || pathname.indexOf('talk') !== -1) {
                    window.location.replace(basePath + '#dhamma-talks');
                    return;
                }
                if (pathname.indexOf('ebook') !== -1 || pathname.indexOf('book') !== -1) {
                    window.location.replace(basePath + '#ebooks');
                    return;
                }
                if (pathname.indexOf('presentation') !== -1) {
                    window.location.replace(basePath + '#presentations');
                    return;
                }
                if (pathname.indexOf('biography') !== -1 || pathname.indexOf('bio') !== -1 || pathname.indexOf('posts') !== -1) {
                    window.location.replace(basePath + '#biography');
                    return;
                }
            } catch (e) {}
        })();
    </script>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #2b1711 0%, #150b07 100%);
            color: #f7f3ee;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            padding: 1.5rem;
            text-align: center;
        }
        .card {
            max-width: 540px;
            width: 100%;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(232, 146, 42, 0.35);
            border-radius: 20px;
            padding: 2.5rem 2rem;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.7);
        }
        .icon {
            font-size: 3rem;
            margin-bottom: 0.75rem;
            display: inline-block;
        }
        .badge {
            display: inline-block;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #e8922a;
            border: 1px solid rgba(232, 146, 42, 0.4);
            border-radius: 9999px;
            padding: 0.2rem 0.75rem;
            margin-bottom: 1rem;
        }
        h1 {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 0.75rem;
            color: #ffffff;
        }
        p {
            font-size: 0.95rem;
            line-height: 1.6;
            color: rgba(255, 255, 255, 0.75);
            margin-bottom: 1.5rem;
        }
        .nav-buttons {
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            justify-content: center;
        }
        a.btn {
            display: inline-block;
            background: #c9701a;
            color: #ffffff;
            padding: 0.65rem 1.25rem;
            border-radius: 9999px;
            text-decoration: none;
            font-weight: 500;
            font-size: 0.85rem;
            transition: background 0.2s ease;
        }
        a.btn-secondary {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        a.btn:hover { background: #e8922a; }
        a.btn-secondary:hover { background: rgba(255, 255, 255, 0.15); }
    </style>
</head>
<body>
    <main class="card">
        <div class="icon" aria-hidden="true">\u2638\ufe0f</div>
        <div class="badge">404 &bull; Not Found</div>
        <h1>Page Not Found</h1>
        <p>The page you are looking for may have moved. You can find Sayadaw U Kum\u0101r\u0101bhiva\u1e43sa\u2019s biography and teachings using the links below:</p>
        <div class="nav-buttons">
            <a class="btn" href="/#biography">Sayadaw's Biography</a>
            <a class="btn btn-secondary" href="/#dhamma-talks">Dhamma Talks</a>
            <a class="btn btn-secondary" href="/#ebooks">eBooks</a>
            <a class="btn btn-secondary" href="/">Home</a>
        </div>
    </main>
</body>
</html>
"""
    with open(os.path.join(base_dir, "404.html"), "w", encoding="utf-8") as f:
        f.write(not_found_content)
    print(f"  [OK] Generated 404.html - {len(not_found_content)} bytes")


def generate_sitemap_and_robots(base_dir):
    """
    Generate Google-friendly multilingual sitemap.xml and robots.txt.
    Follows Google Search Central official guidelines:
    - Namespace xmlns:xhtml="http://www.w3.org/1999/xhtml"
    - Bidirectional xhtml:link rel="alternate" hreflang="..." annotations
    - x-default fallback pointing to root
    - Priority and changefreq metadata
    """
    today = datetime.date.today().isoformat()
    base_url = "https://kumarabhivamsa.org"

    # Pre-build list of all alternate links for each URL
    alternate_links = []
    # x-default
    alternate_links.append(f'        <xhtml:link rel="alternate" hreflang="x-default" href="{base_url}/"/>')
    # each language
    for l in LANGUAGES:
        if l["code"] == "en":
            alternate_links.append(f'        <xhtml:link rel="alternate" hreflang="en" href="{base_url}/"/>')
        else:
            alternate_links.append(f'        <xhtml:link rel="alternate" hreflang="{l["code"]}" href="{base_url}/{l["file"]}"/>')
    alternate_links_str = "\n".join(alternate_links)

    urls = []

    # 1. Root page (English default)
    urls.append(f"""    <url>
        <loc>{base_url}/</loc>
{alternate_links_str}
        <lastmod>{today}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>""")

    # 2. English alias page (en_index.html)
    urls.append(f"""    <url>
        <loc>{base_url}/en_index.html</loc>
{alternate_links_str}
        <lastmod>{today}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.8</priority>
    </url>""")

    # 3. All language pages
    for l in LANGUAGES:
        if l["code"] == "en":
            continue
        urls.append(f"""    <url>
        <loc>{base_url}/{l['file']}</loc>
{alternate_links_str}
        <lastmod>{today}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.9</priority>
    </url>""")

    urlset_body = "\n".join(urls)

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
{urlset_body}
</urlset>
"""

    sitemap_path = os.path.join(base_dir, "sitemap.xml")
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(sitemap_xml)
    print(f"  [OK] Generated sitemap.xml - {len(sitemap_xml)} bytes ({len(urls)} URLs with complete multilingual alternates)")

    # robots.txt
    robots_content = f"""User-agent: *
Allow: /

Sitemap: {base_url}/sitemap.xml
"""
    robots_path = os.path.join(base_dir, "robots.txt")
    with open(robots_path, "w", encoding="utf-8") as f:
        f.write(robots_content)
    print(f"  [OK] Generated robots.txt - {len(robots_content)} bytes")


if __name__ == "__main__":
    main()
