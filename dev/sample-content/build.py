#!/usr/bin/env python3
"""Build the FMP sample content for a local Ghost (development only).

    python3 dev/sample-content/build.py

Writes dev/sample-content/out/fmp-sample-content.zip. Import it in Ghost admin
(Settings -> Import/Export -> Import content). See README.md in this folder.

Everything in it is invented placeholder material: no real people, places,
records or interview audio. It follows the data model in FMP-site-structure.md
section 2 (tag rules, excerpts, snippets) so the theme can be built and tested
against content that is structured exactly like the real thing.

Needs Pillow for the placeholder images:  pip3 install pillow
"""

import hashlib
import io
import json
import math
import re
import struct
import sys
import wave
import zipfile
from html.parser import HTMLParser
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("Pillow is needed for the placeholder images:  pip3 install pillow")

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
ZIP_NAME = "fmp-sample-content.zip"
IMG_DIR = "content/images/fmp-sample"
MEDIA_DIR = "content/media/fmp-sample"
GHOST = "__GHOST_URL__"
DATE = "2026-12-01T12:00:00.000Z"

IMAGES = {}  # file name -> bytes
MEDIA = {}   # file name -> bytes

PH = (237, 237, 234)      # wireframe placeholder gray
PAPER = (244, 241, 232)   # scans
MUTE = (150, 150, 145)
INK = (21, 21, 21)
GREEN = (62, 165, 71)     # logo green
PARK = (227, 239, 227)


def oid(key):
    """Stable 24-character id, the same shape Ghost uses."""
    return hashlib.md5(key.encode()).hexdigest()[:24]


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # older Pillow
        return ImageFont.load_default()


# ---------------------------------------------------------------- media files

def image(name, w, h, label, kind="photo"):
    """Draw a labelled placeholder image and return its import URL."""
    bg = PAPER if kind == "scan" else PH
    img = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(img)
    if kind == "map":
        d.ellipse([int(w * .52), int(h * .55), int(w * .74), int(h * .92)], fill=PARK)
        for x0, x1 in [(.15, .17), (.33, .36), (.62, .58), (.86, .88)]:
            d.line([(w * x0, 0), (w * x1, h)], fill=(214, 214, 209), width=8)
        for y0, y1 in [(.28, .25), (.6, .55), (.85, .9)]:
            d.line([(0, h * y0), (w, h * y1)], fill=(214, 214, 209), width=8)
        for y in range(0, h, 40):
            d.line([(w * .5, y), (w * .5, y + 20)], fill=(185, 185, 180), width=3)
        d.text((40, 30), "AREA A", fill=MUTE, font=font(44))
        d.text((w * .5 + 40, 30), "AREA B", fill=MUTE, font=font(44))
        for n, (x, y) in {1: (.2, .38), 2: (.36, .7), 3: (.7, .45)}.items():
            cx, cy, r = w * x, h * y, 34
            d.ellipse([cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5], fill=(255, 255, 255))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN)
            d.text((cx, cy), str(n), fill=(255, 255, 255), font=font(40), anchor="mm")
        d.text((40, h - 70), "SAMPLE MAP FOR DEVELOPMENT, NOT REAL", fill=MUTE, font=font(36))
    else:
        m = max(w, h) // 40
        d.rectangle([m, m, w - m, h - m], outline=(205, 205, 200), width=4)
        d.text((w / 2, h / 2), label.upper(), fill=MUTE, font=font(max(w, h) // 30), anchor="mm")
        d.text((m * 2, h - m * 3), "FMP SAMPLE CONTENT, NOT REAL", fill=MUTE, font=font(max(w, h) // 60))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=82)
    IMAGES[name] = buf.getvalue()
    return f"{GHOST}/{IMG_DIR}/{name}"


def tone(name, seconds=4, freq=440):
    """A short, quiet test tone so audio players can be styled and tested."""
    rate = 16000
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray()
        for i in range(rate * seconds):
            fade = min(1, i / 800, (rate * seconds - i) / 800)
            frames += struct.pack("<h", int(3000 * fade * math.sin(2 * math.pi * freq * i / rate)))
        w.writeframes(bytes(frames))
    MEDIA[name] = buf.getvalue()
    return f"{GHOST}/{MEDIA_DIR}/{name}"


# ------------------------------------------------------- Ghost editor blocks
# These produce the HTML that Ghost's importer turns into real editor cards
# (checked against the Koenig parsers: image, gallery, audio, html card).

def p(text):
    return f"<p>{text}</p>"


def h2(text):
    return f"<h2>{text}</h2>"


def figure(src, w, h, alt, caption=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    cls = "kg-card kg-image-card" + (" kg-card-hascaption" if caption else "")
    return f'<figure class="{cls}"><img src="{src}" class="kg-image" alt="{alt}" loading="lazy" width="{w}" height="{h}">{cap}</figure>'


def gallery(images, caption=""):
    rows = [images[i:i + 3] for i in range(0, len(images), 3)]
    html = '<figure class="kg-card kg-gallery-card kg-width-wide"><div class="kg-gallery-container">'
    for row in rows:
        html += '<div class="kg-gallery-row">'
        for src, w, h, alt in row:
            html += f'<div class="kg-gallery-image"><img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></div>'
        html += "</div>"
    html += "</div>"
    if caption:
        html += f"<figcaption>{caption}</figcaption>"
    return html + "</figure>"


def audio(src, title, duration):
    return ('<div class="kg-card kg-audio-card"><div class="kg-audio-player-container">'
            f'<audio src="{src}" preload="metadata"></audio>'
            f'<div class="kg-audio-title">{title}</div>'
            f'<div class="kg-audio-player"><span class="kg-audio-duration">{duration}</span></div>'
            "</div></div>")


def html_card(inner):
    return f"<!--kg-card-begin: html-->{inner}<!--kg-card-end: html-->"


def clip(src, title, speaker, year, length):
    """FMP · Clip snippet: audio block + caption line."""
    return audio(src, title, length) + p(f"<em>{speaker} · recorded {year} · {length}</em>")


def numbers(rows, source):
    """FMP · By the numbers snippet (an HTML card the theme styles as a row)."""
    inner = '<div class="fmp-numbers">'
    inner += "".join(f"<p><strong>{v}</strong> {k}</p>" for k, v in rows)
    inner += f'<p class="fmp-source">{source}</p></div>'
    return html_card(inner)


def details(rows):
    """FMP · Details snippet: a 'Details' heading and a bulleted list."""
    items = "".join(f"<li><strong>{k}:</strong> {v}</li>" for k, v in rows)
    return h2("Details") + f"<ul>{items}</ul>"


def bullet_list(lines):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in lines) + "</ul>"


def button(text, href):
    return f'<div class="kg-card kg-button-card kg-align-left"><a href="{href}" class="kg-btn kg-btn-accent">{text}</a></div>'


SENTENCES = [
    "This is sample text for building the site; the real story will replace it.",
    "It is long enough to show how a full story sits on the page, from the first line to the last.",
    "Some sentences are short.",
    "Others are long on purpose, the way a story stretches when it moves from what happened to why it mattered, so that the reading width, line spacing and paragraph rhythm can be checked on a phone and on a wide screen.",
    "Names, places and dates in the sample content are invented.",
    "In the finished post, this part draws on the interviews, the photographs and the records gathered for the project.",
    "A second paragraph usually picks up the thread and adds detail.",
    "Here a real story would mention a street, a building or a season.",
    "Quotes from interviews can sit inside the story as well.",
    "The last paragraph tends to bring the story back to the present day.",
]


def lexical_page(paragraphs, pull_quote):
    """Ghost's own editor format (Lexical) for a page with paragraphs and a pull quote.
    Needed because Ghost's HTML importer always turns quotes into the normal style;
    the editor's second quote style (the FMP pull quote) is an "aside" node."""
    def block(kind, words):
        return {"children": [{"detail": 0, "format": 0, "mode": "normal", "style": "", "text": words,
                              "type": "extended-text", "version": 1}],
                "direction": None, "format": "", "indent": 0, "type": kind, "version": 1}
    children = [block("paragraph", t) for t in paragraphs] + [block("aside", pull_quote)]
    return json.dumps({"root": {"children": children, "direction": None, "format": "", "indent": 0,
                                "type": "root", "version": 1}})


def text(words, seed=0):
    """Placeholder paragraphs of roughly the given length."""
    paras, para, count, i = [], [], 0, seed
    while count < words:
        s = SENTENCES[i % len(SENTENCES)]
        para.append(s)
        count += len(s.split())
        i += 3 if i % 2 else 1
        if len(para) >= 3 + (i % 3):
            paras.append(p(" ".join(para)))
            para = []
    if para:
        paras.append(p(" ".join(para)))
    return "".join(paras)


# ----------------------------------------------------------------------- tags

TAGS = {}  # slug -> tag record


def tag(name, slug, description="", internal=False):
    TAGS[slug] = {
        "id": oid("tag:" + slug), "name": name, "slug": slug,
        "description": description or None,
        "visibility": "internal" if internal else "public",
        "created_at": DATE, "updated_at": DATE,
    }


# Type tags (always the first tag)
for name, slug in [("Place", "place"), ("Issue", "issue"), ("Person", "person"), ("Ephemera", "ephemera")]:
    tag(name, slug)

# Areas (Places). Description = the area summary in the map key.
tag("Area A", "area-a", "Sample area summary: one or two sentences on this part of the neighborhood and what connects the places in it.")
tag("Area B", "area-b", "Sample area summary for a second area, to test the map key with more than one column.")

# Issues sections. Description = the section overview.
tag("Housing", "section-housing", "Sample overview of the Housing section: three or four sentences on what it covers, why it matters to the neighborhood, and what to look for in the events below. Written in the tag's description field.")
tag("Development", "section-development", "Sample overview of the Development section, to test a second section and the filters.")
tag("Community", "section-community", "Sample overview of the Community section.")

# People categories
tag("Activists", "group-activists")
tag("Artists", "group-artists")       # deliberately has no posts: the theme should hide empty filters
tag("Residents", "group-residents")

# Ephemera item types
tag("Flyer", "kind-flyer")
tag("Clipping", "kind-clipping")
tag("Letter", "kind-letter")          # deliberately has no posts

# Decades
for d in ["1920s", "1960s", "1970s", "1990s"]:
    tag(d, "decade-" + d)

# Internal tags
tag("#has-clips", "hash-has-clips", internal=True)
tag("#unlisted", "hash-unlisted", internal=True)
for n in [1, 2, 3]:
    tag(f"#pin-{n}", f"hash-pin-{n}", internal=True)

# ---------------------------------------------------------------------- posts

POSTS = []
POSTS_TAGS = []
LINK_PREFIX = {"place": "place-", "person": "person-", "issue": "issue-"}


def post(title, slug, html, tags=(), *, kind=None, page=False, status="published",
         excerpt=None, image_url=None, image_alt=None, image_caption=None,
         featured=False, link=True, order=0, lexical=None):
    """Add a post or page. For place/person/issue posts, also create the link tag."""
    pid = oid("post:" + slug)
    POSTS.append({
        "id": pid, "title": title, "slug": slug, "html": html,
        "type": "page" if page else "post", "status": status, "visibility": "public",
        "featured": featured, "custom_excerpt": excerpt,
        "feature_image": image_url, "feature_image_alt": image_alt,
        "feature_image_caption": image_caption,
        "published_at": f"2026-12-01T12:{order:02d}:00.000Z" if status == "published" else None,
        "created_at": DATE, "updated_at": DATE,
    })
    if lexical:
        POSTS[-1]["lexical"] = lexical  # Ghost uses this instead of converting the HTML
    if kind in LINK_PREFIX and link:
        # Every place, person and event has a link tag, and carries it itself as well:
        # one tag then connects both sides, and the theme can find the profile from the tag.
        own = LINK_PREFIX[kind] + slug
        tag(title, own)
        tags = list(tags) + ([own] if own not in tags else [])
    for i, t in enumerate(tags):
        POSTS_TAGS.append({"id": oid(f"pt:{slug}:{t}"), "post_id": pid, "tag_id": oid("tag:" + t), "sort_order": i})
    return pid


# -- media used below
tone_a = tone("sample-clip-a.wav", 4, 440)
tone_b = tone("sample-clip-b.wav", 3, 523)
photo = lambda n, label: image(n, 2400, 1600, label)  # noqa: E731

# ----- Places (first tag Place, then area, then pin, then links)
post("Sample Corner", "sample-corner",
     h2("The story") + text(420, 0)
     + figure(photo("sample-corner-now.jpg", "Place: now photo"), 2400, 1600, "Sample photo of the corner today", "Sample photo, today. Photo: FMP sample")
     + clip(tone_a, "Sample Person One on Sample Corner", "Sample Person One", 2025, "0:04")
     + h2("By the numbers")
     + numbers([("Population", "2,140"), ("Housing units", "1,020"), ("Median rent", "$1,850"), ("Jobs", "3,400")],
               "Source: sample figures for development, not real data")
     + h2("Standing here today")
     + bullet_list(["Sample building · housing · built 1912", "Sample hall · community use · built 1931", "Sample shop · retail · built 1968"])
     + details([("Sources", "Sample source list"), ("Credit", "Photos: FMP sample")]),
     ["place", "area-a", "hash-pin-1", "person-sample-person-one", "issue-1965-sample-housing-event"],
     kind="place", excerpt="Sample one-line summary of this place and why it matters, shown in the map key.",
     image_url=photo("sample-corner-then.jpg", "Place: then photo"), image_alt="Sample photo of the corner in the past",
     image_caption="Sample photo, then. Photo: FMP sample", order=1)

post("Example Hall", "example-hall",
     h2("The story") + text(120, 4),
     ["place", "area-a", "hash-pin-2"],
     kind="place", excerpt="A deliberately minimal place: short story, no photo, no numbers, no clip.", order=2)

post("Test Garden", "test-garden",
     h2("The story") + text(300, 2)
     + h2("By the numbers")
     + numbers([("Population", "860"), ("Housing units", "410"), ("Median rent", "$1,620"), ("Jobs", "95")],
               "Source: sample figures for development, not real data")
     + details([("Credit", "Photo: FMP sample")]),
     ["place", "area-b", "hash-pin-3", "issue-1921-sample-early-event"],
     kind="place", excerpt="Sample summary of a place in the second area.",
     image_url=photo("test-garden.jpg", "Place: Test Garden"), image_alt="Sample photo of a garden", order=3)

post("Sample Tour Stop", "sample-tour-stop",
     p("A sample future walking-tour stop. It carries #unlisted, so it must not appear in the map key, lists or menus, while its own address still works."),
     ["place", "area-b", "hash-unlisted"],
     kind="place", link=False, excerpt="Unlisted sample: should be hidden from every list.", order=4)

# ----- Events (title starts with the year and a colon)
post("1921: Sample early event", "1921-sample-early-event",
     text(350, 1)
     + gallery([(photo(f"early-event-{i}.jpg", f"Event photo {i}"), 2400, 1600, f"Sample event photo {i}") for i in (1, 2, 3)],
               "Sample gallery caption. Photos: FMP sample")
     + details([("Date", "Spring 1921 (sample)"), ("Sources", "Sample source")]),
     ["issue", "section-development", "decade-1920s", "place-test-garden"],
     kind="issue", excerpt="Sample one-line summary of what happened, shown on the timeline.",
     image_url=photo("early-event.jpg", "Event: lead photo"), image_alt="Sample lead photo of an early event", order=5)

post("1965: Sample housing event", "1965-sample-housing-event",
     text(600, 3)
     + gallery([(photo(f"housing-event-{i}.jpg", f"Event photo {i}"), 2400, 1600, f"Sample photo {i}") for i in (1, 2, 3, 4, 5)])
     + clip(tone_b, "Remembering the sample event", "Sample Person One", 2025, "0:03")
     + details([("Date", "June 1965 (sample)"), ("Sources", "Sample sources"), ("Credit", "Photos: FMP sample")]),
     ["issue", "section-housing", "section-community", "decade-1960s", "place-sample-corner", "person-sample-person-one"],
     kind="issue", excerpt="Sample summary of an event in two sections, with a gallery and a clip.",
     image_url=photo("housing-event.jpg", "Event: lead photo"), image_alt="Sample lead photo of a housing event", order=6)

post("1998: Sample text-only event", "1998-sample-text-only-event",
     text(200, 5),
     ["issue", "section-community", "decade-1990s"],
     kind="issue", excerpt="A deliberately minimal event: text only, no photo, no clip.", order=7)

# ----- People (excerpt is always "years · role")
post("Sample Person One", "sample-person-one",
     text(250, 2)
     + h2("In their words")
     + clip(tone_a, "On growing up near Sample Corner", "Sample Person One", 2025, "0:04")
     + clip(tone_b, "On the 1965 sample event", "Sample Person One", 2025, "0:03")
     + details([("Interviewed", "2025 (sample)"), ("Credit", "Portrait: FMP sample")]),
     ["person", "group-activists", "decade-1960s", "decade-1970s", "place-sample-corner",
      "issue-1965-sample-housing-event", "hash-has-clips"],
     kind="person", excerpt="1930–2010 · Community organizer", featured=True,
     image_url=image("person-one.jpg", 1600, 2000, "Portrait"), image_alt="Sample portrait", order=8)

post("Sample Person Two", "sample-person-two",
     text(160, 6),
     ["person", "group-residents"],
     kind="person", excerpt="b. 1955 · Resident", order=9)

# ----- Ephemera (first tag Ephemera, then item type, then decade)
post("Sample block party flyer", "sample-block-party-flyer",
     h2("About this item") + text(110, 0)
     + h2("Text on the item")
     + "<blockquote>BLOCK PARTY · SATURDAY · MUSIC, FOOD AND GAMES · ALL WELCOME (sample transcription)</blockquote>"
     + gallery([(image("flyer-back.jpg", 1700, 2200, "Scan: back", "scan"), 1700, 2200, "Back of the sample flyer")], "Back")
     + details([("Date", "circa 1972 (sample)"), ("From the collection of", "Sample collection"),
                ("Credit", "Scanned by FMP, shared with permission (sample)")]),
     ["ephemera", "kind-flyer", "decade-1970s", "place-sample-corner"],
     excerpt="Sample flyer with a transcription and a back page.",
     image_url=image("flyer-front.jpg", 1700, 2200, "Scan: flyer front", "scan"),
     image_alt="Sample flyer announcing a block party with music, food and games", order=10)

post("Sample newspaper clipping", "sample-newspaper-clipping",
     h2("About this item") + text(70, 3)
     + details([("Date", "1965 (sample)"), ("From the collection of", "Sample archive"), ("Credit", "Sample credit line")]),
     ["ephemera", "kind-clipping", "decade-1960s", "issue-1965-sample-housing-event"],
     image_url=image("clipping.jpg", 2200, 1500, "Scan: clipping", "scan"),
     image_alt="Sample newspaper clipping", order=11)

# ---------------------------------------------------------------------- pages

# Homepage: the excerpt is the mission line; the text is the overview; a quote in the
# editor's second quote style (kg-blockquote-alt) becomes the pull quote.
HOME_OVERVIEW = "Sample overview: oral histories, photographs and records of the neighborhood, gathered with residents and organized by place, by moment, by person, and in a scrapbook of things people kept."
HOME_QUOTE = "A sample line from one of the interviews goes here. — Sample Person One"
post("Homepage", "homepage",
     p(HOME_OVERVIEW) + f'<blockquote class="kg-blockquote-alt">{HOME_QUOTE}</blockquote>',
     lexical=lexical_page([HOME_OVERVIEW], HOME_QUOTE),
     page=True, excerpt="Sample mission: one or two sentences on why the project exists, whose stories it keeps, and who it is for.",
     image_url=image("hero.jpg", 2400, 1350, "Homepage hero image"), image_alt="Sample hero image", order=20)

post("Places", "places",
     p("Sample intro: the neighborhood, place by place. Find a number on the map, then read its story below."),
     page=True, excerpt="The neighborhood, place by place",
     image_url=image("map.jpg", 2400, 1500, "", "map"), image_alt="Sample map with three numbered pins in two areas",
     image_caption="Sample map for development. The real map credits: © OpenStreetMap contributors", order=21)

post("Issues", "issues",
     p("Sample intro: what happened to the neighborhood, in order. Choose a section to read its overview."),
     page=True, excerpt="What happened, and when",
     image_url=photo("door-issues.jpg", "Door: Issues"), order=22)

post("People", "people",
     p("Sample intro: residents, organizers, artists and business owners who shaped the neighborhood."),
     page=True, excerpt="The voices of the neighborhood",
     image_url=photo("door-people.jpg", "Door: People"), order=23)

post("Ephemera", "ephemera",
     p("Sample intro: a digital scrapbook of flyers, posters, tickets, letters, clippings and snapshots.")
     + h2("Have something to add?")
     + p('Old flyers, photos or letters? We can scan them and give them straight back. <a href="/support/">Share your story</a>.'),
     page=True, excerpt="The digital scrapbook",
     image_url=photo("door-ephemera.jpg", "Door: Ephemera"), order=24)

post("Events", "events",
     p("Sample intro: walks, workshops and screenings. Updated as new events are added.")
     + p("<strong>Jan 15</strong> · Sample walking tour · Sample venue · 10:00<br>One line about the event.")
     + p("<strong>Feb 05</strong> · Sample workshop · Sample library · 18:00<br>One line about the event.")
     + p("<strong>Mar 12</strong> · Sample screening · Sample hall · 19:00<br>One line about the event."),
     page=True, excerpt="Jan 15 · Sample walking tour · Sample venue", order=25)

post("About", "about",
     h2("About the project") + text(260, 1)
     + h2("Team") + bullet_list(["Team member · Project lead", "Team member · Interviews", "Team member · Research and data", "Team member · Website"])
     + h2("Partners") + p("bitsandflow, plus sample community partners and funders.")
     + h2("Get involved") + p('<a href="/support/">Support us</a> · <a href="/support/">Share your story</a>'),
     page=True, image_url=photo("about.jpg", "About image"), order=26)

post("Support us", "support",
     p("Sample text: two or three sentences on what a gift makes possible, from recording interviews to keeping the archive online.")
     + button("Donate", "#donate")
     + h2("Volunteer") + p("One sample line on how to take part.")
     + h2("Share your story") + p("One sample line on how to share a story or an item.")
     + h2("Newsletter") + p("One sample line on the newsletter.")
     + p("<em>Sample nonprofit / EIN line.</em>"),
     page=True, order=27)

# ---------------------------------------- snippet sources (draft pages)
# Ghost cannot import snippets. Open each of these drafts, select all of its
# body, and save it as a snippet with the name in the title (see README.md).

SNIPPETS = {
    "FMP · New place": h2("The story") + p("[Write the story here: about 300–700 words.]")
        + figure(photo("snippet-now-photo.jpg", "Replace: now photo"), 2400, 1600, "[Describe the photo]", "[Credit]")
        + clip(tone_a, "[Clip title]", "[Speaker]", "[year]", "[length]")
        + h2("By the numbers") + numbers([("Population", "—"), ("Housing units", "—"), ("Median rent", "—"), ("Jobs", "—")], "Source: [name, year]")
        + h2("Standing here today") + bullet_list(["[Building name] · [use] · built [year]"])
        + details([("Sources", "[sources]"), ("Credit", "[credit]")]),
    "FMP · New event": p("[Write the story here: about 300–800 words.]")
        + gallery([(photo("snippet-gallery.jpg", "Replace: gallery photo"), 2400, 1600, "[Describe the photo]")], "[Caption and credit]")
        + clip(tone_a, "[Clip title]", "[Speaker]", "[year]", "[length]")
        + details([("Date", "[exact date]"), ("Sources", "[sources]"), ("Credit", "[credit]")]),
    "FMP · New person": p("[Write the bio here: about 150–400 words.]")
        + h2("In their words") + clip(tone_a, "[Clip title]", "[Speaker]", "[year]", "[length]")
        + details([("Interviewed", "[date]"), ("Credit", "[credit]")]),
    "FMP · New item": h2("About this item") + p("[What it is, where it came from, what it tells us: about 50–150 words.]")
        + h2("Text on the item") + "<blockquote>[Type out what the item says.]</blockquote>"
        + details([("Date", "[date]"), ("From the collection of", "[name or organization]"), ("Credit", "[credit]")]),
    "FMP · By the numbers": h2("By the numbers") + numbers([("Population", "—"), ("Housing units", "—"), ("Median rent", "—"), ("Jobs", "—")], "Source: [name, year]"),
    "FMP · Details": details([("Date", "[date]"), ("From the collection of", "[name or organization]"), ("Credit", "[credit]"), ("Source", "[source]")]),
    "FMP · Clip": clip(tone_a, "[Clip title]", "[Speaker]", "[year]", "[length]"),
}
for i, (name, html) in enumerate(SNIPPETS.items()):
    slug = "snippet-source-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    post(f"Snippet source: {name}", slug, html, page=True, status="draft", order=40 + i)


# --------------------------------------------------------------------- checks

class TagBalance(HTMLParser):
    VOID = {"img", "br", "hr", "source", "input", "meta", "link"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, t, a):
        if t not in self.VOID:
            self.stack.append(t)

    def handle_endtag(self, t):
        if not self.stack or self.stack[-1] != t:
            self.errors.append(f"unexpected </{t}>")
        else:
            self.stack.pop()


def check():
    errors = []
    slugs = [x["slug"] for x in POSTS]
    if len(slugs) != len(set(slugs)):
        errors.append("duplicate post slugs")
    tag_ids = {t["id"]: t for t in TAGS.values()}
    families = ("area-", "section-", "group-", "kind-", "decade-", "place-", "person-", "issue-", "hash-")
    for t in TAGS.values():
        if t["slug"] not in ("place", "issue", "person", "ephemera") and not t["slug"].startswith(families):
            errors.append(f"tag {t['slug']}: unknown prefix")
        if t["description"] and len(t["description"]) > 500:
            errors.append(f"tag {t['slug']}: description over 500 characters")
    for x in POSTS:
        mine = sorted((pt for pt in POSTS_TAGS if pt["post_id"] == x["id"]), key=lambda pt: pt["sort_order"])
        for pt in mine:
            if pt["tag_id"] not in tag_ids:
                errors.append(f"{x['slug']}: tag id {pt['tag_id']} does not exist")
        if x["type"] == "post":
            first = tag_ids.get(mine[0]["tag_id"], {}).get("slug") if mine else None
            if first not in ("place", "issue", "person", "ephemera"):
                errors.append(f"{x['slug']}: first tag must be the type, got {first}")
            if first == "issue" and not re.match(r"^\d{4}: ", x["title"]):
                errors.append(f"{x['slug']}: event title must start with 'YYYY: '")
            if first == "person" and x["custom_excerpt"] and " · " not in x["custom_excerpt"]:
                errors.append(f"{x['slug']}: person excerpt must be 'years · role'")
            unlisted = any(tag_ids[pt["tag_id"]]["slug"] == "hash-unlisted" for pt in mine)
            if first in LINK_PREFIX and not unlisted:
                own = LINK_PREFIX[first] + x["slug"]
                if own not in TAGS:
                    errors.append(f"{x['slug']}: missing link tag {own}")
                elif not any(tag_ids[pt["tag_id"]]["slug"] == own for pt in mine):
                    errors.append(f"{x['slug']}: must carry its own link tag {own}")
        if x["custom_excerpt"] and len(x["custom_excerpt"]) > 300:
            errors.append(f"{x['slug']}: excerpt over 300 characters")
        bal = TagBalance()
        bal.feed(x["html"])
        if bal.errors or bal.stack:
            errors.append(f"{x['slug']}: unbalanced HTML {bal.errors or bal.stack}")
        for ref in re.findall(r"__GHOST_URL__/content/(images|media)/fmp-sample/([\w.-]+)", x["html"] + (x["feature_image"] or "")):
            if ref[1] not in (IMAGES if ref[0] == "images" else MEDIA):
                errors.append(f"{x['slug']}: missing file {ref[1]}")
    return errors


def main():
    errors = check()
    if errors:
        print("Sample content has problems:\n  " + "\n  ".join(errors))
        sys.exit(1)
    data = {"db": [{"meta": {"exported_on": 1796342400000, "version": "6.0.0"},
                    "data": {"posts": POSTS, "tags": list(TAGS.values()), "posts_tags": POSTS_TAGS}}]}
    OUT.mkdir(exist_ok=True)
    (OUT / "fmp-sample-content.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    with zipfile.ZipFile(OUT / ZIP_NAME, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("fmp-sample-content.json", json.dumps(data, ensure_ascii=False))
        for name, b in IMAGES.items():
            z.writestr(f"{IMG_DIR}/{name}", b)
        for name, b in MEDIA.items():
            z.writestr(f"{MEDIA_DIR}/{name}", b)
    posts = [x for x in POSTS if x["type"] == "post"]
    pages = [x for x in POSTS if x["type"] == "page" and x["status"] == "published"]
    drafts = [x for x in POSTS if x["status"] == "draft"]
    size = (OUT / ZIP_NAME).stat().st_size / 1024
    print(f"OK: {len(posts)} posts, {len(pages)} pages, {len(drafts)} snippet sources, {len(TAGS)} tags, "
          f"{len(IMAGES)} images, {len(MEDIA)} audio files")
    print(f"Wrote {OUT / ZIP_NAME} ({size:.0f} KB)")


if __name__ == "__main__":
    main()
