# Fenway Memory Project: Website Planning

Planning material for the **Fenway Memory Project (FMP)** website: an oral-history site about the Fenway neighborhood in Boston, to be built on [Ghost](https://ghost.org). FMP is a project of [bitsandflow](https://bitsandflow.com), with technical work by Northeastern University PHIL3000 service-learning students (Fall 2026).

**Current focus:** site structure and content. Features like AR, synced transcripts and site search are parked for later.

**Ground rule:** everything on the site is added and updated in the Ghost editor (posts, pages, tags, snippets), so people who aren't technical can run it. See [`MANUAL.md`](MANUAL.md).

## What's here

| File | What it is |
|---|---|
| [`FMP-wireframe.html`](FMP-wireframe.html) | Clickable wireframe of the whole site. Open it in any browser |
| [`FMP-content-by-page.md`](FMP-content-by-page.md) | What content goes on each page: every piece, its type, suggested length, where it goes in Ghost, and who provides it |
| [`RESOURCES.md`](RESOURCES.md) | Data, maps and research for content: Boston Planning Department research tools, map and census sources |
| [`PROBLEMS.md`](PROBLEMS.md) | Running log of known problems and limits, how each will be fixed, and their status |
| [`dev/sample-content/`](dev/sample-content/) | Developer only: a script that builds invented sample content (every post type, pages, tags) to import into a local Ghost for building the theme |
| [`MANUAL.md`](MANUAL.md) | Step-by-step manual for editors: adding people, events, places and scans, snippets, tags, updating pages. No technical knowledge needed |
| [`FMP-site-structure.md`](FMP-site-structure.md) | Sitemap, page-by-page layouts, look and feel, what Ghost can and can't do, decisions made and still open, and the build plan for the theme |
| [`FMP-ghost-site-brief.md`](FMP-ghost-site-brief.md) | Background: what the project lead wants, Ghost explained in plain English, hosting and media limits, open questions, clip inventory template |
| [`ghost-nonprofit-platform-spec.md`](ghost-nonprofit-platform-spec.md) | Reference spec shared by the project lead (10/30/2026). It mostly describes the bitsandflow events/journal site, not FMP |

## Viewing the wireframe

Download or clone the repo and double-click `FMP-wireframe.html`. No server or install is needed.

- The **three-line menu** (top right) moves between sections.
- Click the places in the map key, timeline events, people cards and scrapbook items to open their pages. Map pins are deliberately not clickable in v1.
- The **wireframe note** under each page explains how it would be built in Ghost.

To share it as a live link, turn on GitHub Pages for this repo (Settings → Pages) and point it at `FMP-wireframe.html`.

## Site at a glance

```
Home ─ mission, overview, four doors in
├── Places   static map with numbered pins + key by area → place profile (story, census data, buildings today)
├── Issues   scrollable timeline, sections with their own overview → event story (photos, clip)
├── People   "book" of notable people → person profile (main home for interview clips)
├── Ephemera digital scrapbook of scans (flyers, letters, clippings…) → item page
├── Events   simple list, updated by hand
├── About    project story, team, partners
└── Support  donate, volunteer, share your story (smaller menu link)
```

Look: minimalist and editorial (modeled on the La MaMa archive site), white page, logo green `#3EA547` used only as an accent.

## Status

- [x] Gather the project lead's reference material and goals
- [x] Draft sitemap, page layouts and wireframe
- [ ] Settle the open decisions (see `FMP-site-structure.md` §5)
- [ ] Collect the content list from the content team (every section, subpage and piece of content)
- [x] Draft what content goes on each page (`FMP-content-by-page.md`)
- [x] Draft the editor manual (`MANUAL.md`)
- [ ] Confirm content lengths and minimums with the content team; add subcategories
- [ ] Set up the snippets in Ghost and check the manual against the finished site
- [ ] Build the media and clip inventory
- [ ] Pick a Ghost plan (Publisher or higher needed for a custom theme) and set up the account
- [x] Build sample content for development (`dev/sample-content/`)
- [x] Set up the theme repo (private, separate from this one): Source's code, theme renamed to `fmp`, Docker setup, VS Code workspace and tasks (12/11/2026)
- [x] Local Ghost running (Docker): theme passes Ghost's check (compatible with Ghost 6.x), sample content imported with 0 problems (12/11/2026)
- [ ] Work through the open items in `PROBLEMS.md`
- [x] Theme, first design pass: FMP header with the ☰ menu, footer, Archivo font, colors, uppercase titles and labels, and styling for the snippet blocks (details, By the numbers, quotes, clips, buttons) (12/11/2026)
- [x] Local content folder for sorting real content before it goes into Ghost (not in git), with a `post.md` template per content type (12/11/2026)
- [x] Theme: homepage as in the wireframe (mission, hero, the project, four doors, featured voice, next event, support), all filled from Ghost content (12/11/2026)
- [x] Theme: section pages as in the wireframe. Places (map + numbered key by area), Issues (section filters, timeline, section overviews), People (category filters, portrait grid, headphones icon), Ephemera (type filters, scrapbook). All filled from tags; unlisted posts and empty categories left out (12/11/2026)
- [x] Theme: post layouts for places, events, people and ephemera items, each ending with "Connected" (built from link tags), events with Earlier / Later (12/11/2026)
- [x] First real content (local only, consent pending): 11 draft posts from the first two documents. An essay on a 1983 City Council campaign became an Issues event, with a person profile and six newspaper clippings; the Victory Gardens oral-history synthesis became a place, a person and a 1942 event. Loaded with the new content loader (12/11/2026)
- [ ] Theme, next: Events, About and Support pages
- [ ] Content: review the 11 drafts with the content team; settle consent, permissions and sensitive material (PROBLEMS P-31 to P-33)
- [ ] Build the theme (in the private theme repo, starting from Ghost's official [Source](https://github.com/TryGhost/Source) theme)

## Note on privacy

This repo is **public** (agreed with the project lead). Keep it that way safely:

- **No personal names** of team members or contacts. Interviewees only once they've agreed to be published.
- **No contact details:** no emails, phone numbers or home addresses.
- **No unreleased media:** never commit audio, photos, scans or transcripts without cleared consent. Raw interview files stay in the shared drive (the `.gitignore` already blocks common audio and video formats and TIFF scan masters).
- **No keys or passwords:** Ghost API keys, Stripe keys and similar go in a local `.env` file, which git ignores.
