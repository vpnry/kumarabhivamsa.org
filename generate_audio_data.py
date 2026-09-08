#!/usr/bin/env python3
"""Regenerate audio-data.js for the "Audio Talks & Teachings" section.

Fetches track metadata for each collection item from the Internet Archive
and writes ``window.AUDIO_DATA = [...]`` to ``audio-data.js``.

Usage::

    python3 generate_audio_data.py

To add or remove recordings, edit the ITEMS list below (identifier from the
item's archive.org URL, display title, and one-line description), then rerun.

Requires only the Python standard library.
"""

import json
import math
import re
import sys
import urllib.request

# ── (archive.org identifier, display title, one-line description) ────────────
# Identifier is the last part of the item URL, e.g.
#   https://archive.org/details/Paritta-Chant  ->  "Paritta-Chant"
ITEMS = [
    ("sayadaw-u-kumarabhivamsa", "Sayadaw U Kumārābhivaṃsa — Introduction",
     "A short introduction to the Sayadaw's teachings and this audio collection."),
    ("Paritta-Chant", "Paritta Chant",
     "Protective chanting of the suttas — from the Maṅgala Sutta to the Mahā Satipaṭṭhāna Sutta."),
    ("meditation-retreat_202608", "Meditation Retreat",
     "Retreat talks from Korea, Myanmar and Thailand: Ānāpānasati, kasiṇa, four elements and Vipassanā."),
    ("UKMRBVS-Meditation-Guidance", "Meditation Guidance",
     "Guided meditation from POL 2024: Mettā, Asubha, four elements, recollection of death and more."),
    ("UKMRBVS-vinayasangaha-atthakatha-20", "Vinayasangaha Atthakatha",
     "A full series of study talks on the Vinayasangaha commentary to the Vinaya."),
    ("UKMRBVS-vinaya-discussion", "Vinaya Discussion Q&A",
     "Question-and-answer sessions on the training rules with monks at Pa-Auk."),
    ("UKMRBVS-mahaparinibbana-sutta", "The Buddha's Last Days — Mahāparinibbāna Sutta",
     "The complete series on the Mahāparinibbāna Sutta — the Buddha's last journey and final words."),
    ("ukmrbvs-the-buddha-and-his-great-disciples", "The Buddha and His Great Disciples",
     "Life stories of the Buddha and his great disciples — Sāriputta, Mahāmoggallāna, Mahākassapa and more."),
    ("ukmrbvs-Abhidhamma", "Abhidhamma",
     "Applying Abhidhamma to meditation practice — citta, cetasika, and the 31 realms."),
    ("ukmrbvs-ovada", "Pātimokkha Ovāda",
     "Short exhortations given at Pātimokkha recitations."),
    ("ukmrbvs-dhammapada_20260823", "Dhammapada",
     "130 verse-by-verse talks on the stories of the Dhammapada — the most beloved of the Buddha's teachings."),
    ("ukmrbvs-DhammaTalk", "Dhamma Talk",
     "Single-sutta Dhamma talks — the Eight Causes of Disease, Brahmajāla Sutta, Saraniya Dhamma and many more."),
]

METADATA_URL = "https://archive.org/metadata/{identifier}"
OUT_FILE = "audio-data.js"
USER_AGENT = "kumarabhivamsa.org audio-data generator (+https://kumarabhivamsa.org)"


def fetch_metadata(identifier):
    """Fetch and return the full metadata JSON for one archive.org item."""
    req = urllib.request.Request(
        METADATA_URL.format(identifier=identifier),
        headers={"User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.load(resp)
    except Exception as exc:  # network or HTTP error — fail fast with context
        sys.stderr.write("ERROR: failed to fetch metadata for '%s': %s\n" % (identifier, exc))
        sys.exit(1)


def normalize_title(title):
    """Key for duplicate detection (mirrors the original JS generator)."""
    s = title.lower()
    s = re.sub(r"#0+(\d)", r"#\1", s)              # "#01 X" and "#1 X" are the same
    s = re.sub(r"[^a-z0-9#\u00e0-\u024f]", "", s)  # keep letters/digits only
    return s


def track_number(filename):
    """Leading number in the filename, used to order tracks."""
    m = re.search(r"(?:^|[^\d])(\d{1,4})", filename)
    return int(m.group(1)) if m else 9999


def build_item(identifier, display_title, blurb):
    """Fetch one item; return (AUDIO_DATA entry, number of duplicates dropped)."""
    meta = fetch_metadata(identifier)
    files = meta.get("files") or []

    seen = set()
    tracks = []
    removed = 0
    for f in files:
        if not re.search(r"\.mp3$", f.get("name", ""), re.IGNORECASE):
            continue
        name = f["name"]
        title = f.get("title") or re.sub(r"\.mp3$", "", name, flags=re.IGNORECASE)
        title = re.sub(r"\s+", " ", title).strip()
        if identifier == "sayadaw-u-kumarabhivamsa":
            title = "KMR (Introduction)"  # the intro item's single track
        # math.floor(x + 0.5) rounds halves up like JavaScript's Math.round
        length = f.get("length")
        dur = math.floor(float(length) + 0.5) if length else None

        key = normalize_title(title) + "|" + str(dur or 0)
        if key in seen:
            removed += 1  # duplicate uploaded more than once
            continue
        seen.add(key)
        tracks.append((name, title, dur))

    tracks.sort(key=lambda t: track_number(t[0]))  # stable: keeps file order on ties
    total = sum(t[2] for t in tracks if t[2])

    entry = {
        "id": identifier,
        "title": display_title,
        "blurb": blurb,
        "n": len(tracks),
        "total": total,
        "tracks": [{"f": f, "t": t, "d": d} for (f, t, d) in tracks],
    }
    return entry, removed


def main():
    items = []
    removed_total = 0
    for identifier, display_title, blurb in ITEMS:
        print("Fetching %s ..." % identifier)
        entry, removed = build_item(identifier, display_title, blurb)
        removed_total += removed
        items.append(entry)

    data = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    with open(OUT_FILE, "w", encoding="utf-8") as fh:
        fh.write("window.AUDIO_DATA = " + data + ";\n")

    n_tracks = sum(i["n"] for i in items)
    print("")
    print("Wrote %s (%d bytes)" % (OUT_FILE, len(data) + len("window.AUDIO_DATA = ;\n")))
    print("Items: %d, tracks: %d, duplicate tracks skipped: %d"
          % (len(items), n_tracks, removed_total))


if __name__ == "__main__":
    main()