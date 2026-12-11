# Fenway Memory Project: Site Structure

*Draft 11/12/2026, updated 12/3/2026. Covers structure and content only. Features like AR, player extras and synced transcripts are parked (see `FMP-ghost-site-brief.md` §5).*

*This is the top-level structure. Subcategories within each section and more detail on what each piece of content looks like will be added next (see §5, Coming next).*

> **Ground rule: everything is done in the Ghost editor.** Someone who isn't technical must be able to add and update every part of the site. All text, images, audio, numbers and links are entered in Ghost admin: posts, pages, tags, snippets and settings. Nothing an editor needs to change lives in theme code or a separate data file. Step-by-step instructions for editors: [`MANUAL.md`](MANUAL.md).
>
> **Text first.** Ghost is at its best with writing, so the stories carry the site: photos, scans and clips support the text rather than replace it. Heavy media (video) lives on Vimeo and is embedded.

---

## 1. Sitemap

```
fenwaymemoryproject.org
│
├── Home ─────────────── overview, mission, key facts, four doors in
│
├── Places ───────────── static map with numbered pins + key grouped by area
│     └── Place profile     story + photos + audio, census data, current buildings
│
├── Issues ───────────── scrollable timeline of what happened to the neighborhood
│     ├── Section view      Housing, Development, Community…: overview text + filtered timeline
│     └── Event story       year, story, photo gallery, clip, links to places/people
│
├── People ───────────── "book" of notable people (photo grid)
│     └── Person profile    portrait, bio, clip, links to places/events
│
├── Ephemera ─────────── digital scrapbook of scans (flyers, letters, clippings, photos…)
│     └── Item page         large scan, description, details, links to places/people/events
│
├── Events ───────────── simple list of upcoming events, updated by hand
├── About and team ───── longer project story, team (by role), partners
│
└── Support us ───────── donate, volunteer, share your story, newsletter
                          (in the smaller menu links, see below)
```

**Header:** the logo on the left and a **three-line (☰) menu button** on the right. The same button is used on phones and desktop. Tapping it opens the full menu, and it turns into an ✕ to close:
- Main links: Home · Places · Issues · People · Ephemera · Events · About and team
- Smaller links: Support us (in deep green, so it stays easy to find) · Contact · Share your story · bitsandflow.com

*Proposal (open):* About and team and Support us have swapped places compared with the first draft. About moves up into the main links and Support us becomes a smaller link. Support stays reachable from the homepage Donate banner and the footer. See §5.

**How it's built:** the menu links are edited in Ghost admin under Settings → Navigation, with no code. The main links are Ghost's **primary navigation** and the smaller links its **secondary navigation**. The open/close toggle is a small piece of theme code. Many official Ghost themes already include one.

**Footer:** About and team · Support us · Partner: bitsandflow · Contact · Social links

### Look and feel (draft)
Minimalist and editorial, modeled on the [La MaMa archive/about pages](https://lamama.org/la-mama-archive/), with green used only as an accent.

| Element | Choice |
|---|---|
| Page | White background, near-black text (`#151515`), muted gray for body copy (`#6E6E6A`) |
| Lines | Thin 1px rules (`#E3E3DF`) instead of boxes or cards. A solid black rule under the header and above the footer |
| Headings | Small, uppercase, letter-spaced section labels ("OUR MISSION", "IN THEIR WORDS") |
| Images | Large and dominant. Image on one side and text offset on the other (asymmetric, like La MaMa) |
| **Logo green** | **`#3EA547`**, sampled from the logo image the project lead shared (confirm against the original `.eps`). Used for the logo block, quote marks, the timeline line and dots, play buttons, link underlines, and map pins |
| Deep green | **`#2B7A32`** for small green text and the Donate button. The logo green is too light for small text on white (≈3:1 contrast); the deep green passes (≈5:1) |
| Pull quotes | Large green quote mark + uppercase quote + attribution, as on La MaMa |
| Font | A clean grotesk (mockup uses Archivo). Final pick still open |
| Menu | Three-line icon that animates into an ✕. Large uppercase links; the current page is shown in green |

---

## 2. How the content fits together in Ghost

Ghost has **no custom fields**. Every piece of information has to fit one of Ghost's built-in fields, and **tags do most of the work**: they say what a post is, which section it belongs to and what it connects to. The theme can only sort, filter and connect what is tagged consistently, so these rules matter more than anything in the theme.

**The one rule to remember:** if the site needs to *sort, filter or connect* by something, it must be a **tag** (or, for years, the title). If it's only *shown* on the page, it can live in the body text.

### The shape of the data

Four kinds of **posts** (one per place, event, person or scanned item). **Grouping tags** sort them into sections. **Link tags** connect them to each other.

```mermaid
flowchart LR
  subgraph G["Grouping tags (sort and filter)"]
    A["Area<br/>area-…"]
    S["Issues section<br/>section-…"]
    C["People category<br/>group-…"]
    K["Item type<br/>kind-…"]
    D["Decade<br/>decade-…"]
  end
  subgraph P["Posts (one per profile or item)"]
    PL["Place"]
    EV["Event"]
    PE["Person"]
    EP["Ephemera item"]
  end
  PL --> A
  EV --> S
  EV --> D
  PE --> C
  PE -. optional .-> D
  EP --> K
  EP --> D
  EV -. links to .-> PL
  EV -. links to .-> PE
  PE -. links to .-> PL
  EP -. links to .-> EV
```

Solid arrows: every post of that kind carries that tag. Dashed "links to": a link tag on one post (`place-…`, `person-…`, `issue-…`) pointing at another post, which then shows the connection back automatically. Ephemera items can link to places, people and events alike.

### The built-in fields we use

| Field | Where in Ghost | What we use it for |
|---|---|---|
| **Title** | Top of the editor | Name of the place, person, event or item. Events start with the year and a colon ("1965: Title") so the timeline can sort by it |
| **URL** (slug) | Post settings | Short address, e.g. `/firstname-lastname/`. Must match the post's connection tag (rule 3 below) |
| **Excerpt** | Post settings (up to 300 characters) | The one-line summary on cards, the map key and the timeline. For people: "years · role" |
| **Feature image** (+ alt text, caption) | Top of the editor | Main photo, portrait or scan |
| **Body** | The editor | Story, photo galleries, audio clips, details block |
| **Tags** | Post settings | Type, section, area, decade, connections, behavior flags (rules below) |
| **Featured** | Post settings | Picks the "Featured voice" on the homepage |
| **Tag description + image** | Tags screen (description up to 500 characters) | Overview text for Issues sections and areas |
| *Publish date* | *Post settings* | *Not used for history.* Ghost may not accept pre-1970 dates; historical dates go in the title, a decade tag and the details block |

### Tag rules

Every tag has a **name** (what visitors see, e.g. "West Fens") and a **slug** (the code the theme reads, e.g. `area-west-fens`). Ghost makes the slug from the name; edit it to add the prefix.

1. **The first tag is the type:** `place`, `issue`, `person` or `ephemera`. Ghost treats the first tag as the post's *primary tag*, and the theme uses it to pick the layout and the breadcrumb, so nobody has to choose a template.
2. **Every other tag family has its own prefix**, so the theme can tell them apart:

   | Family | Slug pattern | Example (name → slug) | Used on |
   |---|---|---|---|
   | Area | `area-…` | West Fens → `area-west-fens` | Places (groups the map key) |
   | Issues section | `section-…` | Housing → `section-housing` | Events (one or more) |
   | People category | `group-…` | Artists → `group-artists` | People |
   | Ephemera item type | `kind-…` | Flyer → `kind-flyer` | Ephemera |
   | Decade | `decade-…` | 1970s → `decade-1970s` | Events, Ephemera, People (browse by era) |
   | Link to a place | `place-…` | → `place-` + the place's URL | Events, People, Ephemera |
   | Link to a person | `person-…` | → `person-` + the person's URL | Places, Events, Ephemera |
   | Link to an event | `issue-…` | → `issue-` + the event's URL | Places, People, Ephemera |

3. **Link tags match profile addresses, and the profile carries its own.** When a profile is created, its link tag is created with it: the person at `/firstname-lastname/` gets `person-firstname-lastname`. The tag goes **on the profile itself** (as its last tag) and on every post that mentions that person. Each profile page then shows everything carrying its tag, and every post shows the profiles it mentions ("Connected"). Ghost's templates can't cut the prefix off a tag, so the profile carrying its own tag is how the theme finds it.
4. **Internal tags (starting with `#`) switch behavior on and off.** Visitors never see them:
   - `#unlisted`: kept out of every list, URL still works (e.g. future AR tour stops)
   - `#has-clips`: shows the headphones icon on the People grid
   - `#pin-3`: the place's number on the map
5. **Use only tags from the master list.** Keep one list of approved tags (a tab in the content sheet). A typo creates a second tag ("Housing" vs. "housing ") and splits the content.
6. **Write tag names properly.** They appear on the site: "West Fens", not "west fens".

### What goes where, by content type

**Place**
| Information | Goes in |
|---|---|
| Name | Title |
| One-line summary (map key) | Excerpt |
| Area | `area-…` tag |
| Map number | `#pin-N` internal tag |
| Then/now photo | Feature image, more photos in a gallery |
| Story, clip | Body |
| Buildings standing today | Details block |
| Numbers (data panel) | `FMP · By the numbers` snippet in the body |
| Connections | `person-…`, `issue-…` tags |

*How the Places page is built from this:* every post tagged `Place` is one entry. Its **area tag** (e.g. Area A → `area-a`) decides which column it sits in. The column heading and area summary are that tag's **name** and **description**. Inside a column, entries are ordered by their `#pin-N` number, showing the title and the excerpt. Adding a place is one new post with two tags; the key updates itself.

**Event (Issues)**
| Information | Goes in |
|---|---|
| Year | Start of the title ("1965: …") + `decade-…` tag |
| One-line summary (timeline) | Excerpt |
| Section(s) | `section-…` tags, one or more |
| Lead photo | Feature image |
| Story, gallery, clip | Body |
| Where and who | `place-…`, `person-…` tags |

**Person**
| Information | Goes in |
|---|---|
| Name | Title |
| Years and role (grid card) | Excerpt, always as "19XX–19XX · Role" |
| Category | `group-…` tag |
| Portrait | Feature image |
| Bio, interview clips | Body |
| Has clips | `#has-clips` internal tag |
| Era | `decade-…` tags (optional) |
| Connections | `place-…`, `issue-…` tags |

**Ephemera item**
| Information | Goes in |
|---|---|
| Title | Title |
| Item type | `kind-…` tag |
| Date | `decade-…` tag (for sorting); exact date in the details block |
| Scan | Feature image (front); more pages in a gallery |
| Description, text on the item | Body, plus alt text on the image |
| From the collection of, credit | Details block |
| Connections | `place-…`, `person-…`, `issue-…` tags |

**Issues sections and areas** are tags, not posts: name, prefixed slug, and the **description** as the overview text (optionally an image).

**Home, Events, About and Support** are plain Ghost pages, written in the editor. They need no tags.

### Example: how each post looks in Ghost

Made-up placeholders, to show the format. Tags are listed as they're typed in Ghost (names), with the slugs underneath.

**Event**
```
Title          1965: Example event title
URL            /1965-example-event/
Excerpt        One sentence on what happened and why it mattered.
Feature image  Lead photo (alt text: what the photo shows)
Tags           Issue, Housing, 1960s, Example Corner, Firstname Lastname, 1965: Example event title
  (slugs)      issue, section-housing, decade-1960s, place-example-corner, person-firstname-lastname, issue-1965-example-event
Body           Story → photo gallery → audio clip → details block
```

**Person**
```
Title          Firstname Lastname
URL            /firstname-lastname/
Excerpt        19XX–19XX · Community organizer
Feature image  Portrait (alt text)
Tags           Person, Activists, 1960s, 1970s, Example Corner, #has-clips, Firstname Lastname
  (slugs)      person, group-activists, decade-1960s, decade-1970s, place-example-corner, hash-has-clips, person-firstname-lastname
Body           Bio → interview clips → details block
Link tag       person-firstname-lastname (created with the profile; on this post and on every post that mentions them)
```

**Place**
```
Title          Example Corner
URL            /example-corner/
Excerpt        One line on this place and why it matters (shown in the map key).
Feature image  Then/now photo
Tags           Place, West Fens, #pin-3, Example Corner
  (slugs)      place, area-west-fens, hash-pin-3, place-example-corner
Body           Story → audio clip → details block (buildings standing today)
Link tag       place-example-corner (on this post and on every post that mentions it)
```

**Ephemera item**
```
Title          Example flyer title
URL            /example-flyer-title/
Excerpt        (optional) One line on what it is.
Feature image  Scan, front (alt text: what it shows and says)
Tags           Ephemera, Flyer, 1970s, Example Corner
  (slugs)      ephemera, kind-flyer, decade-1970s, place-example-corner
Body           About this item → text on the item → back of the scan → details block
```

**Details block** (the same snippet at the end of every post, lines left out when they don't apply)
```
Date                     circa 1972
From the collection of   Name or organization
Credit                   Scanned by FMP, shared with permission
Source                   Interview, 2025
```

### The details block
Information with no field of its own (exact dates, credits, "from the collection of", the buildings list) goes in a short list at the end of the body, **always in the same format**. It comes from the `FMP · Details` snippet (below), so every post uses the same format. Visitors see it as the details list. The theme can style it but can't sort by it.

### Snippets: ready-made blocks for editors

A Ghost **snippet** is a saved group of blocks that anyone can drop into a post from the editor (type `/` and the snippet's name). Snippets are how the site stays consistent without anyone touching code: every new post starts from the same skeleton, and repeated parts (numbers, details, clips) always come out in the same format.

| Snippet | What it puts in the post | Used for |
|---|---|---|
| `FMP · New place` | The whole body skeleton: story, clip, By the numbers, buildings today, details | Every new place |
| `FMP · New event` | Story, photo gallery, clip, details | Every new event |
| `FMP · New person` | Bio, interview clips, details | Every new person |
| `FMP · New item` | About this item, text on the item, extra pages, details | Every new ephemera item |
| `FMP · By the numbers` | The numbers row (four figures and a source line) | Place profiles |
| `FMP · Details` | A "Details" heading and a bulleted list (date, collection, credit, source) | Any post |
| `FMP · Clip` | An audio block plus a caption line (speaker, year recorded, length) | Any profile |

**How they're made:** the website team builds each snippet once in the Ghost editor and saves it. Editors only ever insert them.

**Important for upkeep:** a snippet is *copied* into a post. Changing a snippet later does not change posts that already used it. So snippets only set the **structure**; the **look** (fonts, spacing, the green numbers) comes from the theme's CSS. That way the design can be changed once, in one place, and every post follows.

**By the numbers:** the one snippet with a little code in it, because the numbers have to sit in a row. It's an HTML block that looks like this, and editors only replace the dashes and, if needed, the words after them:

```html
<div class="fmp-numbers">
  <p><strong>—</strong> Population</p>
  <p><strong>—</strong> Housing units</p>
  <p><strong>—</strong> Median rent</p>
  <p><strong>—</strong> Jobs</p>
  <p class="fmp-source">Source: U.S. Census Bureau, American Community Survey, year</p>
</div>
```

The theme turns `fmp-numbers` into the row of large green figures from the wireframe. If someone breaks the block by mistake, only that block shows plain text. The rest of the page is unaffected. The figures themselves come from the data-collection side of the project.


### The content sheet
The content team's sheet should use these same columns, one tab per content type plus a tab for the master tag list. Then entering content in Ghost is copying across. With the Publisher plan, the sheet could later be imported in bulk through Ghost's Admin API instead of typed in by hand.

### Where the oral-history clips go (decided)
Clips are embedded directly in the page they belong to:
- **Mostly People:** a clip goes on the profile of the person speaking or being discussed.
- **Places or Issues** when the clip is mainly about a location or an event.

A clip that fits more than one page can be added to each of them. Track them in a simple **clip inventory**: one row per clip, covering who, what it covers, which page it goes on, and consent. See the brief §4.

---

## 3. Page by page

*The exact content on each page (every piece, its type, length, where it goes in Ghost and who provides it) is listed in [`FMP-content-by-page.md`](FMP-content-by-page.md).*

### Home
- **Purpose:** explain the project in seconds and send people into one of the four sections.
- **Layout:** hero (photo/video, name, one-line mission) → mission and key facts → four big cards (Places / Issues / People / Ephemera) → featured story + next event → support banner.
- **Built with:** a homepage template that takes **all its text and images from Ghost**, so nothing on the homepage needs code to change:
  - **Mission:** the *Homepage* page's excerpt. **Hero image and overview:** its feature image and text; a quote in the editor's second quote style becomes the pull quote.
  - **The four doors:** the Places, Issues, People and Ephemera pages (each page's feature image and excerpt).
  - **Featured voice:** whichever person post is marked *Featured*.
  - **Next event:** the excerpt of the Events page.
  - ✅ Fully doable.

### Places (map)
- **Purpose:** explore the Fenway geographically.
- **v1 (decided direction): a static map, not interactive.** One image of the Fenway with **numbered pins**. The pins aren't clickable. The content is organized around the map instead:
  - **Layout:** short intro → map image with numbered pins and faint area outlines → a **numbered key** underneath, grouped by area.
  - **Each area** has a heading and a one- or two-sentence summary.
  - **Each key entry** has the pin number, the place name and a one-line summary, and links to the place profile. The numbers on the map match the key.
- **Built with:**
  - **The map** is a single image, made once in any design tool (Canva, Figma, Illustrator) with the pins and area outlines drawn on. Base it on an OpenStreetMap-style map, which is free to use with a credit line ("© OpenStreetMap contributors"). Avoid Google Maps screenshots, since their terms don't allow it. An illustrated map in the project's style is also an option.
  - **The key** can be written by hand on the Places page in the Ghost editor (no code). Or the theme can build it automatically from all `place` posts, grouped by their area tag, with each post's **excerpt** as the one-line summary.
  - **The map image is the Places page's feature image**, so a new version is swapped in from the editor.
  - **Adding a place** means one new post (the key updates itself) and a new pin on the map image. Keep the original design file so the image is easy to update, and never reuse a pin number.
- **What each place needs:** number, name, area, one-line summary, a spot on the map, and later a full profile.
- ✅ **Easy.** No map library and no data work for v1.
- **Later, step by step:**
  1. Show each pin's summary on hover (a little theme code, still no map library).
  2. Fully interactive map: a free mapping library (**Leaflet**) inside a theme page, with clickable pins and, if wanted, areas shaded by census data (boundary files from the Census Bureau's TIGER/Line files).
- ⚠️ **Still to decide:**
  - **What is a "place"?** Pins suit specific spots (a street corner, a building, a park). The areas group them. The areas could follow the neighborhood's own divisions (e.g. East Fens, West Fens) or census areas if numbers are shown per area.
  - **Census data** isn't published per block. Most detailed figures (American Community Survey) are by **block group**, so any numbers would sit at the area level, not per pin.

### Place profile
- **Layout:** title → pin number + area → then/now photo → story text + audio clip → **data panel** (e.g. population, housing units, rent, jobs + small chart) → current buildings (name, use, year built) → connected people and events.
- **Built with:** a Ghost post (story, photos, audio are built-in blocks).
- **The data panel (decided):** the `FMP · By the numbers` snippet, filled in in the Ghost editor (see §2, Snippets). No data file and no code. The figures come from the data-collection side of the project. A chart, if one is ever wanted, can be added as an image.

### Issues (timeline)
- **Purpose:** a scrollable timeline of what happened to the neighborhood. Each event opens its own story.
- **Layout:** intro → section filters (Housing, Development, Community…) → vertical timeline of year + photo + title cards. Each card shows which sections it belongs to.
- **Built with:** a custom theme page that collects every `issue` post and lays them out in order.

**Section overviews.** Clicking a section (e.g. Housing) shows a short overview of what that section is about, then the timeline filtered to that section's events. Each section is a Ghost **tag** (`section-housing`, `section-development`, `section-community`; see the tag rules in §2), and an event can carry more than one.
- **Where the text is written:** Ghost admin → Tags → Housing → **Description**. No code needed, and anyone with editor access can change it. It's plain text, up to **500 characters** (about 3–4 sentences). Tags also have an image field if a section wants a header image.
- **Its own address:** Ghost gives every tag a page automatically (e.g. `/tag/section-housing/`). The theme can also put it at `/issues/housing/` with a routes setting, so each section can be linked to and shared.
- **If 500 characters isn't enough:** write one Ghost page per section (e.g. a page called "Housing overview") with normal formatting, images or even a clip, and have the theme pull it in at the top of the section. This is a bit more theme work but has no length limit.
- **Who writes them:** the content team, one overview per section. Add them to the content list alongside the events.
- ⚠️ **Adjustment: storing dates.** Ghost sorts by publish date, and it's untested whether it accepts historical dates like 1965. The safe method is to **start each title with the year** ("1965: Event title") and sort by title. Test backdating once the site exists.
- **Naming:** "Issues" could read as problems or magazine issues. Consider "Timeline" or "Neighborhood history" for the menu label.

### Event story
- **Layout:** year (large) → title → lead photo → story → photo gallery → oral-history clip → where it happened / who was involved → earlier/later navigation.
- **Built with:** a Ghost post with gallery and audio blocks. ✅ Fully doable.

### People ("book")
- **Layout:** intro → category filters (Activists, Artists, Business owners, Residents…) → grid of photo cards (name, years, role).
- **Built with:** a custom tag page showing all `person` posts. ✅ Easy.
- **Later:** a page-flip "book" effect is possible, but a grid comes first.
- ⚠️ **Living people:** need consent for photos and bios.

### Person profile
- **Layout:** portrait → name, years, role → bio → **interview clips** (the main home for oral-history clips) → connected places and events.
- **Built with:** a Ghost post. ✅ Fully doable.

### Ephemera ("digital scrapbook")
- **Purpose:** a home for scans of anything worth keeping: flyers, posters, tickets, programs, letters, newspaper clippings, snapshots, maps, menus. Things people kept that show what the Fenway was like.
- **Layout:** intro → type filters (Flyers and posters, Letters, Clippings, Photos, Tickets and programs…) → a loose scrapbook grid of scans in different sizes, each with type · decade and a title → "Have something to add?" link to Share your story.
- **Built with:** every scan is a **Ghost post** tagged `ephemera` plus an **item type tag** (`kind-flyer`, `kind-letter`…). The theme lays them out as a scrapbook grid (a masonry layout, a little theme work). ✅ Doable.
- **Connections:** tag an item with a place, person or issue and it can also show up on those pages ("From the scrapbook"). One scan, shown everywhere it's relevant.

### Item page
- **Layout:** title → type · date → large scan (click to view full size) with thumbnails for extra pages (front/back) → about this item → **text on the item** (a short transcription, so everyone can read it and search can find it) → details (type, date, from the collection of, credit) → links to where, who, what happened.
- **Built with:** a Ghost post. The scan is an **image block**. Several pages go in a **gallery block**. A long document can also be attached as a **PDF file block**. ✅ Fully doable.
- **Scans:**
  - **Masters** (high-resolution TIFF or similar) stay in the shared drive, never in Ghost or this repo.
  - **Web copies** go into Ghost: JPG, about 2,000–3,000 px on the long side, a few MB each. That's well within the upload limits (see the brief §2). Ghost makes the smaller sizes itself.
  - Write **alt text** for each scan.
- ⚠️ **Permission and credit:** only post a scan with the owner's OK, and credit them ("From the collection of…"). Be careful with items showing private people's names, addresses or handwriting, and with copyrighted material like newspaper pages and professional photos. Track this in the same inventory as the clips (a consent/rights column).

### Events (decided)
- **Lives on:** the FMP Ghost site.
- **Layout:** a simple list (date, event name, venue, short description or link).
- **Built with:** one Ghost page that a volunteer updates by hand when events are added or have passed. ✅ Built in, no theme work needed.
- **Homepage link:** the homepage's "Next event" line is this page's **excerpt**. Update it whenever the list changes.

### About and team
- **Layout:** longer project story + image → team grid (photo, name, role) → partners → "Get involved" links (Support us, Share your story).
- **Built with:** a static Ghost page. ✅ Built in.
- ⚠️ **Team names and photos:** only with each person's OK. Roles alone work as a placeholder.

### Support us
- **Layout:** why support matters → Donate button → volunteer / share your story / newsletter cards → nonprofit (EIN) line.
- **Built with:** a Ghost page with a button linking to the donation link (Stripe or bitsandflow). ✅ Built in.
- **Where it's linked:** smaller menu links (proposal), homepage Donate banner, footer, About page.

### Search: parked
Not a priority right now. Ghost has a built-in search pop-up that can be switched on later.

---

## 4. Feasibility at a glance

| Page | Ghost does it | Theme work | Outside tool / data | Difficulty |
|---|---|---|---|---|
| Home | | ✓ | | Easy |
| Places map (v1: static image + key) | ✓ (image + list) | optional (auto key) | A map image | Easy |
| Places map (later: interactive) | | ✓ | Leaflet + census boundaries | Hard |
| Place profile | ✓ | | By the numbers snippet | Easy |
| Issues timeline | | ✓ | | Medium |
| Issues section overviews | ✓ (tag description) | ✓ (show it) | | Easy |
| Event story | ✓ | | | Easy |
| People book | | ✓ | | Easy |
| Person profile | ✓ | | | Easy |
| Ephemera scrapbook | | ✓ (grid layout) | | Easy–Medium |
| Ephemera item page | ✓ | | | Easy |
| Events | ✓ | | | Easy |
| About and team | ✓ | | | Easy |
| Support | ✓ | | Donation link | Easy |
| ☰ Menu toggle | ✓ (links) | ✓ (toggle) | | Easy |

---

## 5. Decisions

**Decided**
- **Clips** go inside the page they belong to: mostly People, otherwise Places or Issues.
- **Events** live on the FMP Ghost site as a simple list page, updated by hand.
- **Menu** uses a three-line (☰) button.
- **Search** is parked.
- **Issues sections** each have their own overview text, shown above the filtered timeline.
- **Ephemera** is a fourth content section: a digital scrapbook of scans, one Ghost post per item.
- **Essays** (first approach, to confirm with the content team): an essay about a moment in the neighborhood's history becomes the **story of an Issues event**. Its images can also become Ephemera items, linked to the event.
- **Map (v1)** is a static image with numbered, non-clickable pins, plus a numbered key grouped by area with a summary for each area and place. Interactive map later.
- **Look:** minimalist, La MaMa-style, with logo green `#3EA547` as an accent only (see Look and feel).
- **Editor-first:** everything is added and updated in the Ghost editor (posts, pages, tags, snippets, settings). No code or data files for editors. Instructions in `MANUAL.md`.
- **By the numbers** is a snippet filled in in the editor.
- **Data structure:** no custom fields, so everything is sorted with **tags**: a type tag first, then prefixed tags for areas, sections, categories, item types, decades and links (see §2).
- **Theme base:** a fork of Ghost's official **Source** theme, customized to this structure and look. Source is up to date with Ghost 6.x; the bare Starter theme isn't.

**Still open**
1. **Places and areas:** which spots get a pin, and how are they grouped into areas (neighborhood divisions or census areas)?
2. **Map image:** who makes it, and in what style (clean street map or illustrated)?
3. **Data panel:** which numbers, and who supplies them?
4. **Timeline dates:** year-in-title method, or test backdating?
5. **Menu labels:** "Issues" vs. "Timeline" / "Neighborhood history".
6. **People:** who counts as "notable", and what are the categories?
7. **About vs. Support us in the menu:** the current draft puts About and team in the main links and Support us in the smaller links. Keep that, or switch back? If kept, About is its own page and the homepage keeps only a short mission line.
8. **Issues sections:** what are the sections (Housing, Development, Community, others?), and is a short overview (tag description, 500 characters) enough, or does each need a longer overview page?
9. **Ephemera:** which item types to start with, who scans, and how permission and credit are recorded for each scan?
10. **Staff logins:** the Publisher plan allows **3 staff users** (Business allows 15). Who gets the logins? A few editors could enter everything from the content sheet, or the project may need the bigger plan.

**Coming next**

This draft sets the top-level structure. The next round adds:
- **Subcategories** within each section, for example themes under Issues, areas and place types under Places, groups under People, and item types under Ephemera. In Ghost these become more tags, so they can be added later without rebuilding anything.
- **Greater detail on the content itself:** a first version is in [`FMP-content-by-page.md`](FMP-content-by-page.md) (what goes on each page, lengths, who provides it). Next: confirm it with the content team and add one example of each page filled in with real material.
- **The content list** from the content team: every section, subpage and piece of content, in one shared sheet or document. This is the input for both of the points above.

---

## 6. Build plan: from wireframe to Ghost theme

**Base:** a fork of Ghost's official [Source](https://github.com/TryGhost/Source) theme (MIT license, Ghost 6.x ready). The goal is a site that looks like `FMP-wireframe.html`.

**Where the code lives (set up 12/11/2026):** a separate **private** GitHub repo. GitHub doesn't allow private forks of public repos, so it holds a copy of Source's code with a fetch-only link back to Source for future updates. Progress is documented here, in this repo.
- The theme is renamed **`fmp`**, so it can't clash with Ghost's built-in Source theme when uploaded.
- FMP's own styles live in their own folder (starting with the wireframe's colors and font) and are imported at the top of Source's stylesheet.
- The Docker setup (`docker-compose.yml`) runs Ghost 6 locally plus a Node container that rebuilds the theme on save, so Node isn't needed on the laptop.
- A VS Code workspace opens the theme next to these planning docs, with one-click tasks: start/stop Ghost, logs, theme check, upload zip, sample content.
- The placeholder map (Fenway Development Tracker, Fenway Quality of Life Alliance, used with permission) is kept there for the Places page.

**Progress (12/11/2026):** first design pass done.
- **Header:** the green logo block and the ☰ menu (big main links, small secondary links, "Support us" in green) on every screen size.
- **Look:** a quiet footer, Archivo, the wireframe's colors, uppercase titles and section labels.
- **Snippet blocks:** the details lists, the By the numbers row, the quote styles, clips and buttons are styled.
- **Ghost settings, not code:** author, date and share line, and "Read more", are switched off with normal settings.
- **Checked:** Ghost's theme checker passes; no script errors; checked on desktop and phone.
- **Homepage built (12/11/2026),** as in the wireframe: mission, hero image with the project text and pull quote, the four doors, featured voice, next event, support line. Every part comes from Ghost content and is left out when its content is missing. Checked on desktop and phone.
- **Section pages built (12/11/2026):**
  - **Places:** the map (the page's feature image) and the numbered key, one column per area. Each area's description is its summary, and each place shows its `#pin` number and excerpt, in pin order.
  - **Issues:** section filters and the timeline in year order. Each section has its own page with its overview (the tag description) and only its events.
  - **People:** category filters and the portrait grid, with the headphones icon for `#has-clips`.
  - **Ephemera:** item-type filters and the scrapbook.
  - Unlisted posts and empty categories are left out everywhere. The logo is bigger, and a "Local copy" tag shows only on the local site.
- **Post layouts built (12/11/2026):**
  - **Place:** back link, title, map number and area, summary, photo, story.
  - **Event:** sections and decade, plus Earlier / Later along the timeline.
  - **Person:** portrait beside the name, years and role, categories.
  - **Ephemera item:** the scan beside the text.
  - **Connected:** every type ends with this, built from link tags: the profiles a post mentions plus the posts that mention it. To make this work, profiles now carry their own link tag (rule 3 in §2).
- **First real content (12/11/2026, local only, consent pending):** 11 drafts from the first two documents. Each was sorted into the local content folder as a `post.md` and loaded with a new script that creates the posts in the local Ghost (images uploaded, tags built from the fields). Every Connected link and list worked with real content.
- **Next:** the Events, About and Support pages; a review of the drafts with the content team.

**Content workflow:** real content is sorted in a local folder next to the theme (never in git): `1-inbox` (drop anything) → `2-sorted/<type>/<item>/` (a filled-in `post.md` with the same fields as §2, plus its files) → `3-on-ghost`. Because every `post.md` uses the same fields, sorted items can later be uploaded to Ghost as drafts by a script.

**What a Ghost theme is written in:** Handlebars templates (`.hbs`, which are HTML with `{{placeholders}}` that Ghost fills with content), CSS, and a little JavaScript. The wireframe is already HTML, CSS and JavaScript, so most of it ports straight across. Source's own tools package the theme into a zip, which is uploaded in Ghost admin (Settings → Design). Source also includes `CLAUDE.md` / `AGENTS.md` instructions for AI coding agents.

**Keep from Source (the plumbing):**
- Styling for everything the Ghost editor produces: galleries, audio, file downloads, embeds, and the full-size image viewer.
- Image sizing, Ghost 6.x support, and the build, zip and validation tools (`gscan`).

**Replace with ours (the look and layouts):** all page layouts, the header and ☰ menu, the footer, colors, fonts and spacing.

**Where each part of the wireframe goes:**

| Wireframe | Theme file | Notes |
|---|---|---|
| Header, ☰ menu, footer | `default.hbs` (+ partials) | Wraps every page. Menu links still come from Settings → Navigation |
| Home | `home.hbs` | |
| Places, Issues, Events, About, Support | `page-places.hbs`, `page-issues.hbs`… | A `page-{slug}.hbs` file is used automatically for the page with that address. Events, About and Support may just use a restyled `page.hbs` |
| Place, Event story, Person, Ephemera item | `post.hbs` + one partial per type | The layout follows the post's first (type) tag automatically, so editors never pick a template |
| People grid, Ephemera scrapbook, Issues section views | `tag-person.hbs`, `tag-ephemera.hbs`, `tag.hbs` | Tag pages list every post with that tag. Tag descriptions give the Issues overviews and area summaries |
| Clean addresses (`/people/`, `/ephemera/`, `/issues/housing/`) | `routes.yaml` | A small settings file uploaded in Ghost admin (Labs settings) |
| All the CSS | `assets/css/screen.css` | Colors, Archivo, thin rules, grids, timeline, map key |
| JavaScript page switching | Dropped | Ghost serves real pages. Only the small ☰ toggle script stays |

**Theme requirements (editor-first, see the ground rule at the top):**
1. **No editable text in the code.** Everything visitors read comes from Ghost: posts, pages, tag names and descriptions, settings. The theme only adds fixed labels such as "By the numbers" or "Connected".
2. **Every section page is a Ghost page.** Places, Issues, People, Ephemera, Events, About and Support are pages whose editor content is the intro or body. The theme adds the automatic part underneath (map key, timeline, grid).
3. **The homepage reads from pages:** the *Homepage* page, the section pages' images and excerpts, the Featured person, and the Events page excerpt (see §3, Home).
4. **Layouts follow the first tag.** Editors never pick a template.
5. **Snippet blocks get their look from the theme's CSS**, because snippets are copied into posts and can't be restyled afterwards.
6. **Nothing breaks when something is missing.** A post with no photo, no excerpt, no clip or no connections still looks finished.
7. **Keep our changes apart from Source's files** (our own stylesheet and partials), so Source updates can be merged in with little work.
8. **Test with a volunteer.** Before launch, someone non-technical adds one post of each type using only `MANUAL.md`. Whatever they get stuck on gets fixed in the theme or the manual.

**Order of work:**
1. Fork Source and run it locally in **Docker** (see below), so nothing needs the paid plan yet.
2. Port the CSS, header, menu and footer first, so every page picks up the look.
3. Build the homepage, then one content type at a time: People and Person, Issues and Event, Places, Ephemera.
4. Validate with `gscan`, then upload the zip to the live Ghost site (needs the Publisher plan or higher) with **private site mode** on: the whole site sits behind one password while the team enters and reviews real content.
5. **Launch:** switch private site mode off.

**Local development with Docker (running since 12/11/2026, developer only):** a private copy of Ghost on the developer's own laptop for building and testing the theme, without touching the live site. Editors and the content team never need this: they only use Ghost admin (see the ground rule).
- **Ghost's official Docker image** (`ghost:6` on Docker Hub) in development mode. It uses a simple built-in database, so no separate database server is needed.
- **A small `docker-compose.yml` in the theme repo** that starts Ghost at `http://localhost:2368` with our theme folder linked in. Edits to the theme show up locally; Source's own `pnpm dev` rebuilds the CSS as you save.
- **Test content:** [`dev/sample-content/`](dev/sample-content/) builds an import zip with every post type, all pages and tags, placeholder images and test audio, all invented. Import it into the local Ghost so the theme is always tested against the same, correctly structured content.
- **One-command start:** `docker compose up`, noted in the theme repo's README so the setup can be handed over later.
- **Needs:** Docker Desktop on the developer's laptop (free for education and small organizations).
- Ghost's own Docker Compose setup ([TryGhost/ghost-docker](https://github.com/TryGhost/ghost-docker)) is meant for running a real server. It's only relevant if the project ever self-hosts instead of using Ghost(Pro).
