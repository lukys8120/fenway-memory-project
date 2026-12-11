# Sample content for development

An import file for a **local** Ghost (developer only) with at least one post of every content type, all the pages, and the tags, structured exactly as the data model in [`FMP-site-structure.md`](../../FMP-site-structure.md) §2 describes. The theme is built and tested against it.

**Everything in it is invented:** no real people, places, records or interview audio. Images are labelled placeholders, and the audio is a short test tone.

## Build it

```bash
python3 dev/sample-content/build.py
```

- Needs Python 3 and Pillow (`pip3 install pillow`).
- Writes `dev/sample-content/out/fmp-sample-content.zip` (about 400 KB). The `out/` folder isn't committed. Rebuild whenever you need it.
- The script **checks the content against our rules** before writing anything. It stops with a list of problems if a post breaks one:
  - the first tag must be the type
  - event titles must start with `YYYY: `
  - person excerpts must read `years · role`
  - excerpts max 300 characters, tag descriptions max 500
  - every place, person and event needs its link tag
  - tag prefixes must be known
  - HTML must be balanced
  - every image and audio file must exist

## Load it into the local Ghost

1. Start the local Ghost (Docker, see `FMP-site-structure.md` §6) and create the admin account.
2. Optional: clear Ghost's own demo posts with *Delete all content* (in the advanced settings).
3. **Import:** Settings → Import/Export → *Import content* → choose `fmp-sample-content.zip`.
4. **Create the snippets.** Ghost can't import snippets, so the import includes one **draft page per snippet**, named `Snippet source: FMP · …`. For each one:
   1. open it, click into the body and select everything (Cmd/Ctrl + A)
   2. click the snippet icon in the toolbar
   3. save it under the exact name after "Snippet source: " (e.g. `FMP · New place`)

   Keep the drafts as master copies.

## What's inside

**Posts (11)**

| Post | Type | What it tests |
|---|---|---|
| Sample Corner | Place, Area A, pin 1 | The **full** place: then/now photos, story, clip, By the numbers, buildings today, details, links to a person and an event |
| Example Hall | Place, Area A, pin 2 | A **minimal** place: short text, no photo, no numbers, no clip |
| Test Garden | Place, Area B, pin 3 | A second area in the map key, numbers without a clip |
| Sample Tour Stop | Place, `#unlisted` | Must **not** appear in the map key or any list; its own address must still work |
| 1921: Sample early event | Issue: Development, 1920s | Timeline order, 3-photo gallery, link to a place |
| 1965: Sample housing event | Issue: Housing + Community, 1960s | An event in **two sections**, 5-photo gallery (two rows), clip, links to a place and a person |
| 1998: Sample text-only event | Issue: Community, 1990s | A **minimal** event: text only |
| Sample Person One | Person: Activists, `#has-clips`, **Featured** | Portrait, two clips, the homepage "Featured voice", headphones icon, connections |
| Sample Person Two | Person: Residents | A **minimal** person: no portrait, no clips |
| Sample block party flyer | Ephemera: Flyer, 1970s | Scan, transcription, back page, details |
| Sample newspaper clipping | Ephemera: Clipping, 1960s | A landscape scan, a link to an event |

**Pages (8):** Homepage (its excerpt is the mission line; stored in Ghost's own editor format so its pull quote survives the import, see PROBLEMS P-29), Places (feature image = the sample map with pins 1–3), Issues, People, Ephemera, Events (its excerpt = the homepage's "Next event"), About, Support us. The section pages' feature images and excerpts are the homepage doors.

**Snippet sources (7 draft pages):** `FMP · New place`, `New event`, `New person`, `New item`, `By the numbers`, `Details`, `Clip`.

**Tags (32):**
- **Type tags:** the four types.
- **Grouping tags:** 2 areas and 3 Issues sections, all with descriptions (the overviews); 3 People categories; 3 item types; 4 decades.
- **Link tags:** one for each place, person and event.
- **Internal tags:** `#has-clips`, `#unlisted`, `#pin-1` to `#pin-3`.
- **Empty on purpose:** `Artists` and `Letter` have no posts, so the theme can be checked to hide empty filters.

## Hooks for the theme

- **By the numbers** is an HTML block: `<div class="fmp-numbers">`, with `<p><strong>figure</strong> label</p>` rows and a `<p class="fmp-source">` line.
- **Details** is a heading "Details" followed by a bulleted list. **Standing here today** is a heading followed by a bulleted list.
- **Clips** are audio blocks followed by an italic caption line: *speaker · recorded year · length*.
- **Transcriptions** ("Text on the item") are a quote block.

## Tested

Imported into a local Ghost 6 on 12/11/2026 with **0 problems**:
- **Posts:** all 11 posts, each with the type as its first tag; Person One is Featured.
- **Pages:** all 8 pages, plus the 7 snippet drafts.
- **Blocks:** images, galleries, audio, the By the numbers block, quotes, lists and the Donate button all came in as real editor blocks.
- **Headings** get ids (e.g. `id="details"`), which the theme uses to style the lists after them.

**One Ghost quirk:** its zip importer stores each image and audio file twice and may point posts at the `/content/files/…` copy, which Ghost doesn't resize. For the local Ghost, the theme repo has a one-step loader that imports this zip and fixes those paths (see [`PROBLEMS.md`](../../PROBLEMS.md), P-25). If you import by hand in Ghost admin, the images still show; they just aren't resized.

## Changing the sample content

Edit `build.py`: the posts are plain Python calls such as `post("Title", "slug", html, [tags…])`, and the block helpers (`figure`, `gallery`, `clip`, `numbers`, `details`) produce the same blocks the editor makes. Rebuild, and the checks run again.
