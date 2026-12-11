# Fenway Memory Project: Website Manual

*For everyone who adds or updates content on the FMP website. No technical knowledge needed: everything is done in Ghost's editor, like writing in a word processor.*

*Draft 12/8/2026, written before the site is built. Menu names and screens will be checked against the finished site and updated. What goes on each page: [`FMP-content-by-page.md`](FMP-content-by-page.md). How the site is organized: [`FMP-site-structure.md`](FMP-site-structure.md).*

---

## Contents
1. [Before you start](#1-before-you-start)
2. [The five rules](#2-the-five-rules)
3. [The editor in five minutes](#3-the-editor-in-five-minutes)
4. [Adding a person](#4-adding-a-person)
5. [Adding an event (Issues)](#5-adding-an-event-issues)
6. [Adding a place](#6-adding-a-place)
7. [Adding an ephemera item (a scan)](#7-adding-an-ephemera-item-a-scan)
8. [Snippets](#8-snippets)
9. [Tags](#9-tags)
10. [Updating pages](#10-updating-pages)
11. [Photos, scans, audio and video](#11-photos-scans-audio-and-video)
12. [Previewing, hiding and fixing mistakes](#12-previewing-hiding-and-fixing-mistakes)
13. [Checklist before you publish](#13-checklist-before-you-publish)
14. [Keeping the site up to date](#14-keeping-the-site-up-to-date)
15. [Getting help](#15-getting-help)

---

## 1. Before you start

**What Ghost is.** Ghost is the system that runs the website. You write and publish in Ghost's admin area; the site's design (the "theme") then displays everything automatically. You never need to touch the design.

**Logging in.** Go to the website's address followed by `/ghost` (for example `example.org/ghost`) and sign in with the login the website team gave you.

**Getting a login.** The number of logins is limited by the Ghost plan (3 on the Publisher plan). Ask the website team. If you don't have a login, you can still help: fill in the content sheet, and someone with a login enters it.

**What each login can do:**

| Role | Can do |
|---|---|
| Contributor | Write drafts. Can't publish |
| Author | Write and publish their own posts |
| Editor | Edit and publish anyone's posts, manage tags |
| Administrator | Everything, including settings, menus and the design |

**The screens you'll use** (left-hand menu in Ghost admin):
- **Posts:** places, events, people and ephemera items. Almost all your work happens here.
- **Pages:** the fixed pages (Homepage, Places, Issues, People, Ephemera, Events, About, Support).
- **Tags:** the labels that sort and connect everything (Editors only).

**Before you write anything,** have ready: the text, the photos or scans, and confirmation that the people involved agreed to be published (it's recorded in the inventory).

---

## 2. The five rules

1. **Everything happens in the editor.** You never need code or a separate file. If something seems to need code, ask the website team.
2. **Start every new post from its snippet:** `FMP · New person`, `FMP · New event`, `FMP · New place` or `FMP · New item`. Then replace the placeholder text.
3. **The first tag is always the type:** `Person`, `Issue`, `Place` or `Ephemera`. After that, only use tags from the **master tag list**. Never make up a new tag; ask an Editor.
4. **Only publish what has permission.** Every photo, scan and clip needs consent recorded in the inventory before it goes online, even as a draft (see §12).
5. **Preview before you publish,** and choose **Publish only**. Never "Publish and email" unless the website team asks.

---

## 3. The editor in five minutes

**Start a post:** Posts → **New post** (top right).

**The three parts of every post:**
- **Feature image:** click *Add feature image* above the title. Then fill in the **alt text** (one sentence describing the image) and the **caption** (credit line).
- **Title:** click and type.
- **Body:** everything below the title.

**Adding blocks to the body.** On an empty line, click the **+** or type **/**, then choose:
- *Image*, *Gallery* (up to 9 images side by side), *Audio* (an MP3 clip), *File* (a PDF), *Button*, *Divider*.
- **Quotes:** select a line and click the quote button **once** for a normal quote (thin green line, e.g. for "Text on the item"), or **twice** for the big **pull quote** (large green quote mark, capital letters). Use the pull quote for one memorable line from an interview.
- **Snippets** appear in the same list. Type `/FMP` to see ours.
- **Video:** paste a Vimeo link on an empty line and press Enter. It turns into a player.

**Post settings.** Click the panel icon at the top right of the editor. This is where you set:
- **Post URL:** the page address (e.g. `firstname-lastname`).
- **Tags:** type to search, press Enter to add.
- **Excerpt:** the one-line summary shown on cards, the map key and the timeline.
- **Feature this post:** used to pick the homepage's "Featured voice".
- **Post history:** go back to an earlier version.

**Saving.** Ghost saves drafts automatically as you type.

**Publishing.** Top right: **Preview** to check, **Publish** to put it live (choose *Publish only*), and later **Update** to save changes to a live post.

---

## 4. Adding a person

1. **Posts → New post.**
2. **Title:** the person's full name, as they want it shown.
3. **Feature image:** their portrait, *only with their (or their family's) OK*. Add alt text and a credit caption.
4. **Body:** type `/FMP · New person` and press Enter. Replace each placeholder:
   - **Bio:** about 150–400 words.
   - **Interview clips:** in each audio block, upload the MP3 and fill in the caption line under it (*speaker · year recorded · length*). Need another clip? Insert `/FMP · Clip`. Delete clip blocks you don't use.
   - **Details:** interview date and credit. Delete lines that don't apply.
5. **Post settings:**
   - **Excerpt:** years and role, always in this form: `1921–1998 · Organizer` (for living people: `b. 1950 · Resident`).
   - **Tags,** in this order:
     1. `Person`
     2. their category, e.g. `Activists`
     3. their decades in the Fenway, e.g. `1960s`, `1970s`
     4. places and events they're connected to (each has its own tag, e.g. `Example Corner`)
     5. `#has-clips` if the profile has at least one clip
   - **Post URL:** check it's their name, e.g. `firstname-lastname`.
6. **Preview**, then **Publish only**.
7. **Ask an Editor to create the person's link tag** (§9), then **add it to this post as its last tag**, so other posts can connect to them.

---

## 5. Adding an event (Issues)

1. **Posts → New post.**
2. **Title:** the year first, then a colon: `1965: Title of the event`. Always a 4-digit year; this is what puts the event in the right place on the timeline. If the exact year isn't known, use the best estimate and say "around" in the story.
3. **Feature image:** one lead photo, with alt text and credit.
4. **Body:** insert `/FMP · New event` and fill in:
   - **Story:** about 300–800 words.
   - **Gallery:** 2–9 more photos or scans (optional). Delete it if unused.
   - **Clip:** only if someone talks mainly about this event.
   - **Details:** exact date, sources, credits.
5. **Post settings:**
   - **Excerpt:** one sentence on what happened (shown on the timeline).
   - **Tags,** in this order: `Issue` · its section(s), e.g. `Housing` · its decade, e.g. `1960s` · the places and people involved.
6. **Preview**, then **Publish only**.
7. **Ask an Editor to create the event's link tag** (§9), then **add it to this post as its last tag**.

---

## 6. Adding a place

1. **Posts → New post.**
2. **Title:** the place's name, as people know it.
3. **Feature image:** the main ("then" or "now") photo, with alt text and credit.
4. **Body:** insert `/FMP · New place` and fill in:
   - **Story:** about 300–700 words.
   - **Second photo:** the "now" photo, if there is one.
   - **Clip:** only if someone talks mainly about this place.
   - **By the numbers:** see §8. Leave it out until the data team has the figures.
   - **Standing here today:** one line per building: *name · use · year built*.
   - **Details:** sources and credits.
5. **Post settings:**
   - **Excerpt:** one sentence on the place (shown in the map key).
   - **Tags,** in this order: `Place` · its area, e.g. `Area A` · its pin number, e.g. `#pin-9` · connected people and events.
   - **Pin number:** use the next free number from the master tag list. Never reuse an old number.
6. **Preview**, then **Publish only**. The place appears in the map key automatically.
7. **Tell the website team** the new pin number, so they can add the pin to the map image.
8. **Ask an Editor to create the place's link tag** (§9), then **add it to this post as its last tag**.

---

## 7. Adding an ephemera item (a scan)

1. **Prepare the scan:** a JPG web copy, 2,000–3,000 px on the long side. The high-resolution original stays in the shared drive (§11).
2. **Posts → New post.**
3. **Title:** what the item is, e.g. *Flyer for a block party*.
4. **Feature image:** the front of the scan. The alt text should say what it shows *and* the key words on it.
5. **Body:** insert `/FMP · New item` and fill in:
   - **About this item:** about 50–150 words.
   - **Text on the item:** type out what it says (optional, but it helps people who can't read the scan, and helps search).
   - **Extra pages:** the back or inside pages in the gallery (up to 9), or a PDF in a file block for long documents.
   - **Details:** date, *from the collection of*, credit. Required for every item.
6. **Post settings:**
   - **Tags,** in this order: `Ephemera` · its item type, e.g. `Flyer` · its decade, e.g. `1970s` · any places, people or events it relates to.
   - **Excerpt:** optional, one line.
7. **Preview**, then **Publish only**.

---

## 8. Snippets

Snippets are ready-made blocks. Insert one by typing `/` and its name on an empty line.

| Snippet | What it's for |
|---|---|
| `FMP · New person` / `New event` / `New place` / `New item` | The whole skeleton of a new post. Always start here |
| `FMP · Clip` | One more audio clip with its caption line |
| `FMP · Details` | The details list (date, collection, credit, source) |
| `FMP · By the numbers` | The row of figures on a place profile |

**Filling in By the numbers.** This is the only block with a little code in it. Click into the block and change **only the dashes** between `<strong>` and `</strong>`, and if needed the words after them. Leave everything else as it is:

```html
<div class="fmp-numbers">
  <p><strong>2,140</strong> Population</p>
  <p><strong>—</strong> Housing units</p>
  ...
  <p class="fmp-source">Source: U.S. Census Bureau, American Community Survey, 2023</p>
</div>
```

Always fill in the source line. If something goes wrong, delete the block and insert `/FMP · By the numbers` again.

**For the website team: making or changing a snippet.** Build the blocks in any post, select them, click the snippet icon in the toolbar that appears, and give it a name (saving under an existing name replaces it). Changing a snippet **does not** change posts that already used it, so keep snippets to structure and leave the look to the theme.

---

## 9. Tags

Tags are what sort the site: they put a place in its area, an event in its sections and on the timeline, and connect people, places and events to each other.

**The master tag list** (a tab in the content sheet) is the only source of tags. In a post, start typing a tag and pick it from the suggestions. **If it doesn't come up, stop**: pressing Enter would create a new, misspelled tag. Ask an Editor instead.

**For Editors: creating a tag.** Tags → **New tag**:
- **Name:** what visitors see, written properly ("West Fens", not "west fens").
- **Slug:** the prefix plus the name, all lowercase with hyphens:

| Kind of tag | Slug starts with | Example |
|---|---|---|
| Area | `area-` | `area-west-fens` |
| Issues section | `section-` | `section-housing` |
| People category | `group-` | `group-artists` |
| Ephemera item type | `kind-` | `kind-flyer` |
| Decade | `decade-` | `decade-1970s` |
| Link to a place | `place-` | `place-example-corner` |
| Link to a person | `person-` | `person-firstname-lastname` |
| Link to an event | `issue-` | `issue-1965-example-event` |

- **Description:** for **areas** and **Issues sections**, this is the overview visitors read (up to 500 characters, about 3–4 sentences). For other tags, leave it empty.
- Add the new tag to the master list.

**Link tags.** Every new place, person and event gets one. Its **name** is the post's title, and its **slug** is the prefix plus the post's URL. Example: the person at `/firstname-lastname/` gets the slug `person-firstname-lastname`. Any post that uses this tag then links to that profile automatically. **The profile itself carries its own link tag too** (as its last tag). That's what lets every page show its "Connected" places, people and events.

**Internal tags** start with `#` and are never shown to visitors:
- `#has-clips`: shows the headphones icon on the People page
- `#pin-3` (etc.): the place's number on the map
- `#unlisted`: keeps a post out of every list while its link still works (§12)

**Don't change a tag's slug once posts use it.** Changing the name is fine.

---

## 10. Updating pages

**Editing any page:** Pages → click the page → edit → **Update**.

| Page | What you can change |
|---|---|
| **Homepage** | **Excerpt** (Page settings) = the mission line at the top (1–2 sentences). **Feature image** = the big image. **Text** = the project overview, plus an optional pull quote (quote button clicked twice). Everything else on the homepage fills itself in: the four doors from the section pages, the Featured person, the next event from the Events page |
| **Places, Issues, People, Ephemera** | The intro text. The **feature image** and **excerpt** of each of these pages are also its "door" on the homepage |
| **Places** | The **feature image is the map**. To update the map, replace the feature image with the new version and keep the credit caption |
| **Events** | The list of events (see below) |
| **About** | The project story, team (only with each person's OK), partners |
| **Support us** | The text, the Donate button's link (click the button block), the nonprofit line |

**Keeping Events up to date:**
1. Add new events in date order, soonest first: *date · event name · venue · time · one line*.
2. Remove events that have passed.
3. In Page settings, update the **excerpt** to the next event (*Date · Event · Venue*). That's the "Next event" line on the homepage.

**Lists fill themselves in.** You never edit the map key, the timeline, the People grid or the scrapbook directly. A post shows up in the right place as soon as it's published with the right tags, and a filter (e.g. "Artists") appears once at least one published post uses that tag. Posts tagged `#unlisted` never appear in these lists.

**Featured voice on the homepage:** open a person post → Post settings → turn on **Feature this post**. Turn it off on the previous one, so only one person is featured.

**Menu, footer and social links** (Administrators): Settings → Navigation. *Primary* = the main menu links, *Secondary* = the smaller links.

---

## 11. Photos, scans, audio and video

| What | Format | Size | Always add |
|---|---|---|---|
| Photo | JPG | 2,000–3,000 px on the long side | Alt text, credit caption |
| Scan | JPG web copy (original stays in the shared drive) | 2,000–3,000 px on the long side | Alt text, credit, details block |
| Audio clip | MP3 | About 3 minutes | Caption line: speaker · year recorded · length |
| Video | On Vimeo, then paste the link | — | Caption line |
| Long document | PDF in a file block | — | A short description |

- **Alt text** is read aloud to people who can't see the image. Describe what it shows in one sentence.
- **Credit** goes in the caption: "Photo: Name / Collection".
- **Never upload anything without permission recorded**, even to a draft (§12).
- Ghost makes smaller versions of images by itself. Don't upload tiny images, and don't upload huge originals either.

---

## 12. Previewing, hiding and fixing mistakes

- **Drafts** aren't on the site. Use **Preview** to see the page; the preview link can be shared with someone to check it.
- **Before launch, the whole site is private.** While the site is being built, it runs in *private site mode*: every page asks for one shared password (ask the website team), and search engines are kept out. You can publish freely to see how posts look on the real site. Administrators switch it on and off under Settings → General → *Make this site private*.
- ⚠️ **Files uploaded to a draft are still online** for anyone who has the file's address. Only upload material that's cleared to publish.
- **Hiding a published post without deleting it:** add the internal tag `#unlisted`. It disappears from all lists, but its link keeps working (useful for future walking-tour stops).
- **Taking a post offline:** open it and click **Unpublish** (top right). It goes back to being a draft.
- **Undoing changes:** Post settings → **Post history** → pick an earlier version → restore.
- **Deleting is permanent.** Unpublish instead, unless you're sure.

---

## 13. Checklist before you publish

- [ ] Started from the right `FMP · New …` snippet, and **all placeholder text is replaced or deleted**
- [ ] Title in the right form (events: `1965: Title`)
- [ ] **Excerpt** filled in (people: `years · role`)
- [ ] **First tag is the type**, all other tags from the master list
- [ ] Feature image added, with **alt text** and **credit**
- [ ] **Permission recorded** for every photo, scan and clip
- [ ] **Preview** checked, on a phone too
- [ ] **Publish only** (no email)
- [ ] New place, person or event? Ask an Editor for its **link tag**, and add it to the post itself as its last tag. New place? Send the **pin number** to the website team

---

## 14. Keeping the site up to date

| When | Task | Who |
|---|---|---|
| Whenever events change | Update the Events page and its excerpt | Any editor |
| Every month | Check the Featured voice; finish or delete old drafts; check the Tags screen for duplicates or typos | Editor |
| When a place is added | Add the pin to the map image and replace the Places feature image | Website team |
| Each semester / handover | Hand over logins and this manual; update the master tag list | Website team |
| When Ghost or the theme updates | Update the theme (upload the new version under Settings → Design) and test one post of each type | Website team |

---

## 15. Getting help

Ask the website team (contacts are in the team's shared document). If something in this manual is unclear or out of date, tell them, so it can be fixed here for the next person.
