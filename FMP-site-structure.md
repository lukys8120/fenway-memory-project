# Fenway Memory Project: Site Structure

*Draft 11/12/2026, updated 12/3/2026. Covers structure and content only. Features like AR, player extras and synced transcripts are parked (see `FMP-ghost-site-brief.md` §5).*

*This is the top-level structure. Subcategories within each section and more detail on what each piece of content looks like will be added next (see §5, Coming next).*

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

**How it's built:** the menu links are edited in Ghost admin under Settings → Navigation, with no code. The open/close toggle is a small piece of theme code. Many official Ghost themes already include one.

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

Every profile is a **Ghost post**. Its **tags** say what kind of post it is and what it connects to.

| Type | Ghost object | Type tag | Connection tags |
|---|---|---|---|
| Place profile | Post | `place` | area (e.g. `area-west-fens`). The post's excerpt is its one-line summary in the map key |
| Event (issue) | Post | `issue` | `place-…`, `person-…`, theme (e.g. `housing`) |
| Person profile | Post | `person` | `place-…`, `issue-…`, category (e.g. `artists`) |
| Ephemera item (a scan) | Post | `ephemera` | type (e.g. `flyer`), `place-…`, `person-…`, `issue-…` |
| Issues section (e.g. Housing) | Tag | — | The tag's Description holds the section overview |
| Events list | One page, updated by hand | — | — |
| Home, Support, About | Page | — | — |
| Unlisted (e.g. future AR stops) | Post | add `#unlisted` | Hidden from lists, URL still works |

**Why tags matter:** if an event is tagged with a place and a person, all three pages can show "Connected" links to each other automatically. One upload shows up everywhere it's relevant.

### Where the oral-history clips go (decided)
Clips are embedded directly in the page they belong to:
- **Mostly People:** a clip goes on the profile of the person speaking or being discussed.
- **Places or Issues** when the clip is mainly about a location or an event.

A clip that fits more than one page can be added to each of them. Track them in a simple **clip inventory**: one row per clip, covering who, what it covers, which page it goes on, and consent. See the brief §4.

---

## 3. Page by page

### Home
- **Purpose:** explain the project in seconds and send people into one of the four sections.
- **Layout:** hero (photo/video, name, one-line mission) → mission and key facts → four big cards (Places / Issues / People / Ephemera) → featured story + next event → support banner.
- **Built with:** a custom homepage template. ✅ Fully doable.

### Places (map)
- **Purpose:** explore the Fenway geographically.
- **v1 (decided direction): a static map, not interactive.** One image of the Fenway with **numbered pins**. The pins aren't clickable. The content is organized around the map instead:
  - **Layout:** short intro → map image with numbered pins and faint area outlines → a **numbered key** underneath, grouped by area.
  - **Each area** has a heading and a one- or two-sentence summary.
  - **Each key entry** has the pin number, the place name and a one-line summary, and links to the place profile. The numbers on the map match the key.
- **Built with:**
  - **The map** is a single image, made once in any design tool (Canva, Figma, Illustrator) with the pins and area outlines drawn on. Base it on an OpenStreetMap-style map, which is free to use with a credit line ("© OpenStreetMap contributors"). Avoid Google Maps screenshots, since their terms don't allow it. An illustrated map in the project's style is also an option.
  - **The key** can be written by hand on the Places page in the Ghost editor (no code). Or the theme can build it automatically from all `place` posts, grouped by their area tag, with each post's **excerpt** as the one-line summary.
  - **Adding a place** means adding a pin to the image and a line to the key. Keep the original design file so the image is easy to update.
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
- ⚠️ **The data panel is the hard part.** Ghost has no data fields. Options:
  1. Type the numbers into a simple table by hand. Fine for a few places.
  2. Keep one data file (spreadsheet → JSON) and have the theme fill in each panel automatically.
  3. Embed charts from a free chart tool (e.g. Datawrapper).

  The data itself would come from the data-collection side of the project.

### Issues (timeline)
- **Purpose:** a scrollable timeline of what happened to the neighborhood. Each event opens its own story.
- **Layout:** intro → section filters (Housing, Development, Community…) → vertical timeline of year + photo + title cards. Each card shows which sections it belongs to.
- **Built with:** a custom theme page that collects every `issue` post and lays them out in order.

**Section overviews.** Clicking a section (e.g. Housing) shows a short overview of what that section is about, then the timeline filtered to that section's events. Each section is a Ghost **tag** (`housing`, `development`, `community`), and an event can carry more than one.
- **Where the text is written:** Ghost admin → Tags → Housing → **Description**. No code needed, and anyone with editor access can change it. It's plain text, up to **500 characters** (about 3–4 sentences). Tags also have an image field if a section wants a header image.
- **Its own address:** Ghost gives every tag a page automatically (e.g. `/tag/housing/`). The theme can also put it at `/issues/housing/` with a routes setting, so each section can be linked to and shared.
- **If 500 characters isn't enough:** write one Ghost page per section (e.g. a page called "Housing overview") with normal formatting, images or even a clip, and have the theme pull it in at the top of the section. This is a bit more theme work but has no length limit.
- **Who writes them:** the content team, one overview per section. Add them to the content list alongside the events.
- ⚠️ **Adjustment: storing dates.** Ghost sorts by publish date, and it's untested whether it accepts historical dates like 1965. The safe method is to **start each title with the year** ("1965 · Event title") and sort by title. Test backdating once the site exists.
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
- **Built with:** every scan is a **Ghost post** tagged `ephemera` plus a **type tag**. The theme lays them out as a scrapbook grid (a masonry layout, a little theme work). ✅ Doable.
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
| Place profile | ✓ | | Census data panel | Medium |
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
- **Map (v1)** is a static image with numbered, non-clickable pins, plus a numbered key grouped by area with a summary for each area and place. Interactive map later.
- **Look:** minimalist, La MaMa-style, with logo green `#3EA547` as an accent only (see Look and feel).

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

**Coming next**

This draft sets the top-level structure. The next round adds:
- **Subcategories** within each section, for example themes under Issues, areas and place types under Places, groups under People, and item types under Ephemera. In Ghost these become more tags, so they can be added later without rebuilding anything.
- **Greater detail on the content itself:** for each page type, what goes in it (text length, number of photos, clips, captions, credits, dates, sources) and an example filled in with real material.
- **The content list** from the content team: every section, subpage and piece of content, in one shared sheet or document. This is the input for both of the points above.
