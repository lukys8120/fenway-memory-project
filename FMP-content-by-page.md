# Fenway Memory Project: Content by Page

*Draft 12/8/2026. What content goes on each page of the site, in what form, and who provides it. It goes with `FMP-site-structure.md` (how the site is organized) and `MANUAL.md` (how to enter content in Ghost). Lengths are suggestions for the content team to confirm.*

---

## Content types

Every piece of content on the site is one of these types.

| Type | What it is | Format and rules |
|---|---|---|
| **Short text** | A name, a title, one line | One sentence or less |
| **Long text** | A story, a bio, an overview | Paragraphs. Length suggested per page below |
| **Photo** | A photograph | JPG, 2,000–3,000 px on the long side. Needs alt text (one sentence on what it shows), a credit, and permission to publish |
| **Scan** | A scanned document or object (flyer, letter, clipping…) | Web copy as JPG, 2,000–3,000 px on the long side. The high-resolution master stays in the shared drive. Needs alt text, credit and permission |
| **Audio clip** | An excerpt from an interview | MP3, about 3 minutes. Needs speaker, year recorded, and the speaker's consent |
| **Video** | A video excerpt | Uploaded to Vimeo, then pasted into Ghost as a link. Same consent rules as audio |
| **Number** | A figure for the "By the numbers" row | The figure, what it measures, its source and year |
| **Tag** | A label that sorts or links the post | Chosen from the master tag list only (see structure file §2) |
| **Automatic** | Filled in by the site from tags | Nothing to provide. Appears once the right tags are on the posts |

**Provided by:** *Content* = content team (stories, photos, clips, consent). *Data* = data-collection side (numbers). *Website* = website team (one-time setup). *Auto* = the site does it.

---

## At a glance

Which content types appear on which page. ● = always, ○ = optional, ⚙ = automatic from tags.

| Page | Short text | Long text | Photo | Scan | Audio | Video | Numbers | Automatic |
|---|---|---|---|---|---|---|---|---|
| Home | ● | ● | ● | | ○ | ○ | | ⚙ featured voice, doors |
| Places | ● | ○ | ● map | | | | | ⚙ map key |
| Place profile | ● | ● | ● | ○ | ○ | ○ | ○ | ⚙ connections |
| Issues | ● | ○ | | | | | | ⚙ timeline, sections |
| Event story | ● | ● | ● | ○ | ○ | ○ | | ⚙ connections, earlier/later |
| People | ● | | | | | | | ⚙ grid, categories |
| Person profile | ● | ● | ● | | ● | ○ | | ⚙ connections |
| Ephemera | ● | | | | | | | ⚙ scrapbook grid, types |
| Ephemera item | ● | ● | | ● | | | | ⚙ connections |
| Events | ● | | | | | | | |
| About and team | ● | ● | ● | | | | | |
| Support us | ● | ● | ○ | | | | | |

---

## Every page

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Logo | Image | ● | The FMP logo file | Settings → Design → Brand | Website |
| Main menu links | Short text | ● | Home · Places · Issues · People · Ephemera · Events · About and team | Settings → Navigation (primary) | Website |
| Smaller menu links | Short text | ● | Support us · Contact · Share your story · bitsandflow.com | Settings → Navigation (secondary) | Website |
| Footer credit and social links | Short text | ● | "a bitsandflow project", Instagram, Vimeo | Settings | Website |

## Home

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Hero image or video | Photo / Video | ● | One strong landscape image, or a short Vimeo video | *Homepage* page → feature image (or video in its body) | Content |
| Mission | Short text | ● | 1–2 sentences (max 300 characters) | *Homepage* page → **excerpt** (Page settings) | Content |
| Project overview | Long text | ● | 2–4 sentences | *Homepage* page → body | Content |
| Pull quote | Short text | ○ | One line from an interview + who said it | *Homepage* page → a quote in the **second quote style** (click the quote button twice) | Content |
| Four doors (Places, Issues, People, Ephemera) | Photo + short text | ● | One image and one line each | Each section page's feature image and excerpt | Content |
| Featured voice | Automatic | ● | Name, portrait and "years · role" of one person, linking to their clips | Mark one person post as *Featured* | Auto (Content picks) |
| Next event | Short text | ○ | "Date · Event · Venue" | Events page → excerpt | Content |
| Support banner | Fixed | ● | "Support the project" + Donate button | Theme (links to the Support page) | Website |

## Places

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Intro | Short text | ● | 1–2 sentences | *Places* page → body | Content |
| Map image | Photo | ● | One image with numbered pins and area outlines | *Places* page → feature image | Website (or a designer) |
| Map credit | Short text | ● | e.g. "Map data © OpenStreetMap contributors" | *Places* page → image caption | Website |
| Area names | Tag | ● | e.g. "Area A" or a neighborhood name | One `area-…` tag per area | Content |
| Area summaries | Short text | ● | 1–2 sentences each (max 500 characters) | Each area tag's description | Content |
| Map key entries | Automatic | ● | Pin number, place name, one-line summary | From the place posts | Auto |

## Place profile

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Place name | Short text | ● | The name people know it by | Title | Content |
| One-line summary | Short text | ● | One sentence (max 300 characters). Shown in the map key | Excerpt | Content |
| Area | Tag | ● | One area | `area-…` tag | Content |
| Pin number | Tag | ● | The number on the map. Never reused | `#pin-N` tag | Website |
| Then-and-now photo | Photo | ● | One main photo, a second "now" photo if available | Feature image, plus an image block | Content |
| Story | Long text | ● | About 300–700 words | Body (from `FMP · New place`) | Content |
| Clip | Audio | ○ | Only if someone speaks mainly about this place | `FMP · Clip` snippet | Content |
| By the numbers | Number | ○ | Four figures + source and year | `FMP · By the numbers` snippet | Data |
| Buildings standing today | Short text list | ○ | Name · use · year built, one line each | Body, under "Standing here today" | Content |
| Connected people and events | Automatic | ○ | Links to profiles | `person-…`, `issue-…` tags | Auto (Content tags) |
| Details | Short text | ○ | Sources, credits | `FMP · Details` snippet | Content |

## Issues

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Intro | Short text | ● | 1–2 sentences | *Issues* page → body | Content |
| Section names | Tag | ● | e.g. Housing, Development, Community | One `section-…` tag each | Content |
| Section overviews | Short text | ● | 3–4 sentences (max 500 characters) | Each section tag's description | Content |
| Timeline entries | Automatic | ● | Year, title, small photo, one-line summary, sections | From the event posts | Auto |

## Event story

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Year and title | Short text | ● | "1965: Title of the event" (4-digit year first) | Title | Content |
| One-line summary | Short text | ● | One sentence (max 300 characters). Shown on the timeline | Excerpt | Content |
| Section(s) | Tag | ● | One or more | `section-…` tags | Content |
| Decade | Tag | ● | e.g. 1960s | `decade-…` tag | Content |
| Lead photo | Photo | ● | One photo of the event, place or time | Feature image | Content |
| Story | Long text | ● | About 300–800 words | Body (from `FMP · New event`) | Content |
| Photo gallery | Photo / Scan | ○ | 2–9 images, with captions | Gallery block | Content |
| Clip | Audio / Video | ○ | Only if someone speaks mainly about this event | `FMP · Clip` snippet / Vimeo link | Content |
| Where and who | Automatic | ○ | Links to places and people | `place-…`, `person-…` tags | Auto (Content tags) |
| Details | Short text | ○ | Exact date, sources, credits | `FMP · Details` snippet | Content |
| Earlier / later links | Automatic | ● | Next and previous events on the timeline | — | Auto |

## People

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Intro | Short text | ● | 1–2 sentences | *People* page → body | Content |
| Category names | Tag | ● | e.g. Activists, Artists, Business owners, Residents | One `group-…` tag each | Content |
| Person cards | Automatic | ● | Portrait, name, years · role, headphones icon if they have clips | From the person posts | Auto |

## Person profile

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Name | Short text | ● | Full name as they want it shown | Title | Content |
| Years and role | Short text | ● | "1921–1998 · Organizer" (living: "b. 1950 · Resident") | Excerpt | Content |
| Category | Tag | ● | One or more | `group-…` tags | Content |
| Portrait | Photo | ○ | Only with the person's (or family's) OK | Feature image | Content |
| Bio | Long text | ● | About 150–400 words | Body (from `FMP · New person`) | Content |
| Interview clips | Audio / Video | ● if interviewed | Each about 3 minutes, with speaker, year recorded, length | `FMP · Clip` snippet, one per clip | Content |
| Has clips | Tag | ● if clips | Shows the headphones icon on the People grid | `#has-clips` tag | Content |
| Decades | Tag | ○ | When they were active in the Fenway | `decade-…` tags | Content |
| Connected places and events | Automatic | ○ | Links to profiles | `place-…`, `issue-…` tags | Auto (Content tags) |
| Details | Short text | ○ | Interview date, credit | `FMP · Details` snippet | Content |

## Ephemera

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Intro | Short text | ● | 1–2 sentences | *Ephemera* page → body | Content |
| Item type names | Tag | ● | e.g. Flyers and posters, Letters, Clippings, Photos, Tickets and programs | One `kind-…` tag each | Content |
| Scrapbook grid | Automatic | ● | Scan, type · decade, title | From the ephemera posts | Auto |
| "Have something to add?" | Short text + link | ● | One line + link to Share your story | *Ephemera* page → body | Content |

## Ephemera item

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Title | Short text | ● | What the item is, e.g. "Flyer for a block party" | Title | Content |
| Item type | Tag | ● | One | `kind-…` tag | Content |
| Decade | Tag | ● | Best estimate | `decade-…` tag | Content |
| Scan (front) | Scan | ● | Web copy, with alt text | Feature image | Content |
| Extra pages (back, inside) | Scan | ○ | Up to 9 per gallery, or a PDF for long documents | Gallery block / file block | Content |
| About this item | Long text | ● | About 50–150 words | Body (from `FMP · New item`) | Content |
| Text on the item | Long text | ○ | A transcription of what it says | Body | Content |
| Details | Short text | ● | Date, from the collection of, credit | `FMP · Details` snippet | Content |
| Connections | Automatic | ○ | Links to places, people, events | Link tags | Auto (Content tags) |

## Events

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Intro | Short text | ● | One line | *Events* page → body | Content |
| Event entries | Short text | ● | Date · event name · venue · time · one-line description (+ link if any) | *Events* page → body, one entry each | Content |
| Next event (for the homepage) | Short text | ○ | "Date · Event · Venue" | *Events* page → excerpt | Content |

## About and team

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Project story | Long text | ● | About 200–500 words | *About* page → body | Content |
| Image | Photo | ○ | One photo of the project or neighborhood | *About* page → feature image | Content |
| Team | Short text + photo | ○ | Name and role, photo optional. Only with each person's OK | *About* page → body | Content |
| Partners | Short text | ● | bitsandflow and any community partners or funders (logos optional) | *About* page → body | Content |
| Get involved links | Short text + link | ● | Support us, Share your story | *About* page → body | Content |

## Support us

| Content | Type | Required | Length / format | Where it goes in Ghost | Provided by |
|---|---|---|---|---|---|
| Why support matters | Long text | ● | 2–3 sentences | *Support us* page → body | Content |
| Donate button | Link | ● | Button to the donation page | Button block | Website |
| Volunteer, Share your story, Newsletter | Short text + link | ● | One line each | *Support us* page → body | Content |
| Nonprofit line | Short text | ● | Name and EIN / fiscal sponsor line | *Support us* page → body | Content |
| Image | Photo | ○ | One photo | Feature image | Content |

---

## Still to settle with the content team

- **Lengths:** confirm or change the suggested word counts above.
- **Minimum to publish:** the ● items are the proposed minimum. Is a person profile with no clip, or a place with no photo, allowed to go live?
- **Subcategories:** the real lists of areas, Issues sections, People categories and Ephemera item types (see structure file §5).
- **The content sheet:** one tab per content type with these columns, plus the master tag list.
