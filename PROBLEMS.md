# Fenway Memory Project: Problems and Fixes

*A running log of known problems, limits and risks for the website, and how each one is or will be fixed. Started 12/8/2026. Add new problems at the bottom of the right section using the template at the end. This repo is public: describe problems without names or contact details.*

**Status:** ✅ Fixed (solution decided and documented) · 🔧 Planned (fix known, not done yet) · ❓ Open (needs a decision or a test) · ⚠️ Accepted (a limit we work with)

---

## Ghost's limits

| ID | Problem | Impact | Fix / workaround | Status | Where |
|---|---|---|---|---|---|
| P-01 | Ghost has **no custom fields on posts**. (Ghost's newer custom fields are for members only, checked in Ghost's source 12/8/2026.) | Nowhere to store type, area, years, pin numbers, numbers | Tags with fixed prefixes, title and excerpt conventions, and snippets for the rest | ✅ Fixed | Structure §2 |
| P-02 | Ghost may not accept **publish dates before 1970** | The timeline can't sort by publish date | The year goes at the start of the title (`1965: …`), plus a decade tag. Publish date isn't used for history. Test backdating later | ✅ Fixed (test ❓) | Structure §2, §3 |
| P-03 | **Tag descriptions are max 500 characters** | Limits area and Issues section overviews | 3–4 sentences is enough. If longer overviews are needed, one Ghost page per section | ⚠️ Accepted | Structure §3 (Issues) |
| P-04 | **Excerpts are max 300 characters** | Limits one-line summaries | Excerpts are only for one-line summaries and "years · role" | ⚠️ Accepted | Content by page |
| P-05 | **Snippets are copied** into posts, not linked | Changing a snippet doesn't update older posts | Snippets carry structure only. The look comes from the theme's CSS, so a redesign happens in one place | ✅ Fixed | Structure §2 (Snippets) |
| P-06 | **Snippets can't be imported** | They'd have to be rebuilt by hand on every new Ghost | The sample content includes a draft "Snippet source" page per snippet: open, select all, save as snippet | 🔧 Planned | `dev/sample-content/README.md` |
| P-07 | Ghost's built-in **search only covers titles and excerpts** | Search wouldn't find words inside stories | Search is parked for now | ⚠️ Accepted (parked) | Brief §5 |
| P-08 | A **gallery block holds at most 9 images** | Long documents or big photo sets | Use several galleries, or a PDF file block for long documents | ⚠️ Accepted | Manual §7 |
| P-09 | Ghost's **Starter theme is behind on Ghost 6.x** | A theme built on it would miss current features | Build on a fork of Ghost's official Source theme | ✅ Fixed | Brief §1, Structure §6 |

## Content and editing

| ID | Problem | Impact | Fix / workaround | Status | Where |
|---|---|---|---|---|---|
| P-10 | The Publisher plan allows **only 3 staff logins** | Not every volunteer can log in | A few editors enter content from the content sheet, or the project moves to the Business plan (15 logins) | ❓ Open: decide with the project lead | Structure §5 (Q10) |
| P-11 | **Typos create duplicate tags** ("Housing" vs. "housing ") | Content splits across two tags and goes missing from lists | A master tag list; only Editors create tags; a monthly check of the Tags screen | ✅ Fixed (process) | Manual §9, §14 |
| P-12 | **By the numbers is an HTML block** that an editor could break | That block shows as plain text | Only change the dashes; if broken, delete it and insert the snippet again. The rest of the page is unaffected | ⚠️ Accepted | Manual §8 |
| P-13 | The homepage can't reliably **play the featured person's clip** | Fragile code if forced | The Featured voice shows name, portrait and "years · role", and links to their clips | ✅ Fixed | Content by page (Home) |
| P-14 | **Map pins aren't data:** a new place means updating the map image outside Ghost | Adding a place takes two people | Pin number stored as a `#pin-N` tag; the map design file is kept; the website team updates the image. Interactive map later | ⚠️ Accepted for v1 | Structure §3 (Places) |
| P-15 | **Content lengths and "minimum to publish"** not agreed | Posts may be inconsistent | Confirm the suggested lengths and minimums with the content team | ❓ Open | Content by page |
| P-31 | **Interview material includes sensitive passages:** personal health and grief details about private people, pseudonymous interviewees, and a historically significant but sensitive part of the Fens' history that one interviewee hesitated to discuss on record | Publishing without care could harm people or break trust | Left out of the first drafts. The content team decides with the interviewees (or their releases) what can be told, and how | ❓ Open | Content by page; consent rules |
| P-32 | **Newspaper scans** (community and city papers, 1970s–80s) are someone else's published material | Can't go on the live site without permission | Local drafts only for now. Ask each paper or rights holder; credit them on every item | ❓ Open | Ephemera drafts |
| P-33 | **Real areas and categories aren't set yet:** the first drafts needed one, so they added a "Back Bay Fens" area and a "Gardeners" People category as working choices | Tags could multiply or clash with the final list | Confirm or rename them when the content team settles the master tag list | ❓ Open | Structure §5 (Q1, Q6) |

## Media and privacy

| ID | Problem | Impact | Fix / workaround | Status | Where |
|---|---|---|---|---|---|
| P-16 | **Files uploaded to drafts**, or while the site is in private mode, can still be reached by their direct address | Uncleared material could leak | Only upload material whose consent is recorded | ⚠️ Accepted (rule) | Manual §12, Brief §4 |
| P-17 | **Unlisted posts** stay in the sitemap and may show in Ghost's search | Hidden tour stops could be found | `#unlisted` hides them from lists in the theme; add a "noindex" setting; test that the direct link still works. Confirmed 12/11/2026: until the theme filters it, the sample unlisted post still shows on the homepage | 🔧 Planned (theme + test) | Brief §4 |
| P-18 | **This repo is public** | Names, contacts or media could be exposed | Privacy rules in the README; `.gitignore` blocks audio, video, scan masters and build output; sample content is invented | ✅ Fixed (rules) | README |

## Building and development

| ID | Problem | Impact | Fix / workaround | Status | Where |
|---|---|---|---|---|---|
| P-19 | **Docker wasn't installed** on the development laptop | No local Ghost to build the theme against | Docker Desktop installed; the local Ghost 6 runs at `localhost:2368` with the theme mounted and rebuilding on save | ✅ Fixed (12/11/2026) | Structure §6 |
| P-20 | The **sample content hadn't been imported** into a real Ghost | The import could fail or convert blocks differently | Imported into the local Ghost 6 with **0 problems**: 11 posts (first tag = type on all), 8 pages, 7 snippet drafts, all tags. Images, galleries, audio, the By the numbers block, quotes, lists and the button all came in as real editor blocks | ✅ Fixed (12/11/2026) | `dev/sample-content/` |
| P-21 | **Styling hooks to confirm after the first import:** heading ids and the Donate button | The theme might need another way to find these blocks | Confirmed: Ghost gives headings ids (`id="details"`, `id="by-the-numbers"`…), so the theme can style the list after each heading; the Donate button imports as a real button block | ✅ Fixed (12/11/2026) | `dev/sample-content/README.md` |
| P-22 | **Page addresses vs. clean section addresses:** pages called `people`, `places`… and `routes.yaml` addresses like `/people/` could clash | Wrong page shown at an address | Decide the routes when building the theme; rename page slugs if needed | ❓ Open | Structure §6 |
| P-25 | **Ghost's zip importer stores each image and audio file twice** and may point posts at the `/content/files/…` copy, which Ghost doesn't resize | Sample images wouldn't get Ghost's smaller sizes | A loader script in the theme repo imports the sample content and points posts back at `/content/images/` and `/content/media/` | ✅ Fixed (workaround, 12/11/2026) | Theme repo, `dev/load-sample-content.py` |
| P-26 | The **local Ghost crash-looped** at start: it tries to take ownership of the mounted theme folder (including `.git`), which macOS refuses | Ghost wouldn't start locally | Run Ghost as its own `node` user in the Docker setup | ✅ Fixed (12/11/2026) | Theme repo, `docker-compose.yml` |
| P-27 | In development mode Ghost kept its **database inside the container**, so recreating it wiped the local content | Local content lost on restart | Database file moved into the saved Docker volume; checked that content survives a restart | ✅ Fixed (12/11/2026) | Theme repo, `docker-compose.yml` |
| P-28 | Local sign-in asked for an **email code** (new-device check), but the local Ghost has no email | Couldn't sign in by script | Check switched off **for the local Ghost only**; the live site keeps it | ✅ Fixed (local only) | Theme repo, `docker-compose.yml` |
| P-29 | Ghost's HTML importer turns **every quote into the normal style**, so imported content can't contain the pull quote (the editor's second quote style) | Imported homepage text lost its pull quote | The sample content stores the Homepage page in Ghost's own editor format (Lexical), where the pull quote survives. Editors aren't affected: in the editor it's just the quote button clicked twice | ✅ Fixed (workaround, 12/11/2026) | `dev/sample-content/build.py` |
| P-30 | Ghost 6 lists (`{{#get}}`) show **at most 100 posts** each ("all" isn't supported) | A section with more than 100 places, events, people or items would cut off | 100 per list is plenty for now. If a section grows past it, add paging or split the list (e.g. by decade or area) | ⚠️ Accepted (watch) | Theme repo, `partials/fmp/` |

## Documentation

| ID | Problem | Impact | Fix / workaround | Status | Where |
|---|---|---|---|---|---|
| P-23 | The **data diagram** in the structure file couldn't be previewed before pushing | It might not draw on GitHub | Open the file on GitHub and check §2 | ❓ Open: quick check | Structure §2 |
| P-24 | The **manual was written before the site exists** | Screen names or steps may differ | Check it against the finished site; a non-technical volunteer tests it before launch | 🔧 Planned | `MANUAL.md` |

---

## Adding a problem

Copy this row into the right section, give it the next free number, and update the status as it moves along (add the date when it's fixed):

```
| P-34 | What's wrong | Who or what it affects | How it will be fixed | ❓ Open | Where it's documented |
```
