# Site contract (Milestone 2)

This file freezes the interfaces between the parts of purelyfreefonts.com, so that several people or agents can build them at once. Each part may change freely inside itself, but a change to anything named here is a contract change: agree it with the lead engineer first, then update this file, the schema and the tests in the same pull request.

`tests/test_site_contracts.py` checks the parts of this file that a machine can check: the JS parts table, the CSS tokens, the template blocks, the sample catalog and its names, and section 11's codes and worked example.

Contents:

1. [Data in](#1-data-in)
2. [Build output](#2-build-output)
3. [Templates](#3-templates)
4. [DOM](#4-dom)
5. [JS parts](#5-js-parts)
6. [CSS parts and tokens](#6-css-parts-and-tokens)
7. [List index JSON](#7-list-index-json)
8. [Details JSON](#8-details-json)
9. [URL hash](#9-url-hash)
10. [Milestone 3 hook (`globalThis.tff`)](#10-milestone-3-hook-globalthistff)
11. [Match JSON](#11-match-json)

## 1. Data in

- **`catalog-site.json`**, schema `schemas/catalog-site.schema.json` (`schema_version` `1.0.0`, frozen by Milestone 1 step 20 on 2026-09-30; a change to a v1 field needs v2, owner ruling `site_fields_v1`). `tff_site.data.validate` runs the schema and then the cross-reference checks the schema can't express (`semantic_errors`). `tff-site validate FILE` prints `valid (1.0.0), N fonts`.
  - **Stricter than JSON:** a key repeated in one object, `NaN` and `Infinity` make the file invalid (`tff_site.data.loads`), because the schema would check only one of the repeated values while the page showed another. So does nesting more than 64 levels deep anywhere in the file (`data.MAX_DEPTH`; the catalog nests 6 and `names.json` 5), which would otherwise end in a traceback from a serialiser or a validator.
- **`names.json`**, schema `schemas/names.schema.json` (`0.1.0-draft`; docs/catalog-schema.md): the names of the catalog's run, from which the build derives the hopper's match file (section 11; the owner's ruling of 2026-10-22, `inventory_match_data_site_build`). By default it is the file beside the catalog, its name with `catalog-site` read as `names` (`build/names.json`; for the sample, `tests/fixtures/names.sample.json`); `tff-site build --names F` takes another. The build fails unless the file is at `0.1.0-draft`, has the catalog's `run.date` and `run.method_version`, lists exactly the catalog's fonts as `in_catalog` families, each under the catalog's family name, and holds every catalog alias with its relation (`tff_site.matchfile.names_errors`). It checks in stages, its schema version first, then its shape, then its run and families, and lists every problem of the first stage that has one at once (a file at another schema version gets that problem alone). CI validates the committed file against its schema, so the build checks only what the match file relies on, and that no object holds a key the schema doesn't allow (nothing unread can hide in the file), and names each problem of shape by its JSON pointer (at most 20).
  - **The reviewed list** beside it, `names.reviewed.toml` (`build/names.reviewed.toml`; the sample's `tests/fixtures/names.sample.reviewed.toml`; beside `--names F`, its name with `.json` read as `.reviewed.toml`): the owner's reviewed ambiguous names, recodes and names that fonts install under (section 11). No pipeline stage writes it.
  - **The sample's names** are synthetic like the sample: its 40 fonts as `in_catalog` families with their aliases; a bundle, a related and a sibling name; a build alias, "Sample Mono 20 Gen", that the sample's reviewed list recodes as related, as `build/names.reviewed.toml` recodes HackGen; a reviewed name, "Sample Sans 03 L", that the sample's reviewed list adds as a build of Sample Sans 03, as `build/names.reviewed.toml` adds Meslo LG L; three families outside the catalog (`Sample Held 41`, held back; `Sample Sans 06 Black`, whose name is also Sample Sans 06's Black weight, ambiguous as Archivo Black is; `Sample Sans 01 Tight`, distinct from Sample Sans 01); and three ineligible names. Its match file holds every code of section 11.
- **Wording** in the catalog (view labels and measures lines, tiers, license classes, the Nerd Font marker and legend, source credits, system labels) comes from `config/site.toml`, the one home for the owner's wording rulings about the data; Milestone 1's export copies it, and a contract test keeps the sample equal to it.
  - **The views' names, read at build time** (the owner's site ruling of 2026-10-07, `view_labels_short`): the views are "Overall", "Chosen (desktop)", "Installed (desktop)", "Projects", "Coding" and "Developers & apps" (Rising unchanged and unavailable). Only a monthly refresh writes the catalog, and rebuilding the committed one before the first live refresh would move its scores (`tff-catalog validate --committed` fails), so the committed `build/catalog-site.json` still carries the old names ("Desktop: most chosen", "Used in projects", …). Until that refresh copies the new ones, `tff_site.views` reads `config/site.toml`'s `[[views]]` with `tomllib` (no `tff_catalog` import) and the build shows config's `label` and `measures` for each view, by key, wherever the site's own code or templates name a view: the rank select and its measures line, the list index, the details payload, and on the methodology page the list of ranks and the template's own sentences that name one (`method.view_labels`, by key, so no template spells a view's name). The prose the methodology page takes from `docs/ranking-methodology.md` (§1 and §5) is not overridden: it keeps the document's own words ("most chosen", "most installed", "Used in projects") until that document is edited. Since the scoring-method port ([docs/milestone-method.md](../docs/milestone-method.md) step 3) the views' order and the retired ones are config's too: the list opens on Projects, config's first view (`default_rank_project`), and a view config marks `retired = true`, Overall (`overall_retired`), gets `available: false`, though the committed catalog of 2026-09-26 lists Overall first and available. Which views there are, and `available` for the others, stay the catalog's, and the catalog file is left as it is, the record of what was published (`version.txt` hashes it as read). So until the refresh the page and the catalog differ in those fields only. The keys must match: a view that config names and the catalog lacks, or the other way round, fails the build. `tests/site/test_views.py` checks that the committed catalog differs from config only in labels, measures lines, order and the retired view's `available`, so once the refresh carries config's views the override changes nothing. `views.CONFIG_PATH` is `config/site.toml` in the checkout the build runs from (CI's site jobs and `ops/deploy.sh` build in one); `build(site_config=…)` takes another file.
  - The page's own text (the list page's lead, the filter and sort labels, the About page's note "Why isn't my favorite free font here?", the footer's privacy line and the nav's Tip Jar link) lives in the templates, and where the owner ruled on it, a test holds it to the ruling in `data/reviews/site/`.
- **Nerd Font builds** (owner rulings of 2026-09-28 and 2026-09-29, TASK-2, and the site rulings of 2026-10-05, `nerd_tag` and `details_nerd_box_dropped`). A font whose `links.nerd` is set has a Nerd Font build: its row has the tag "Nerd Font available" (badge `nerd`, section 3), the details panel lists the build's link, whose own text gives the build's name (section 4), and the "Nerd Font available" filter keeps only these fonts. The page shows none of the catalog's `nerd` wording, which stays in the data (frozen in v1) and in the details payload: no `nerd.marker` ("NF"), since the details panel dropped the fixed-width "NF" box before the link, and no `nerd.legend`, whose caution about the icons' licenses moves into the details panel with PLAN-REVIEWERS-1.md step 7e (`nerd_caution_in_details`). Like "Official:", the line leads with a visible "Nerd Font:" (site ruling of 2026-10-06, `details_nerd_lead_in`): a maker's own build can be named "<family> NF" ("Cascadia Code NF", 9 of the 70 on the real list), which says "Nerd Font" nowhere. The sample gives one to `sample-mono-02` (a Nerd Fonts folder) and `sample-mono-13` (a maker's own build).
  - `links.nerd` is null, so the font shows no tag, no Nerd link and no filter match, when the font has no build, when the build's link failed the link check recorded for the run's date (the font stays listed; the link is back once a check passes, and `review.md` flags it), or when the owner hides the build (`config/nerd-hidden.toml`, with the reason). The site never decides any of this itself: it shows what the data gives.
- **Scores.** Each rank entry carries `score`, the engine's fused score on the shared z scale (a number for every ranked entry; a number or null for an unranked one, as in `catalog.json`). The list shows max(1, ⌈100·clip(`score` / 3, 0, 1)⌉) as a bar where the number was (site rulings of 2026-09-29, `score_display` and `score_held_fonts`; the linear score of 2026-10-01, `q11_display_linear` and `q30_display_ends`, in every view since 2026-10-19, `score_display_linear_all_views`, replacing `score_curve`'s 100·Φ(score)). The sample's scores are synthetic, falling with `order`. Each rank entry also carries `previous_score`, the font's score in the last published catalog, or null if it had none; the site doesn't use it yet (Backlog TASK-4's rising and falling markers wait). Until a monthly refresh has been merged it equals `score`, so nothing can show as moved (owner ruling of 2026-09-30, `score_previous_bootstrap`); the sample's equal their scores.
- **The sample**, `tests/fixtures/catalog-site.sample.json`: 40 invented fonts (`"synthetic": true`, ids `sample-*`, families `Sample …`). Five of them point `font_file` at the real OFL files pinned in `tests/fixtures/specimen-fonts.toml`, so specimens and "Type your own text" run on real outlines: `sample-sans-01` (Inter), `sample-mono-02` (JetBrains Mono), `sample-sans-05` (Source Sans 3, CFF), `sample-display-10` (Orbitron, basic Latin only) and `sample-script-12` (Lobster).
- **Specimens.** `preview.path` is `specimens/<id>.svg`, relative to the directory holding the data file: `build/specimens/` for real data, `tests/fixtures/specimens/` for the sample. The build checks each one's sha256, then serves it as `/assets/specimens/<id>.<h>.svg` (section 2). A row shows only the family's name (the owner's site rulings of 2026-10-05, `specimen_name_only_list` and `specimen_trim_served`): until `build/specimens` is redrawn names-only, a two-line specimen whose sha256 is pinned in `src/tff_site/trim.sha256` (the 557 committed ones and the sample's 5) is served cut down to its name line by `tff_site.trim`, in a view box as wide as the name's ink and as tall as its line. In 6 of them the sample line had shifted the drawing right, and the name moves back by the amount `trim.SHIFTS` records for that file, so every cut draws exactly the path `render(name_only=True)` draws from its font. A font flagged `specimen_name_only` and any file that isn't pinned are served as they are. A specimen may not contain `<script`, `<foreignObject`, an `on…=` handler, or an `href` other than `#…` (a link inside the file); the build refuses it.
  - **Placeholder:** a `preview.sha256` of 64 zeros means "not rendered yet". The build treats it as no preview ("Preview not available yet") instead of failing. In the sample, the five fonts with real font files carry the hashes of their committed specimens, `tests/fixtures/specimens/*.svg`, and the contract test requires the two to match (a changed sample line means regenerating both with `tests.specimens.regen`); the other fonts keep the placeholder.
- **Font files** for "Type your own text" come from the cache `~/.cache/tff/fonts/<sha256>`, filled by `tff-site fetch-fonts`. The build never downloads anything. A `font_file.url` of the form `<archive>.zip#<member>` names a font that upstream publishes only inside a release archive: `fetch-fonts` downloads the archive once per run, extracts that member unchanged and keeps it only when its size and sha256 match.
- **Wording for enums** lives in `tff_site.data` (`UNRANKED_LABELS`, `STATE_LABELS`) and reaches the page through the JSON payloads, so the script holds no copy. The per-source state `censored` reads "below the floor".
- **Destination names** for links ("links name their destination"), used by the build for row links and by `Details` for panel links:
  1. `link.label` when the data gives one;
  2. `https://github.com/<owner>/<repo>…` → `GitHub: <owner>/<repo>`;
  3. `https://fonts.google.com/…` → `Google Fonts`;
  4. otherwise the host name without a leading `www.`.

  A primary link may carry `link.note`, a sentence `Details` shows as `p.details-link-note` under the panel's links (Metropolis: why an archived mirror is its official download).

  A Nerd Font build's link, `links.nerd`, always has a `label`, which names the build. Its text names the build and then the destination by rules 2 to 4: `<label> (<destination>)`, "SauceCodePro Nerd Font (GitHub: ryanoasis/nerd-fonts)" (`tff_site.data.nerd_link_text`, `Details.nerdText`).

## 2. Build output

`tff-site build` writes one directory (default `build/site/`, gitignored). It is offline and byte-identical for the same inputs. `<h>` is the first 10 hex digits of the file's sha256. Every path matches `^([a-z0-9][a-z0-9._-]*/)*[a-z0-9][a-z0-9._-]*$`, the deploy receiver's rule.

| Path | Contents | Cache-Control (from `ops/caddy/site.caddy`) |
|---|---|---|
| `index.html` | the list, server-rendered in the default rank's order, Projects (section 7) | `no-cache, no-transform` |
| `methodology/index.html`, `privacy/index.html`, `about/index.html` | the content pages | `no-cache, no-transform` |
| `404.html` | served with status 404 by Caddy's `handle_errors` | `no-cache, no-transform` |
| `robots.txt`, `sitemap.xml` | per M2-D8 | `no-cache, no-transform` |
| `version.txt` | `commit=`, `run_date=`, `method_version=`, `catalog_sha256=` (the sha256 of the `catalog-site.json` file's bytes), `names_sha256=` and `reviewed_sha256=` (the sha256 of the bytes of `names.json` and of the reviewed list beside it, of no bytes when there is none: the match file's inputs, section 11), `schema=catalog-site/1`, one per line; never a build time | `no-cache, no-transform` |
| `favicon.ico`, `favicon.svg`, `apple-touch-icon.png`, `share.png`, `wordmark.svg` | copied from `site/static/` (these five files only; `site/static/_src/` holds their generators and sources and is never published). `wordmark.svg` is the header's wordmark, the owner's "Purely Free Fonts" plate in his typeface Purely Constructed at brush 102 (near-black outlines on a white rectangle): his file from his typeface project pointforms, byte for byte, pinned by sha256 in `tests/site/test_shell.py` (AUTHORITY.md, "Headline font") | `no-cache, no-transform` |
| `assets/app.<h>.js` | the page's script: the page's parts of `site/js/` concatenated (section 5) | `public, max-age=31536000, immutable` |
| `assets/matcher.<h>.js` | the hopper's parser and matcher, a script module of their own: the matcher's parts of `site/js/` concatenated (section 5); loaded only once a visitor's list arrives (section 11) | immutable |
| `assets/style.<h>.css` | the one stylesheet: `site/css/*.css` concatenated (section 6) | immutable |
| `assets/list.<h>.json` | the list index (section 7) | immutable |
| `assets/details.<h>.json` | the details payload (section 8), fetched on first use | immutable |
| `assets/match.<h>.json` | the hopper's match data (section 11), from `names.json` and the reviewed list; fetched only once a visitor's list arrives | immutable |
| `assets/specimens/<id>.<h>.svg` | one specimen per font with a preview | immutable |
| `assets/fonts/<id>.<h>.<ext>` | the unchanged upstream font file, for "Type your own text" | immutable |
| `assets/ui/arimo.<h>.woff2`, `assets/ui/arimo-italic.<h>.woff2` | the interface font, Arimo upright and italic, cut to Latin in `site/static/fonts/` (section 6) | immutable |
| `blog/index.html` | the blog, newest post first (only once a post is published, below) | `no-cache, no-transform` |
| `blog/<slug>/index.html` | one page per post | `no-cache, no-transform` |
| `blog/feed.xml` | the blog's Atom feed (RFC 4287) | `no-cache, no-transform` |
| `assets/blog/<slug>.<h>.<ext>` | an image in a post, PNG or SVG; `<slug>` is the post's | immutable |

**The blog** (M2-D12, Milestone 2 step 7b; `tff_site.blog`):

- **Posts** are `site/content/blog/<yyyy-mm-dd>-<slug>.md`: YAML front matter with `title`, `date` and `description`, and optionally `updated` and `draft`, then Markdown (step 7's `render_markdown`, raw HTML off, headings from `##`). The build fails on a missing, unknown or repeated field, a value of the wrong kind, a file name whose date isn't the front matter's `date`, a repeated slug, or a slug that isn't a page directory under the path rule above (lowercase letters, digits and hyphens, starting with a letter or digit). Every post is checked, drafts included.
- **Dates** come only from the front matter, never from file times or the build time, so the build stays byte-identical. Posts are shown newest first (by `date`, then slug).
- **Drafts** (`draft: true`) are published only by `tff-site build --drafts`, which the staging deploy uses. Until a post is published, the build writes no `blog/` file and no Blog link (`site.blog` is none, section 3).
- **Images** sit beside their post and are named in it by file name alone (`![What it shows](chart.png)`); PNG and SVG only, since those are the deploy's image extensions, and an SVG may hold no script, event handler or link. The build fails on an image with no alt text. The `<img>` carries the image's `width` and `height`.
- **Pages** load no script, are in `sitemap.xml`, and each post page gives its license, CC BY-SA 4.0 (LICENSE-DATA covers `site/content/blog/`). The feed's text uses absolute URLs.

## 3. Templates

Jinja2 with `autoescape=True`, `StrictUndefined`, `trim_blocks`, `lstrip_blocks` and `keep_trailing_newline`. No template may contain an inline `<script>` (only `<script type="module" src>`), a `<style>` element, a `style=""` or `on…=""` attribute, or a `<form>` (the CSP has `form-action 'none'`), but for the hopper's `form#mine-form` (section 4), which never submits.

**Files:** `base.html.j2` (the shell); `index.html.j2`, `_list.html.j2`, `_row.html.j2`, `_filters.html.j2` (the list; `_list.html.j2` holds the whole list so a later `/check/` page can include it unchanged); `methodology.html.j2`, `privacy.html.j2`, `about.html.j2`, `404.html.j2`; `blog.html.j2`, `blog-post.html.j2`, `blog-feed.xml.j2` (the blog); `sitemap.xml.j2`, `robots.txt.j2`.

**Pages.** The list page `/` is `index.html.j2` with the `list` context below. Every other page comes from `tff_site.pages.page_contexts(doc)`, keyed by URL path, and its template and output file follow from the path: `/x/` → `x.html.j2` → `x/index.html`, and `/f.ext` → `f.ext.j2` → `f.ext`. `/404.html`, `/robots.txt` and `/sitemap.xml` get a default context when `page_contexts` leaves them out. Content pages, the 404 included, also get `heading`, plus `content` (rendered Markdown) or, on `/methodology/`, `method`. The blog's pages come from `tff_site.blog.page_contexts(posts)`, only once a post is published (section 2), and `tff_site.blog.page_files` names their files: `/blog/` → `blog.html.j2` → `blog/index.html`, `/blog/<slug>/` → `blog-post.html.j2` → `blog/<slug>/index.html`, and `/blog/feed.xml` → `blog-feed.xml.j2` → `blog/feed.xml`. None of them loads a script (they override `scripts` with nothing).

**Blocks in `base.html.j2`:**

| Block | Holds | Default |
|---|---|---|
| `title` | the `<title>` text; also used for `og:title` | `page.title` |
| `description` | the meta description; also `og:description` | `page.description` |
| `scripts` | the script tag, in `<head>` (modules are deferred) | the page's module (section 5); a page without JS overrides it with nothing |
| `head` | extra `<head>` tags, such as the list index `<link rel="preload">` | empty |
| `header` | inside `<header class="site-header">`: the wordmark, linked home, and the `Site` navigation, which ends with `li#tip`, the Tip Jar link, when `site.tip_url` is set | wordmark and nav |
| `main` | inside `<main id="main" tabindex="-1">`: the page's one `<h1>` and content | empty |
| `footer` | inside `<footer class="site-footer">`: everything below | feedback, privacy line, data date, Privacy link and source link |
| `feedback` | inside `<div class="feedback" id="feedback">`: the one feedback spot, the same on every page | issue forms and email |

**Context every page gets:**

| Name | Fields |
|---|---|
| `site` | `name` ("Purely Free Fonts"), `base_url` ("https://purelyfreefonts.com"), `repo_url`, `feedback` {`issues_url`, `email`, `mailto`}, `tip_url` (the live Stripe link from ops/DONATIONS.md, since M2 step 8; none leaves out the nav's Tip Jar link, the tip pitch that ends the About page's note and the Privacy page's Tips section, which names both links), `blog` (none until a post is published; then {`url` "/blog/", `feed_url` "/blog/feed.xml"}, which adds the nav's Blog link and a `<link rel="alternate">` to the feed) |
| `page` | `path` ("/", "/methodology/" …), `title`, `description`, `canonical` (false on the 404 page) |
| `assets` | `css`, `js` and `font`, the upright interface font that `base.html.j2` preloads (hashed URLs) |
| `build` | `commit`, `run_date` |
| `urls` | the absolute URLs of the canonical pages, sorted by path, for the sitemap |

**Extra context for `index.html.j2`**, as `list`:

| Field | Contents |
|---|---|
| `views` | the available views, `{key, label, measures}`, in config order, with `label` and `measures` from `config/site.toml` (section 1); the first is the default, Projects (`project`: M2-D1, amended 2026-09-30, `default_rank_project`), and the build fails if it isn't. The retired Overall rank (`retired = true` in config) is left out, so it is never offered |
| `categories` | `{value, label}`: `sans-serif` Sans serif, `serif` Serif, `display` Display, `handwriting` Handwriting, `monospace` Monospace |
| `credit_filter` | true when some font needs credit (`attribution_required`): only then is "No credit required" shown (owner ruling of 2026-09-30, `license_filter`) |
| `systems_os` | `{value, label}`: `windows` Windows, `macos` macOS, `linux` Linux, `android` Android |
| `mine_commands` | the hopper's "Make the list", `tff_site.data.MINE_COMMANDS`: one `{os, label, tested, where, command, after}` per system, Linux, macOS and Windows, `tested` true for Linux only (`inventory_linux_tested_only`); `command` is shown and copied exactly as written (section 4) |
| `total` | number of fonts |
| `score_words` | `data.SCORE_WORDS`: the words around a score for screen readers, and the held tag's (section 7) |
| `index_url`, `details_url`, `match_url`, `matcher_url` | hashed URLs of the three payloads, the list index, the details and the hopper's match file, and of the hopper's matcher module (section 11) |
| `rows` | one per font, in server order (section 7): `id`, `family`, `label` (the rank label in the default rank, Projects), `category_label` (of the site category, `tff_site.data.site_category`: Monospace for every monospaced font), `license_name`, `score` (the default rank's score, or none), `held` (whether the default rank holds the font back: its hollow bar and held tag), `unranked`, `badges` [{`key`, `text`}], `specimen` {`url`, `width`, `height`} or none (`width` and `height` are the no-script `<img>`'s display size: 64 px high, the wide-screen `--spec-h` box, and as wide as the SVG's aspect ratio makes it; phones show it 48 px high), `fallback` (none, `"license"` or `"failed"`), `download` {`url`, `label`} |

Badge keys, in this order: `variable` ("Adjustable weight", owner ruling of 2026-09-30, `variable_label`), `nerd` ("Nerd Font available": a font with a Nerd Font build, `links.nerd`; the owner's site ruling of 2026-10-05, `nerd_tag`, in place of the "NF" marker beside the name), `limited` ("Limited accents"), `attribution` ("Credit required"), `preinstalled` ("Comes with Ubuntu, Fedora Workstation and 4 more": the label of each system that ships the font, best-known first in `tff_site.data.SYSTEM_ORDER`, which is the order of the owner's site ruling of 2026-11-21, any system it lacks after them in catalog order; up to three, or else the first two and a count of the rest, so never "and 1 more"; the details name every one; `tff_site.build.comes_with`, `comes_with_names_systems`, `comes_with_up_to_three`), `new` ("New"), then a held row's `held` ("Score from one kind of source", section 4, "The score"), which follows the row's view, not the font, so `rows[].badges` leaves it out and the template adds it from `rows[].held`. Kept short (owner ruling of 2026-09-30, `filters_layout`): there is no "Monospace" badge (the category says it) or "Not redistributable" one (Rule 3), and "Pulled in by" is in the details panel. `preinstalled` is the tag that explains "Not ranked: no evidence of deliberate installs" in *most chosen* (Milestone 2 step 3); the details panel names the packages.

**Extra context for the blog pages** (`tff_site.blog.page_contexts`); dates are `yyyy-mm-dd` text:

| Page | Context |
|---|---|
| `/blog/` | `heading` ("Blog"), `posts`: one per published post, newest first, each {`url`, `title`, `date`, `updated` (or none), `description`, `draft`} |
| `/blog/<slug>/` | `heading` (the post's title), `post`: the same fields plus `content` (the rendered Markdown) and `license` {`name` ("CC BY-SA 4.0"), `url`, `scope_url` (LICENSE-DATA on GitHub)} |
| `/blog/feed.xml` | `feed`: `id`, `title`, `subtitle`, `self_url`, `alternate_url`, `updated`, `rights`, `entries` [{`id`, `url`, `title`, `published`, `updated`, `summary`, `content`}]; every URL absolute, every time RFC 3339 (midnight UTC of the front matter's date), `content` the post's HTML as text for a `type="html"` element |

## 4. DOM

Ids, classes, `data-` attributes and ARIA below are the contract; visible text is illustrative. Every page has one `<h1>`, the landmarks `header`, `nav`, `main` and `footer`, and the skip link `a.skip-link[href="#main"]` first in `<body>`.

### The list page

```html
<main id="main" tabindex="-1">
  <h1 class="list-title">…</h1>
  <p class="lead">Every font here is free for any personal or commercial use, and you may share the files.
    <span class="visually-hidden-phone">They are ranked by …</span></p>   <!-- phones: the first sentence only -->
  <div class="layout">
    <search id="filters" class="filters" aria-label="Filter fonts" hidden>  <!-- the script removes hidden -->
      <div class="filters-bar">                                       <!-- always visible: search and rank -->
        <label for="f-q" class="visually-hidden-phone">Search fonts</label>
        <input id="f-q" name="q" type="search" maxlength="100" autocomplete="off" spellcheck="false"
          placeholder="Search">                                        <!-- the placeholder shows on phones only -->
        <label for="f-rank" class="visually-hidden-phone">Measure</label>
        <select id="f-rank" name="rank" aria-describedby="f-rank-measures">…one option per available view…</select>
        <p id="f-rank-measures" class="measures visually-hidden-phone">…the view's measures line…</p>
        <button type="button" id="f-toggle" class="filters-toggle" aria-expanded="false" aria-controls="f-more">
          Filters<span class="filters-count"> (3)</span></button>             <!-- narrow screens only -->
      </div>
      <div id="f-more" class="filters-more">
        <button type="button" id="f-clear">Clear filters</button>        <!-- first, at the right (S8) -->
        <fieldset id="f-cat" class="pills"><legend>Category</legend>      <!-- radios drawn as pills -->
          <input type="radio" id="f-cat-all" name="cat" value="" checked> …
          <input type="radio" id="f-cat-serif" name="cat" value="serif"> …  <!-- f-cat-<value> -->
        </fieldset>
        <fieldset id="f-type"><legend>Features</legend>
          <input type="checkbox" id="f-var" name="var" value="1">  <!-- Adjustable weight (variable font) -->
          <input type="checkbox" id="f-nerd" name="nerd" value="1">  <!-- Nerd Font available -->
          <input type="checkbox" id="f-hide-limited" name="hide" value="limited">  <!-- Accented letters -->
        </fieldset>
        <fieldset id="f-license"><legend>License</legend>                  <!-- only if list.credit_filter -->
          <input type="checkbox" id="f-hide-attr" name="hide" value="attr">  <!-- No credit required -->
        </fieldset>
        <fieldset id="f-have" class="filters-have"><legend>Fonts you don't have</legend>  <!-- S7; a hairline over it -->
        <div id="f-system" class="filters-select">
          <label for="f-os">Hide fonts that come with</label>
          <select id="f-os" name="hide"><option value="" selected>Nothing</option>
            <option value="windows">Windows</option>…</select>              <!-- one option per os -->
        </div>
        <form id="mine-form" class="mine-form" autocomplete="off">  <!-- never submits; there for autocomplete="off" -->
        <fieldset id="mine" class="mine"><legend class="visually-hidden">Your own list</legend>  <!-- the hopper; no name anywhere -->
          <p class="mine-lead">Fonts already on your computer are left out of the list. Your list stays in this tab:
            nothing is sent or saved.</p>
          <ol class="mine-steps">                                         <!-- two steps, numbered -->
            <li><p id="mine-how" class="mine-step">Make the list</p>
              <details id="mine-make" class="mine-make" open>              <!-- folds once a list loads (S4) -->
              <summary>How to make the list</summary>                      <!-- shows only then -->
              <p class="mine-phone">Make the list on a computer.</p>      <!-- coarse pointer or phone width -->
              <div class="mine-oses" role="group" aria-labelledby="mine-how">
                <details class="mine-os" id="mine-os-linux"><summary>Linux</summary>  <!-- one per system -->
                  <p>In a terminal, run:</p>
                  <pre class="mine-cmd"><code id="mine-cmd-linux">fc-list : family | sort &gt; ~/fonts.txt</code></pre>
                  <p class="mine-copy-row"><button type="button" class="mine-copy" data-command="mine-cmd-linux">Copy<span
                    class="visually-hidden"> the Linux command</span></button> <span class="mine-copied" hidden></span></p>
                  <p>It writes fonts.txt in your home folder, and changes nothing else.</p>
                </details>                               <!-- macOS and Windows: "(not yet tested)" in the summary -->
              </div>
              </details></li>
            <li><p id="mine-give" class="mine-step">Drop or paste it</p>
              <div class="mine-give" role="group" aria-labelledby="mine-give">
                <div id="mine-drop" class="mine-drop">                     <!-- class is-read once a file's list loads -->
                  <p id="mine-drop-text">Drop fonts.txt here</p>          <!-- then "File read: 4,332 font names." -->
                  <button type="button" id="mine-choose">Choose file</button>  <!-- then "Choose another file" -->
                  <input type="file" id="mine-file" hidden></div>          <!-- opened by #mine-choose -->
                <label for="mine-paste">Or paste the list</label>
                <textarea id="mine-paste" rows="3" spellcheck="false" autocomplete="off" autocorrect="off"
                  autocapitalize="off"></textarea>
                <button type="button" id="mine-check">Check</button>
              </div></li>
          </ol>
          <p id="mine-busy" class="mine-busy" hidden>Checking your list…</p>
          <div id="mine-error" class="mine-error" hidden><p id="mine-error-text"></p>
            <button type="button" id="mine-retry" hidden>Try again</button></div>
          <div id="mine-result" class="mine-result" hidden>                <!-- once a list loads -->
            <p id="mine-summary" class="mine-summary">Found 4,332 font names in a Linux list. You have
              81 of the 540 fonts here, left out of the list.</p>
            <p id="mine-near" class="mine-more" hidden>…near-matches, counted…</p>
            <p id="mine-warning" class="mine-more" hidden>…a pasted list cut off at the top…</p>
            <label for="mine-show">Show</label>
            <select id="mine-show"><option value="missing" selected>Fonts you don't have</option>
              <option value="all">All fonts, yours marked</option>
              <option value="only">Only fonts you have</option></select>
            <button type="button" id="mine-forget">Forget this list</button>
          </div>
        </fieldset>
        </form>
        </fieldset>
      </div>
    </search>
    <noscript><p class="noscript-note">Filters and search need JavaScript. Below is the full list, ranked by use in projects.</p></noscript>
    <section id="results" class="results" aria-labelledby="results-h">
      <h2 id="results-h" class="visually-hidden-phone">Fonts</h2>
      <p id="ext-summary" class="ext-summary" hidden></p>             <!-- Milestone 3: tff.list.setSummary -->
      <!-- Main inserts <p id="load-note" class="noscript-note"> here, before #count, when the
           list index fails to load or doesn't match the rows; the server's list stays. -->
      <p id="count" class="count">Showing 540 of 540 fonts</p>           <!-- phones: in the sort row -->
      <p id="view-note" class="view-note" hidden></p>                 <!-- the view's note (list index r.<key>.note) -->
      <div id="status" class="visually-hidden" role="status"></div>  <!-- Announce's only live region -->
      <div id="no-results" class="no-results" hidden>
        <p><span id="no-results-text">…names the filters to loosen…</span> <a id="no-results-why"
          href="/about/#why-not-listed" hidden>Why isn't my favorite free font here?</a></p>  <!-- shown when a search names no listed font -->
        <button type="button" id="no-results-clear">Clear filters</button>
      </div>
      <div id="list-sort" class="list-sort" role="group" aria-label="Sort the list" hidden>  <!-- shown by the script -->
        <button type="button" class="sort-btn" id="sort-rank" data-sort="rank" data-asc="most popular"
          data-desc="least popular" data-asc-spoken="…" data-desc-spoken="…" aria-pressed="true"
          data-dir="asc"><span class="visually-hidden">Sort by </span><span class="sort-label">Popularity</span>
          <span class="sort-arrow" aria-hidden="true"></span><span class="sort-dir">…</span></button>
        <button type="button" class="sort-btn" id="sort-name" data-sort="name" data-asc="A–Z" data-desc="Z–A"
          data-asc-spoken="A to Z" data-desc-spoken="Z to A" aria-pressed="false">…Name…</button>
      </div>
      <ol id="list" class="font-list" data-index="/assets/list.<h>.json"
          data-details="/assets/details.<h>.json" data-match="/assets/match.<h>.json"
          data-matcher="/assets/matcher.<h>.js" data-run-date="2026-09-25">…rows…</ol>
    </section>
  </div>
</main>
```

- **The page stops after the lead** (owner's site rulings of 2026-10-07, `why_not_listed_to_about` and `privacy_line_in_footer`): `main` holds the `h1`, `p.lead` and `div.layout`, nothing else, on every screen. The note "Why isn't my favorite free font here?" is on the About page (below), and the privacy line is in every page's footer ("Shared classes").
- **Phones** (below `40rem`; the owner's site ruling of 2026-10-06, `mobile_first_screen_two_fonts`): two fonts fit on a 375 x 812 first screen. Top to bottom: the header; a smaller `h1` (`--fs-xl`); the lead's first sentence, its second in `span.visually-hidden-phone`, so screen readers keep it; **the controls row**, `#f-q`, `#f-rank` and `#f-toggle` on one line, their labels and `#f-rank-measures` hidden from sight by `visually-hidden-phone` (the labels stay the controls' accessible names and `#f-rank-measures` the select's description), the search box showing "Search" as a placeholder (the start of its name, "Search fonts", short enough to show whole), every target at least 24 px, `#f-toggle` as wide as its longest text ("Filters (6)", `7em`) so the count of filters on never changes the row, search and the select sharing the rest two to three (each at least `5.5rem`), the line on one row from 336 px and in two below that, whatever the count, never scrolling sideways, and M2-D4 unchanged, with everything else behind `#f-toggle`; then the results, whose `#results-h` is hidden from sight but stays for screen readers and headings navigation, and **the sort row**, `#list-sort` with `#count` after it at the row's end (`order`; on its own line where it can't keep about 7.5em beside the buttons, below 337 px since the Popularity button's words became "most popular", and on two lines beside them up to about 390 px), its first line level with the buttons' labels, so a count that changes length moves nothing. `#view-note` and `#no-results` stay above the sort row. From `40rem` up the page is as before: visible labels, the measures line, the "Fonts" heading with the count under it, then the sort buttons ("Sorting", below).
- `#list[data-match]` names the hopper's match file and `#list[data-matcher]` its matcher module (section 11). Nothing else in the built site names either: no `<script src>`, preload, modulepreload, prefetch or other link, no other page, and no script, payload, stylesheet, text file, SVG or XML file. `tff-site check` reads every file of those kinds for both names (`budgets.TEXT_SUFFIXES`: `.html`, `.js`, `.json`, `.css`, `.txt`, `.svg` and `.xml`), and fails a site where any file but the list page names one, or where the list page names one more than once. The script loads both only once a visitor's list arrives (M3-D7 a, `inventory_slice_1_defaults`, `inventory_matcher_on_demand`); `tests/site/test_privacy.py` checks that loading, scrolling and using the list without a list never request either.
- The controls' `name` attributes are the hash keys (section 9); `value` is the key's value. Filters live in `<search>` and `<fieldset>`/`<legend>` groups, never in a `<form>`, but for the hopper's, which never submits (below).
- `#filters` and `#list-sort` carry `hidden` in the HTML; the script removes it. Showing them must not move the list (reserve their space in CSS), because the layout-shift budget is 0.1.
- **A link with a view or filters in it** (`State.changesList`: any hash pair but `font`'s, an extension's included) would have the first render change the server's list after it is painted: on phones, where the list starts on the first screen, rows and the footer would move (layout shift up to about 0.55 on 2026-10-07). So, as the script starts, Main sets `html[data-list-pending=""]`, under which `#results` and `.site-footer` aren't displayed; after the first render it sets `data-list-pending="settling"`, under which they are laid out but invisible for two frames, while the rows on the screen grow from their `contain-intrinsic-size` estimate to their own height; then it removes the attribute, and only then does `tff:list-ready` fire (section 10), since an invisible row can't take focus, which a `#font=` link's heading needs. `#status`, the live region, is in `#results`, and in neither state is it in the accessibility tree, so a screen reader would hear nothing written to it then: `Announce` keeps what is said meanwhile, the last message only, and writes it once the attribute is gone (`Announce.flush`), a frame and 100 ms later: a live region that comes into the tree with its text already in it is often not announced, so `#status` is in the tree, still empty, first, and what is said in that moment is kept too. With nothing kept, nothing waits. The first render says nothing, so what waits is the hopper's: a list told as the list goes live (`Mine.begun`), or one said while the results were out of sight. They show anyway if the list index fails to load, and after 3 seconds without it (the late render then moves the list). No hash, an in-page anchor or a font alone never sets it. Layout shift on load is 0 on every screen for such links, with the index held back so the page paints first; `#font=` links still shift when Details opens the panel and scrolls to it, as before.
- Narrow screens are below `60rem`: `#f-more` is hidden until `#f-toggle` expands it, and `#f-toggle`'s text includes the number of active filters. From `60rem` up, `#f-more` is always shown in the sidebar and `#f-toggle` is hidden.
- **The filter set** (owner rulings of 2026-09-30, `data/reviews/site/2026-09-30.toml`: `monospace_category`, `license_filter`, `filters_layout`). Category's **Monospace** is every monospaced font, the list Coding orders, and the other categories hold proportional fonts only: the list index's `cat` is the site category (section 7). There is no Spacing filter (it replaced "Text only" and "Monospace only" on 2026-09-25) and no license-group or "Redistributable fonts only" filter (Rule 3). `#f-hide-attr`, "No credit required", is rendered only while some font needs credit. `#f-os` offers one operating system at a time ("Linux" hides a font that any Linux system ships, though its row names the systems: `comes_with_up_to_three`); its value joins `hide` with the checked boxes. The panel's order (`filters_layout`, amended 2026-11-01 by `hopper_layout_suggestions`, S7 and S8): `#f-clear`, "Clear filters", first, on a line of its own at the right, shown whether or not a filter is on, so nothing moves under the pointer; then Category, Features and License; then `fieldset#f-have`, "Fonts you don't have", which holds `#f-system`, its label a field label ("Hide fonts that come with", 14 px, 400), and the hopper, under a hairline (`--c-divider`). Its legend floats, so it sits under the line rather than in it, and is still the group's name. One spacing rhythm (S9): 4 px from a label to its box, 24 px between the panel's groups; `#f-have`, the last, ends at the panel's padding. Below `60rem` `#f-have` takes the panel's whole width, at most `40rem`.
- **The hopper**, `fieldset#mine`, "Your own list" (its legend hidden from sight; Milestone 3, slice 1; owner rulings of 2026-10-21 to 2026-10-23, `inventory_on_list_page`, `inventory_file_or_paste`, `inventory_linux_tested_only`, `inventory_slice_1_defaults`; of 2026-11-01, `hopper_title_dont_have`, `hopper_steps_in_order`, `hopper_subheadings`, `hopper_file_shown`, `hopper_layout_suggestions`): in `#f-have`, "Fonts you don't have", after `#f-system`, so in the sidebar from `60rem` and across the panel behind `#f-toggle` below it. `Mine` (section 5) runs it.
  - **It reads from top to bottom**: the lead, then `ol.mine-steps`, two numbered steps, "Make the list" and "Drop or paste it", each a `li` with no role whose first child, `p.mine-step`, is the step's heading and names its group (`#mine-how` labels `.mine-oses`, `#mine-give` labels `.mine-give`, each `role="group"`); then what a list brings, `#mine-busy`, `#mine-error` and `#mine-result`. Its levels of text (`27-mine.css`): its group's title, "Fonts you don't have", is a group title like the panel's others (16 px, 600); the step headings sit a level under it, 14 px, 600, indented, after the step's number, their `li`'s `::marker` (14 px, 600); the field labels, "Or paste the list" and "Show", and the notes, the lead and `.mine-phone`, are 14 px, 400. It sits 16 px under the select; its two steps are 16 px apart, and so is what a list brings from the steps; inside a step 8 px separate its parts, and an open system box ends 8 px under its last line (S9). The lead is S6's: "Fonts already on your computer are left out of the list. Your list stays in this tab: nothing is sent or saved.", inside `#mine`, so its promise is the hopper's, not the select's, whose choice enters the address.
  - **A list comes** as a file chosen with `#mine-choose` (which opens the hidden `#mine-file`) or dropped anywhere on the page, or as a paste in `#mine-paste` checked with `#mine-check`. A drop that carries files is taken on the whole page (`dragenter`, `dragover` and `drop` cancelled, so the browser never opens the file), and while one is dragged over it `#mine` gets `is-dropping` and `html` gets `data-dropping`, which rings the whole window (`27-mine.css`; `hopper_auto_open_and_drop_ring`, 2026-11-05), since the drop zone may be out of sight; a drag of anything else is the browser's. A click anywhere in `#mine-drop` opens the file chooser too (S3), as `#mine-choose` does: a click from inside a button or input is left to it, so one click never opens two choosers, and the button stays the zone's one stop for the keyboard. Until a list loads, `#mine-choose` is the hopper's one filled button, in the rows' Download fill (`--c-accent`), weight 600 (S2); once one has, no hopper button is filled; forced colours drop the fill, hovered or not, and it keeps its weight and a 2 px border. A file is read as bytes, at most one byte past the parser's limit. An empty paste box asks for a list and loads nothing.
  - **What a list brings is in sight**, however it came: as it arrives `#mine-busy` comes into view, and then `#mine-result` or `#mine-error` (`scrollIntoView` with `block: 'nearest'`, so the page moves as little as it can), with `#mine-drop` too wherever the drop zone and the one brought fit what shows of the window together (the visual viewport, where a phone zoomed in or its keyboard makes that less than the window), so its receipt (below) shows where a file is given; and below `60rem` the panel opens first if `#f-toggle` has it closed (`FiltersUI.open`; `hopper_auto_open_and_drop_ring`). A file dropped on the list is the hopper's main way in, so its outcome is never told to screen readers alone. A list that settles before the page's list is live, which `Main` can't yet redraw or announce, shows in filters not yet shown (`#filters[hidden]` keeps its box, so the visitor may scroll away from it meanwhile), and is told once the list is live (`Mine.begun`): a result is said before the first count line and comes into view; an error, said as it showed, comes into view again, and nothing more is said, even where a result that settled before it shows too (which comes into view with it): a list hides any error as it starts, so the error settled last, and is what is heard. A result can settle only once the list index has loaded (`Data.loadMatch` waits for its `run_date`), so only in the moment before `Main`'s first render, an idle callback. While the index is still loading only a list the parser refuses, or a file that can't be read, can settle, since neither waits for the match file; a failure of the matcher's script does (`Mine` reads the match file's answer then, section 11), and the match file waits for the index. (The exception is a page whose `#list` names no usable match file: `Data.loadMatch` gives its `url` failure before it asks for the index.) The previews pause as the list arrives, before that scroll (section 11).
  - **While the list index has failed** (`#load-note` shows, and the filters never did), the hopper can leave nothing out, so it takes no list: a file dropped on the page is still taken, so the browser never opens it, but asks for nothing, and the note is said again and brought into view (`Main`'s `blocked`). A list on its way when the index fails ends the same way, whether it would have loaded or failed, and so does one that settled before then with an error (a refusal, or a file that couldn't be read: above); and so does one on its way, or one that settled before the list went live, when the index loads but doesn't match the page's rows (`Main` shows the note then too): no result or error is left in the filters, which never show.
  - **Nothing of it reaches the address**: no control in `#mine` has a `name` (section 9); its form, `#mine-form`, has no action and no submit button, and never submits (`Mine` cancels a submit, and the CSP would refuse one); and the paste box carries `spellcheck="false"`, `autocomplete="off"`, `autocorrect="off"` and `autocapitalize="off"`, so no spelling service is sent its text and no form history keeps it. The Show menu has `autocomplete="off"` too, and so has `#mine-form`, which holds them both: WebKit heeds the attribute on a textarea or select only through their form, where Chromium and Firefox heed the control's own (owner's site ruling of 2026-11-01, `hopper_form_autocomplete_off`). So neither is restored by a reload (Firefox would) or by Back to a page loaded again (all three engines would), nor kept in WebKit's session history. A matched paste leaves the box; a file's list that loads leaves the drop zone's receipt instead (below), a count the summary gives anyway. Nothing is stored, and the address, the history and the title never change (`tests/site/test_mine.py`).
  - **Once a list loads**, `#mine-result` shows the summary ("Found 4,332 font names in a Linux list. You have 81 of the 540 fonts here, left out of the list."; the system is Linux, macOS or Windows where the parser's format tells it, else "your list"), the near-matches it found, counted only (`#mine-near`), a pasted list cut off at the top (`#mine-warning`, whose words are for a paste: a chosen or dropped file the parser finds cut off, a JSON document cut short, gets no such line until its own words are ruled on), the Show menu and "Forget this list". A list that came as a file, dropped or chosen, also leaves a **receipt** in the drop zone (`hopper_file_shown`, 2026-11-01): `#mine-drop` gets `is-read`, `#mine-drop-text` reads "File read: 4,332 font names." (the summary's own count), after a tick drawn with borders, so a screen reader has no character to read, and `#mine-choose` reads "Choose another file". A pasted list that loads puts back "Drop fonts.txt here" and "Choose file", and so does "Forget this list", or the page's note ending a list (below); a failed list leaves the receipt as it leaves the result. The words follow `site_status_line` (2026-09-29): fonts are "left out of the list", never hidden. The Show menu (`inventory_slice_1_defaults`): `missing`, fonts you don't have, the default, takes the list's fonts out of every view; `all`, all fonts, yours marked, keeps them and gives each a `div.ext[data-filter="mine"]` with `span.ext-badge` "You have this font" (the Milestone 3 slot, below); `only` keeps only them. Whenever the summary is written (a list, a later one, the menu changed, "Clear filters"), `#mine-result` gets `is-fresh` (S5): a tint (`--c-accent` 12% over `--c-bg`) on at once, gone after 400 ms with a 600 ms fade; under reduced motion it shows still for a second, with no fade; in forced colours an outline stands in, for that second too. Nothing moves. "Clear filters" (`#f-clear` and `#no-results-clear`) sets the menu back to `missing` and keeps the list (`hopper_clear_filters_resets_show`, 2026-11-05), so it always gets a visitor out of an empty list; "Forget this list" drops it, empties the summary's lines, and moves the focus to `#mine-choose`. A second list replaces the first and keeps the menu. The menu counts as a filter on (the phone button, the no-results text) while it leaves some font out: not under `all`, nor under `missing` with a list that has none of the catalog's fonts.
  - **While it works**, `#mine-busy` shows, and once the list has been on its way for a second it is said too (`Announce`), so a screen reader isn't left in silence until the outcome (the matcher may take 30 seconds, section 11); a list that settles sooner is announced by its outcome alone, and none is followed by a stale "Checking" once it has settled. A failure shows in `#mine-error`, with `#mine-retry` only where section 11 says a retry can mend it; a failed list leaves the last one as it was. When the error hides with the focus in it (on "Try again"), the focus moves to `#mine-choose`. "Try again" shows only while no list has loaded: once one has, `Data` keeps both answers, so no failure a retry mends can follow.
  - **Make the list**: one closed `details.mine-os` per system in `data.MINE_COMMANDS`, its summary the system's name and, for macOS and Windows, "(not yet tested)" (`inventory_linux_tested_only`), with the command in `code#mine-cmd-<os>` exactly as written and a `button.mine-copy` whose `data-command` names it. Copy puts that text on the clipboard; where the clipboard API is missing or refuses, it selects the command and says so. Each command writes `fonts.txt` in the home folder, not the Desktop, which iCloud and OneDrive sync off the machine (docs/owned-fonts.md, "The commands on the site"). The server sends every box closed; as the page starts, `Mine` opens the box of the system the browser says it runs on (S1: `navigator.userAgentData.platform`, else `navigator.platform`), read from the browser alone, so nothing is sent or stored and nothing enters the address (M3-D13 a). None opens where `.mine-phone` shows (a coarse pointer, or below `40rem`), on an iPad (it says `MacIntel` but has touch points), on Android (its Firefox says `Linux`; only its user agent names Android), or for a system none of the commands is for. `Mine`'s query is the one `.mine-phone` shows under (a test holds them together). The boxes sit in `details#mine-make`, open, whose summary, "How to make the list", doesn't show until a list loads (S4): then `#mine` gets `has-list`, the step folds to that one closed disclosure, so the result sits closer to the title, and "Forget this list" opens it again and hides its summary. A fold that would hide the focus (on a box's summary or Copy) first moves it to `#mine-show`; on the fold's own summary, which stays in sight, it stays.
  - **On phones** (a coarse pointer, or below `40rem`), `.mine-phone` says "Make the list on a computer."; choosing a file and pasting still work.
- **Sorting** (owner ruling of 2026-09-30, `sort_header`): `#list-sort`, over the list, outside `#filters`, holds one `button.sort-btn[data-sort]` per column, Popularity (the score column's heading, `score_column_popularity`, 2026-09-30; its orders "most popular" and "least popular", `sort_words_most_least`, 2026-10-07, which amended `sort_words_popular`'s "most popular first" and "least popular first" of 2026-10-05) and Name. `aria-pressed="true"` and `data-dir` (`asc` or `desc`) mark the column in use: the CSS fills that one of its two stacked arrows (`.sort-arrow`), and `.sort-dir` holds the order's words, from the button's `data-asc`/`data-desc` (shown) and `data-asc-spoken`/`data-desc-spoken` (for screen readers, with what a click does). A click on the button in use reverses its order; a click on the other sorts by it, `asc`. The spoken words are the shown ones, so the button's title is "Show least popular instead" and the announcement after a sort change adds "Sorted by <label>, <spoken words>" to the count line ("Sorted by popularity, least popular"). The order's words take one line, the button's second (`sort_two_lines`): from `40rem` "most popular" and "least popular" (about 83 px) are no wider than the Popularity label and its arrow (about 94 px), so the button fits over the 6rem rank column and Name starts over the names. In either order one button has two lines and the other one, so `#list-sort` is one height whichever column sorts, and sorting never moves the list.
- **Words** (owner's site rulings of 2026-10-05, `selector_label` and `method_page_name`): the rank select's label is "Measure", the methodology page is "How we measure popularity", and the nav links to it as "How it works". A font's details keep "Rank" for its exact place (`score_column_popularity`).
- `#f-nerd` ("Nerd Font available", owner's site ruling of 2026-09-29, `data/reviews/site/2026-09-29.toml`, `nerd_filter`) keeps only the fonts with a Nerd Font build, on every rank: the rows tagged "Nerd Font available". There is no legend above the list: the owner's site ruling of 2026-10-05 (`nerd_tag`) replaced `#nf-legend` and the rows' "NF" marker with the tag.

### A row

```html
<li class="font" id="font-inter" data-id="inter">
  <div class="font-row">
    <span class="rank"><span class="visually-hidden">Score </span>83<span class="visually-hidden">
      of 100</span><i class="bar b83"></i></span>                <!-- or <span class="rank">Not ranked: <reason></span> -->
    <div class="font-title has-spec">                            <!-- has-spec only with a specimen -->
      <h3 class="font-name" id="font-inter-name">Inter</h3>
      <div class="font-spec">
        <span class="spec" aria-hidden="true" data-src="/assets/specimens/inter.<h>.svg"></span>
        <noscript><img class="spec-img" src="/assets/specimens/inter.<h>.svg" alt=""
          width="…" height="…" loading="lazy"></noscript>
        <!-- or, with no specimen: -->
        <p class="spec-fallback">No preview: this font's license doesn't let us host its files.
          See it on <a href="…">GitHub: rsms/inter</a>.</p>        <!-- fallback "license": no preview_ok,
                                                                        which Rule 3 leaves unused -->
        <p class="spec-fallback">Preview not available yet.</p>    <!-- fallback "failed" -->
      </div>
    </div>
    <p class="font-meta"><span class="font-cat">Sans serif</span> <span class="font-lic">SIL Open Font License 1.1</span></p>
    <ul class="badges" aria-label="Tags"><li class="badge" data-badge="variable">Variable</li>…</ul>  <!-- omitted when empty; aria-hidden when the held tag is all it holds -->
    <a class="download" href="https://github.com/rsms/inter">…names the destination…</a>
    <button type="button" class="details-toggle" aria-expanded="false" aria-controls="details-inter">
      Details<span class="visually-hidden"> for Inter</span></button>
  </div>
  <div class="details" id="details-inter" hidden></div>          <!-- filled by Details on first open -->
</li>
```

- Font index `i` (section 7) is the `i`-th `li.font` in the server-rendered `#list`.
- **The name, once** (owner rulings of 2026-09-29, `name_once`, and of 2026-10-05, `score_centred`). `div.font-title` holds the heading and the specimen box, which takes the title's full width on every row (`nerd_tag`). With a specimen (`has-spec`), the specimen draws the family name in the font, centred in the box, and the heading shares the box's cell, centred on the box, so it lies over the drawn name and find-in-page highlights it there; a heading that wraps taller than the box fills the cell from the box's top. Once the specimen shows, the title is `is-drawn` and the heading's text isn't painted, though screen readers, search and find-in-page still have it: its text is transparent (not `opacity: 0`, which would hide the highlight too), so a selection or a find-in-page match paints its highlight over the drawn name. Where the specimen doesn't show (no specimen, a file that fails to load, no CSS masks, no IntersectionObserver, the loader paused), the heading does. Without scripting the `<noscript>` image draws the name and the heading isn't painted; since that image's `alt` is empty (`specimen_label_hidden`), one that fails to load there leaves no visible name, and only screen readers have it, from the heading. Hiding the heading moves nothing: it and the box share one cell.
- **The Nerd Font tag** (owner's site ruling of 2026-10-05, `nerd_tag`, which replaced the fixed-width "NF" marker at the end of the title, `nerd_marker_spot_title`): a font with a Nerd Font build (`links.nerd`) has `li.badge[data-badge="nerd"]`, "Nerd Font available", among its tags, on every rank. The title keeps no column for a marker.
- **The specimen is decorative** (owner's site ruling of 2026-10-05, `specimen_label_hidden`, in place of the name "<family> sample"): `span.spec` carries `aria-hidden="true"` and no role or name, and the no-script image has `alt=""`, since the heading names the font. Neither `Specimens` nor `Render` adds a label.
- `span.spec[data-src]` is always `/assets/specimens/<id>.<h>.svg`. `Specimens` ignores any other value, so a `data-src` can never break out of the CSS `url("…")` it becomes.
- **The score** (owner rulings of 2026-09-29, `score_display` and `score_curve`, which replaced M2-D2's numbers and bands). A ranked row's `.rank` holds its score in this rank, max(1, ⌈100·clip(`ranks.<key>.score` / 3, 0, 1)⌉) (list index `s`; `q11_display_linear`, `q30_display_ends`, `score_display_linear_all_views`), as text, and a blue bar that long: an empty `i.bar.b<score>`, whose fill is its `::before`, sized by the width class `.b1` to `.b100` in `20-list.css`, since the CSP forbids style attributes. Screen readers hear the cell's text, "Score 83 of 100" (list index `score_words`). A font the two-source rule holds back (`gate_held`) has `.rank.is-held`, a hollow bar, and ", from one kind of source" after the score (owner ruling of 2026-09-30, `held_marker_style`), except in a view with a note (`r.<key>.note`: Developers & apps, `held_marker_dev_apps`), which marks no row. Such a row's tags also end with `li.badge[data-badge="held"]`, "Score from one kind of source" (list index `score_words.tag`), with `aria-hidden="true"`, since screen readers hear the same words in the score: the server draws it for the default view and `Render` as the view changes, giving a row with no other tag its `ul.badges` with it and taking the list away again without it (owner ruling of 2026-11-03, `held_legend_to_tag`, which dropped the legend line above the list, `#held-legend`). A list the held tag is alone in is hidden from screen readers as a whole (`aria-hidden="true"` on its `ul`, from the server and from `Render` alike), so none of them announces an empty "Tags" list. `#view-note` holds the view's note. An unranked row's `.rank` is the text "Not ranked: <reason>". With a specimen, a ranked row's score and bar are centred vertically on the specimen box in every layout (owner's site ruling of 2026-10-05, `score_centred`): the `.rank` cell is as tall as the box (`--spec-h`) and starts level with it; without one, they stay level with the heading's first line.
- **The row's actions** (owner's site ruling of 2026-10-05, `download_button`): `a.download` is the main one and has the strong, button-like look, filled with `--c-accent`, though it stays a link that navigates; `button.details-toggle` is the quieter one, a `--c-border` outline with no fill. They close the row in that order, so the keyboard reaches the download first, both with the focus ring; on one line the two are the same height, and a long destination wraps inside the download button. Under forced colours both keep a `--c-border` border and the download takes the link colours on `--c-bg` (Chromium paints a backplate in the page's colour behind text there, which hides text in `--c-accent-fg`); in print, where browsers drop backgrounds, it is an underlined link.
- **Phone cards** (owner's site ruling of 2026-10-05, `phone_rows_trim`, which amended `phone_rows_merged`): below `40rem` a card's vertical padding, the gap above its actions and the actions' side padding are `--space-2`, `--space-3` from `40rem`, so about five cards fit on a phone's screen with the larger names from 360 px wide (median 160 px on the real list, against 812 / 5 = 162.4). Below about 352 px "Download from Google Fonts" takes two lines and the median card is 175 px: four to a screen. Category and license keep their own line, and the type, the specimen box and the buttons' heights keep their sizes.
- `Render` moves rows in and out of `#list` (hidden rows are detached, not given `hidden`) and changes only the `.rank` cell and the held tag, drawn as the server draws them. Rows carry `content-visibility: auto`, so they must not change height when their specimen arrives.
- **States set by scripts:** `html[data-js]` once the script runs; `html[data-list-pending]` (`""`, then `"settling"`) on the list page while a link's view or filters wait for the first render ("The list page"); `span.spec[data-state]`: `loading` while its file loads, then `set` once its mask is set (and its `div.font-title` gets `is-drawn`), whether its row is on the page or Render detached it as the file arrived, or `failed` when the file can't be had; `li.font.is-dim` for a row a Milestone 3 filter dims; `#mine.is-dropping` and `html[data-dropping]` while a file is dragged over the page; `#mine-drop.is-read` while the drop zone shows its receipt, once a file's list has loaded; `#mine.has-list` while a list is loaded (S4's fold, S2's unfilled Choose file); `#mine-result.is-fresh` for a moment after the summary is written (S5); `li.font.is-unranked` for a row whose `.rank` reads "Not ranked: <reason>" (the server sets it too), which puts that label on a line of its own above the name (the owner's site ruling of 2026-09-26).
- **The Milestone 3 slot** (section 10). For each filter whose `note` gives a row something to show, `Render` adds one `<div class="ext" data-filter="<filter id>">` at the end of `.font-row` (created on demand, removed when that filter no longer has a note for the row), built with `Core.el` only:
  - `span.ext-badge` for `badge`, `p.ext-note` for `text`;
  - one `a.ext-link` per link (`href` relative or `https://`, anything else dropped);
  - one `button.ext-action[type=button][data-action="<action id>"]` per action.

  Rows may grow when a note appears; that happens only after the visitor starts Milestone 3's check, so it is not a load-time layout shift.
- **Details panel** (owned by `Details`; only these hooks are frozen): the panel's first child is `<h4 class="details-title" id="details-<id>-h" tabindex="-1">`, which receives focus when the panel opens from a `#font=` link, and it has a `button.details-close`. Esc or the close button returns focus to the row's `.details-toggle`. Its body, in order (owner ruling of 2026-09-30, `details_layout`):
  1. "Type your own text": `button.typeown-load` ("Type your own text (loads 312 KB)"), then `input.typeown-input`;
  2. `div.details-summary`, one `dl.details-essentials`: Get it (`ul.details-links`: "Official: …", "Designer: …", and for a Nerd Font build the link `a.details-nf-link`, its text by section 1's Nerd rule, with no "NF" box before it (owner's site ruling of 2026-10-05, `details_nerd_box_dropped`) and no legend; the line leads with "Nerd Font:", `details_nerd_lead_in`), License (`a.details-lic-link`, then "No credit needed." or "Credit required: …"), Font (formats and Latin coverage), Comes with (every system that ships the font, in section 8's `systems` order, best-known first: `comes_with_up_to_three`), Also known as, and Rank (`span.details-rank-now`: the rank the selector shows, kept current);
  3. `details.details-evidence`, closed, its `summary` "All ranks and sources": every available rank with its place only ("#12", "Band 101–250" or "Not ranked: …"; no tier, likely range or tier legend: owner's site ruling of 2026-09-30, `no_tiers_or_ranges`), "Pulled in by", and the per-source tables (`table.details-src-table[data-survey]`), where a Linux source "left out of" some ranks names the available ones only;
  4. `p.details-report`.

### The About page

**The note "Why isn't my favorite free font here?"** (site rulings of 2026-09-29, `data/reviews/site/2026-09-29.toml`: `why_not_listed`; moved from the front page on 2026-10-07, `why_not_listed_to_about`; rewritten on 2026-11-21 as the owner's Draft A, `why_not_listed_conversation`, PLAN-REVIEWERS-1.md step 5): the owner's text, word for word, closes `/about/` as `<h2 id="why-not-listed">` and four `<p>`s, the ruling's four `paragraphs`, a short conversation that ends with the tip pitch. `about.html.j2` writes it after the page's Markdown, so its anchor, `/about/#why-not-listed`, stays put whatever `about.md`'s headings say (`tff_site.pages.TEMPLATE_IDS` keeps the id from them). Its three links are plain `<a href>`s: "The four rules above" goes to the page's rules, `#which-fonts-are-listed`, the id `tff_site.pages` gives `about.md`'s "Which fonts are listed" (`test_pages.py` checks that it resolves); the address is a `mailto:` link to `site.feedback.email`, admin@purelyfreefonts.com since the site ruling of 2026-10-02 (`contact_address`); and the last paragraph's "leave a tip" goes to `site.tip_url`, Stripe's payment page, with no amount in the text and nothing but `href`, like the nav's Tip Jar (`funding_pitch`, `tip_jar`). That last paragraph is written only when `site.tip_url` is set, as the nav's link is; without it the note ends with its third. So with the tip link `/about/` has two links to Stripe and every other page one (`test_privacy.py`), and the Privacy page's Tips section names both. The front page's empty-search message links to that anchor only: when a search names no listed font, in any view and whatever else is on, `#no-results-text` reads the owner's `no_match`, "No listed font matches “…”.", with the search as typed, trimmed, inside the quotes, set as text, never markup, and `#no-results-why`, the note's heading as a link, shows after it (`no_match_search`, 2026-10-05; `why_not_listed_conversation`, 2026-11-21). Every other empty result keeps the text that names the filters to loosen, with the link hidden: among them a search that finds a listed font only outside the view, as a proportional font in Coding.

### Shared classes

`visually-hidden` (hidden from sight, read by screen readers), `visually-hidden-phone` (the same below `40rem` only, and shown as it is from `40rem` up: the list page's filter labels, measures line, "Fonts" heading and the lead's second sentence), `skip-link`, `site-header`, `site-name`, `site-name-mark`, `site-nav`, `site-footer`, `feedback`, `footer-privacy`, `footer-meta`.

**The header** (owner rulings of 2026-09-29, 2026-10-04, 2026-10-14, 2026-11-03 and 2026-11-21): `a.site-name[href="/"]` holds only `img.site-name-mark[src="/wordmark.svg"]`, whose `alt` is the site's name ("Purely Free Fonts"), with `width` and `height` in the wordmark's 9845:1250 ratio (465 x 59). The wordmark is the owner's "Purely Free Fonts" in his typeface Purely Constructed at brush 102, a little heavier than the Book, near-black (`#111111`) on its own white plate: his file, byte for byte. It is 465 px wide from `52rem` (832 px) up, where the navigation fits beside it on one row, and 300 px below that, so its capitals stand about 38 and 24.4 px tall; at 320 px it shrinks to fit (288 px). The `Site` navigation is Fonts, How it works, Blog (once a post is published), About and, when `site.tip_url` is set, `li#tip`, "Tip Jar": one plain link to Stripe's hosted page, never `aria-current` (`tip_jar`, 2026-10-05). Privacy is not in it: it moved to the footer's last line to keep the header one row (`tip_jar_privacy_to_footer`, 2026-11-21). The breakpoint is the widest one-row header, 16 + 465 + 24 + the nav + 16 px, 798 px with the nav at its widest, 277 px with "How it works" bold on its own page (measured in Chromium and Firefox on 2026-11-21), plus room for a classic scrollbar (about 15 to 17 px, on Windows and some Linux setups), which the media query counts as page width (`wordmark_breakpoint_scrollbar`; `test_shell.py` re-measures it, allowing 17 px, and checks every width from 320 to 1280 px for a second row). The 300 px wordmark keeps the nav beside it from 633 px, so from the `40rem` phone breakpoint up (308 px, for capitals of 25, would not). That holds without the Blog link: once a post is published (`site.blog`) the nav is about 325 px, the one-row header needs about 846 px (863 with a scrollbar) and the phone nav wraps below about 357 px, so the first post moves the breakpoint (the test fails on such a build until it does; a draft shown only on staging isn't measured). Below about 633 px the nav takes its own line under the wordmark, still one line at 320 px, with 11 px to spare. The header holds nothing else: the early-version line, `p.site-status`, left every page on 2026-11-03 (`early_line_removed`). The favicon is the browser's icon only, not in the header. The header is white in both themes, behind the black wordmark: it takes the `--c-header-*` tokens, whose dark values are the light ones, so its links and text keep their light-theme colours and its focus ring 3:1 on white. Under forced colours it takes the system colours, and the wordmark keeps a white plate (`--c-wordmark-bg`).

**The footer**: `div#feedback` first (M2-D10, 3.2.6), then `p.footer-privacy`, the privacy line on every page ("No cookies, no tracking, and the page loads only its own files. Check the Network tab.", its link to `/privacy/#check-for-yourself`, where the Privacy page explains the check; owner's site ruling of 2026-10-07, `privacy_line_in_footer`), and `p.footer-meta`, the last line: the data date, a plain "Privacy" link to `/privacy/` (with `aria-current="page"` there), which left the nav for the footer (owner's site ruling of 2026-11-21, `tip_jar_privacy_to_footer`), and the source link. The footer has no tip link: "Tip Jar" ends the nav (`tip_jar`, 2026-10-05).

## 5. JS parts

The build concatenates the parts in `site/js/` into two ES modules, each from the parts of its table below in filename order, leaving out the lines that hold only a `//` comment (outside template literals; `assets.strip_js_comments`), which ship no code but cost the page budget:

- **The page's module**, `/assets/app.<h>.js`, loaded by every page's `<script type="module" src>`: the first table (`assets.JS_PARTS`).
- **The matcher module**, `/assets/matcher.<h>.js`: the hopper's parser and matcher, the second table (`assets.MATCHER_PARTS`). The list page loads it only once a visitor's list arrives, with the match file (`Data.loadMatcher`, section 11), so the page stays near its weight before the hopper: the owner's ruling of 2026-10-23, `inventory_matcher_on_demand`, which amends this section's one module. Modules share no top-level names, so it holds its own copy of each lower part it uses (`05-keys.js`, the same file in both tables). It hands its API, a frozen `{ OwnedParse, OwnedMatch }` that holds code only, never a list, a table or a result, to the page in one way only, through `globalThis.tffMatcher`:
  - `Data` defines that name just before it adds the module's script, as a permanent accessor (not configurable or enumerable) whose setter counts the values given to it. A name that is already there, it refuses (`handoff`), adding no script.
  - The module's last line, `Matcher.handOver('tffMatcher')`, gives the API to that setter, once. Finding no such setter (something other than `Data` ran the module, or ran it before `Data` asked), it defines the name itself, read-only and permanent, so `Data` refuses it later. Whoever runs the module, its one run in the page leaves the name defined for good.
  - `Data` takes a value only on the script's own `load` event, one the browser fired (`isTrusted`, which no event a script dispatches has; the browser fires one `load` or `error` at that element, and neither bubbles), which comes once the module has run. It takes it only if exactly one value came, and a usable one. A value from any other script makes two, so the hand-off is refused (`handoff`), never the other value taken. Once taken, the name reads as the API, and nothing can replace, delete or redefine it.
  - A module that doesn't parse (a page served in its place, a cut download) never runs. Chromium and Firefox report its `SyntaxError` at the window and then fire `load` at the script, as HTML says; WebKit, Safari's engine, reports it but fires neither `load` nor `error`. So an `error` event at the window that the browser fired for the module's URL (`filename`) before any value came is a `handoff` at once, as the `load` would be, not a `timeout` 30 seconds later that a retry couldn't mend. Once a value has come, the `load` decides. The event can only make the hand-off fail, never make `Data` take a value.

  So, with the built-ins unchanged, another script in the page can make the hand-off fail (`handoff`, or `timeout` if it hides the `load` event), but can't make `Data` take a value of its own. `tests/site/test_owned_js.py` tries seven kinds of stand-in (a configurable setter among them, which the module must not hand into) defined before and during the download and after the hand-off, a dispatched `load` or `error` event at the script and an `error` event at the window, hidden errors, a capture listener that acts as the `load` arrives, and the module run first by another script, which then deletes the name and gives a stand-in as `Data` adds its script; each of the hand-off's checks has a test that fails without it. These checks catch a mistake, such as another file of this site using the name; they are not what keeps a hostile script out. A script that runs in the page can change the built-ins `Data` uses (`Object.defineProperty`, `globalThis`, the DOM's methods and the rest), which no check in the page can stop, and it could change what the page shows, the hopper's results included, without touching the hand-off. The guarantee is the CSP: `script-src 'self'` with no inline script, so the only scripts in the page are this site's two modules, and no part but `Data` and the matcher's last line names `tffMatcher` (the lint, below). A browser extension's script runs outside the CSP and can change the page in any case; nothing here guards against one.

Every file in `site/js/` is a part of one module or both. The rule, which the build's lint enforces on the parts as written (a part of both modules follows the rules of both):

- Each part declares **exactly one** top-level binding: `const <Name> = …;`, usually an IIFE that returns a frozen object. Top-level lines start at column 0; everything inside is indented. A part of both modules has the same name in both tables.
- No other top-level declaration (`let`, `var`, `function`, `class`, a second `const`), and no `import`, `export` or dynamic `import(`. Each module allows one top-level statement besides the declarations, exactly once, as the last top-level line of its last part: `Main.start();` in `90-main.js`, and `Matcher.handOver('tffMatcher');` in `58-matcher.js`.
- Any other top-level line only closes the declaration: closing brackets, a call's parentheses and arguments, and one final `;` (`})();`, `})(Core);`), so no second statement can hide behind it.
- A part's initializer may use only lower-numbered parts of its own module. Its functions may call any part of its module once `Main.start()` runs; the page reaches the matcher module only through `Data.loadMatcher`.
- Never, anywhere, comments included: `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `createContextualFragment`, `setHTMLUnsafe`, `parseHTMLUnsafe`, `DOMParser`, `srcdoc`, `eval(`, `Function(`, `document.write`. Build nodes with `Core.el` and `textContent`.
- `fetch()` takes only URLs read from the DOM (`#list[data-index]`, `#list[data-details]`, and `#list[data-match]`, fetched only once a visitor's list arrives: section 11), each a path on the page's own origin: `Data` refuses an absolute URL, a `//host` one or any other that resolves elsewhere (a browser reads `/\host` as `//host`) before it asks for anything, and the CSP's `connect-src 'self'` refuses them again. No other request API: no `sendBeacon`, `fetchLater`, `XMLHttpRequest`, `WebSocket`, `WebTransport` or `EventSource`, no WebRTC (`RTCPeerConnection`), which `connect-src` doesn't govern, and no worker (`Worker(`, `importScripts`), which would run another script. No `setAttribute('style'` either (the CSP blocks style attributes; set styles through CSSOM).
- A script element is added only by `10-data.js`, once (`document.createElement('script')` in `Data.loadMatcher`), for the path in `#list[data-matcher]`, read and refused like a payload's. No other part names one: the lint (`assets.SCRIPT_ELEMENT`) finds `createElement`, `createElementNS` (an HTML or SVG script) and `Core.el` with a literal `script` tag in any case and spacing, comments included, and the HTML-string APIs above are refused everywhere. A tag held in a variable gets past it; the CSP's `script-src 'self'` still refuses any other site's script.
- Only two code lines name the hand-off, `tffMatcher`: `const MATCHER_GLOBAL = 'tffMatcher';` in `10-data.js`, which `Data.loadMatcher` defines it by, and the matcher's last line, which hands the API over through it (`assets.MATCHER_GLOBAL_LINES`; comments may name it).
- Modules share no top-level names, so a part may not use, in code, a const that only the other module holds: no part of the matcher names `Core`, `Data`, `State` or any other const of the page's module alone, and no part of the page's names `OwnedParse`, `OwnedMatch` or `Matcher`, except as a property (`api.OwnedParse`). Such a use would pass every other check and throw a `ReferenceError` only when it ran. A part of both modules names neither.
- The matcher module is pure code: no part of it names a request, page, timer, clock or randomness API (`fetch(`, `document.`, `window.`, `navigator.`, `location.`, `createElement`, `setTimeout(`, `setInterval(`, `Date.`, `Date(`, `Math.random`; comments included). `tests/site/test_owned_js.py` checks a wider list as its parts run. Its one global is the hand-off.
- Nothing is stored: no `localStorage`, `sessionStorage`, `indexedDB`, `document.cookie`, `caches`, service workers, `cookieStore`, `openDatabase` or `navigator.storage` (`getDirectory`). The privacy tests fail on any use: `test_privacy.py` scans both built modules, the page's and the matcher's, for these names and the request APIs above.

**The page's module**, `/assets/app.<h>.js`:

| File | Const | Owner | Status | Responsibilities |
|---|---|---|---|---|
| `00-core.js` | `Core` | wave 0 | written | DOM helpers: `$`, `$$`, `el`, `append`, `text`, `clear`, `setHidden`, `on` (delegation), `debounce`, `idle`, `painted`, `formatBytes`, `formatCount`, `plural` |
| `05-keys.js` | `Keys` | A7 | written | `matchKey(s)`, `searchKey(s)`, `DROP_CODEPOINTS` and `CASEFOLD_EXTRA` (equal to `tests/vectors/name-keys.json`'s `spec`; casefold is the table, then `toLowerCase()` with ß→ss and ς→σ, one code point at a time, or the whole text in one call when none of the table's characters is in it, which gives the same) |
| `10-data.js` | `Data` | A3 | written | `loadIndex()`, `loadDetails()`, `loadMatch()` and `loadMatcher()` (memoised promises; details only on first use; the match file and the matcher module only once a visitor's list arrives, section 11). A 404 rejects with `Data.Stale`, shown as "The list was updated. Reload to see details." `loadMatch` fetches the match file after the list index and checks its `format` (`tff-match`), `v` (1) and `run_date` (the list index's); it rejects with `Data.Stale` when the file or the list index answers 404 or 410, and otherwise only with a `Data.MatchError`, whose `code` is `url`, `index`, `network`, `status`, `json`, `format` or `run_date`. `loadMatcher` adds the matcher module's one `<script type="module">`, once for the page, and resolves with its hand-off; it rejects only with a `Data.MatchError`, whose `code` is `url`, `load`, `handoff` or `timeout` (`MATCHER_TIMEOUT_MS`, 30 s). `loadMatch` forgets every `MatchError`, so a later call asks again; `loadMatcher` keeps all but a `timeout`: `url`, `load` and `handoff` are kept, like `Data.Stale`, and `load` and `handoff` need a reload, while a call after a `timeout` adds no script but waits on the same one again. Section 11 says which codes a retry can mend |
| `15-state.js` | `State` | A3 | written | the state object, hash parse and serialise (section 9), `pushState` for discrete changes, `replaceState` for search (300 ms), `popstate`/`hashchange` |
| `20-view.js` | `View` | A3 | written | pure `compute(state, index, filters)` → `{order, labels, scores, held, words, dimmed, notes, shown, total, note}` (below); pure `finds(q, index)`, false only for a search that no listed font's names hold, in any view (`no_match_search`; the About page, above) |
| `25-render.js` | `Render` | A3 | written | reorders server-rendered rows through a `DocumentFragment`, redraws `.rank` and the held tag, updates `#count`, `#no-results`, `#view-note`, keeps focus |
| `30-filters-ui.js` | `FiltersUI` | A3 | written | the controls in `#filters`: reads and reflects state, the phone disclosure, `#f-rank-measures`; `describe` and `activeCount` take in the filters on outside the hash, which `init`'s `extras()` names (the hopper's Show menu while it leaves fonts out: "Show: Only fonts you have", one on the phone button). Controls without a `name` (the hopper's) are not read. `open()` opens `#f-more` where `#f-toggle` has it closed (below `60rem`), as a click would, before `init` too (for the hopper) |
| `35-announce.js` | `Announce` | A3 | written | `#status`: immediate for discrete changes (coalesced per microtask), 500 ms debounce for search, silent on first load; while `html[data-list-pending]` takes `#status` out of the accessibility tree (section 4) it keeps the last message, and `flush()`, which `Main` calls once the results show, writes it a frame and 100 ms later (`HEARD_MS`), so that `#status` is in the tree before its text changes, keeping what is said meanwhile too |
| `40-details.js` | `Details` | A4 | written | `open(id, {focus})`, `close()`, the panel built with `Core.el`, "Type your own text" (`FontFace` + CSSOM `style.fontFamily`). Owns `.details-toggle` clicks. Before `tff:list-ready` it writes the hash's `font` pair itself, keeping every other pair as written. After it, it records `font` through `State.set` and follows `State.subscribe`, having subscribed after `Main` |
| `45-specimens.js` | `Specimens` | A6 | written | IntersectionObserver on `li.font` (`rootMargin: '600px 0px'`) setting `mask-image`; `start()`, `pause(holder)`, `resume(holder)`, `paused`: previews are paused while any holder holds them (`holder` is any value, the same one given to resume), and once the last lets go the rows near the screen load. The hook's `pause()` and `resume()` are one holder (`Ext`'s, section 10) and `Mine`'s another, which only `Mine` has, so neither lifts the other's pause, and `Mine`'s, once a list has loaded, holds until "Forget this list". `loadAll()` asks for every preview not yet asked for, whatever holds the previews: each row with a `span.spec[data-src]` and no `data-state`, in the server's order (the rows as the script found them), so the requests are the same whatever a list or the view holds; a `failed` one isn't asked for again. `Mine` calls it as a list loads (`hopper_previews_all_at_once`, 2026-11-03, amending M3-D10 a). A pause stops new probes, and the masks ask for nothing either: as a probe's file arrives, `Specimens` sets the mask and reads it back (`getComputedStyle`, by the prefixed name, which every engine with masks knows), which resolves it while the probe holds the file. Chromium puts off the style of a row content-visibility skips, so a mask set there unread could be fetched again once the row is drawn, after the file has left the browser's memory, and with the cache off (DevTools' "Disable cache") from the server, even while paused (measured on staging, 2026-10-30: 472 to 520 such requests after a fling; Firefox asks for none again, and WebKit asked for none in the same fling, though a test can't collect its garbage). Chromium resolves no style off the document, so a span whose row Render detached as its file arrived is read at the end of `body` for that moment and put back in its place, in the same task, so nothing is drawn or announced (section 4): it gets its mask too, and drawing its row later asks for nothing (measured in Chromium with the caches emptied and garbage collected, 2026-11-03: 12 of 12 such rows fetched again when read off the document, none when read in it) |
| `50-ext.js` | `Ext` | A12 | written | builds `globalThis.tff` (section 10) and dispatches `tff:list-ready`; keeps the external filters, read by `View.compute` through `Ext.filters()`; `Ext.start(host)` takes `Main`'s `{ refresh, onChange, ready }` |
| `55-mine.js` | `Mine` | M3 hopper | written | the hopper, `#mine` (section 4): `start(host)` takes a list dropped on the page, chosen or pasted, and only then asks for `Data.loadMatcher()` and `Data.loadMatch()` (section 11); keeps the ids of the fonts the list has and a few counts, in memory only; `filter()`, its built-in filter while a list is loaded (`{ id: 'mine', classify, note }`), which `Main` passes to `View.compute` ahead of `Ext.filters()` (step 3, below); `extras()` for `FiltersUI`; `reset()` for "Clear filters"; `begun()`, which `Main` calls once its first render has run, the rows didn't match the index or the index failed, and which tells a list that settled before then (`changed` with its summary and the result brought into view; or, where an error shows, which settled last, the error and any result brought into view again, and nothing said) or, where the note shows, ends it with no result or error and has `blocked` say the note; `Specimens.pause` as a list arrives, as its own holder, `Specimens.resume` of that holder if the list fails while no list has loaded (a pause the hook holds stays); once a list loads, `Specimens.loadAll()`, so every row has its preview and the requests are the same for every list, and the pause holds until "Forget this list", which resumes that holder, a list still on its way or not (`hopper_previews_all_at_once`, 2026-11-03, amending M3-D10 a: no reload is needed, whatever the hook does). Its host is `{ changed({ lead }), open(), blocked() }`: it calls `changed` when its list or its Show menu changes, `open` to bring the panel into sight below `60rem` (section 4), and `blocked` as a list arrives, fails or would load, and in `begun`, which is true while `#load-note` shows (the list index failed, or doesn't match the rows) and then says the note again. Its words are in `WORDS`, `MODES` the Show menu's values |
| `90-main.js` | `Main` | A3 | written | `start()`: sets `html[data-js]` (and `html[data-list-pending]` for a link with a view or filters, until the first render), wires the parts, event delegation on `#list` (including `button.ext-action`, section 10), starts `Mine` before the list index loads (so a file dropped on the page is never opened), with `open` (`FiltersUI.open`) and `blocked` (while `#load-note` shows: the note said again, brought into view, and true), indexing in idle callbacks, and calls `Mine.begun()` once the list is live (after `FiltersUI.show`) or the load note shows (rows that don't match the index, or an index that failed). `refresh` passes `Mine.filter()` first, then `Ext.filters()` (`View.compute` step 3), and takes a `lead` that its announcement says before the count line (the hopper's summary); "Clear filters" calls `Mine.reset()` too, and redraws when only the hopper's menu changed |

**The matcher module**, `/assets/matcher.<h>.js`:

| Matcher part | Const | Owner | Status | Responsibilities |
|---|---|---|---|---|
| `05-keys.js` | `Keys` | A7 | written | the page's part, unchanged: the name keys the parser and matcher use |
| `52-owned-parse.js` | `OwnedParse` | M3 hopper | written | `parse(input)`: a dropped file (`ArrayBuffer` or typed array) or a paste (string) to `{format, error, warnings, counts, entries}`, as `tff_catalog.owned.parse` (section 11); never throws. `LIMITS`, `FORMATS`, `ERRORS`, `WARNINGS`, `COMMAND_WORDS`, `FONT_EXTENSIONS`, `WHITESPACE` and `JOINERS` equal Python's (`tests/vectors/owned-fonts.json`'s `spec`). Pure: no DOM, network, storage or clock, and nothing of a list readable once it returns but its result (section 11) |
| `54-owned-match.js` | `OwnedMatch` | M3 hopper | written | `table(doc)`: the match file ready to match against, refused with an Error whose `code` is `malformed` exactly where `Table.from_document` refuses it; `match(parsed, table, {patched})` → `{owned, near, counts}` and `candidates(name, table)`, as `tff_catalog.owned` (section 11); `FORMAT`, `VERSION`, `HOW`, `WHY`, `OUTCOMES`. The style and suffix rules come from the file's `words`. A table holds only the file, and once a call returns no script can read anything of the list but its result (the RegExp statics are reset, section 11). Pure, like `OwnedParse` |
| `58-matcher.js` | `Matcher` | M3 hopper | written | the hand-off: `handOver(name)`, which the module's last line calls with `tffMatcher`, gives `api`, `Object.freeze({ OwnedParse, OwnedMatch })`, to `Data`'s permanent setter of that name, or with none there defines the name itself, read-only and permanent; code only, never a list, a table or a result |

**`View.compute(state, index, filters)`** is pure and unit-tested through `page.evaluate`:

1. The universe is the fonts in the rank's universe (`u` character not `.`, section 7).
2. Apply the filters and search (`Keys.searchKey(state.q)` as a substring of `keys[i]`).
3. Apply the external filters with `affectsNumbering: true`. `Main` passes the hopper's built-in filter (`Mine.filter()`) first, then Milestone 3's (`Ext.filters()`), so a font a list has is out of the count ("Showing N of M"), the announcement and the no-results text like any filtered font. The hopper's has `affectsNumbering: false`, so it runs in step 6, ahead of every hook filter that keeps the numbering, and after any that renumbers, which runs here. Hiding and dimming commute, so the rows are the same either way: the order shows only in which fonts a hook filter's `classify` is asked about (one that keeps the numbering is never asked about a font the hopper left out) and in the order of a row's slots (the hopper's first, as `Main` passes the filters; `tests/site/test_mine.py`).
4. Sort ranked fonts by score (the index's `order`), then unranked fonts by `by_name`.
5. Scores: each ranked font keeps its score `s[i]`, whatever the filters (owner ruling of 2026-09-29, `score_display`: filters only hide rows, with no renumbering and no bands in the list); `held` is `r.held[i]`, unless the view has a `note`; unranked fonts take "Not ranked: <why label>".
6. Apply the external filters with `affectsNumbering: false`. Since scores replaced numbers, steps 3 and 6 only hide or dim; the flag stays, as the hook is frozen.
7. With `sort=name` or `name-desc`, re-sort by `by_name`, keeping the labels; then with `rank-desc` or `name-desc`, reverse the whole order (a true reverse: unranked fonts come first when the rank is reversed).
   - With a search on, the fonts whose own name holds it (`keys[i]` up to its first `|`) then come first, and the fonts found only through another name (a Nerd Font build, an old name) after them, each part in the order above, in every sort: so with a search on, `rank-desc` reverses each part rather than the whole list (owner's site rulings `search_name_first`, 2026-10-05, and `search_name_first_every_sort`, 2026-11-21, which amends `sort_header`'s true reverse for a search).
8. Return `order` (font indexes to show, in order), `labels` (each row's `.rank` text), `scores`, `held`, `dimmed` and `notes` (parallel to `order`), `words` (the index's `score_words`), `shown`, `total` (the size of the rank's universe) and `note` (the view's note, or null).

## 6. CSS parts and tokens

`site/css/*.css` is concatenated in filename order into `/assets/style.<h>.css`, without its `/* … */` comments (`assets.strip_css_comments`): `00-tokens.css` (wave 0), `10-base.css` (A14), `20-list.css` and `25-filters.css` (A2), `27-mine.css` (the hopper, Milestone 3 slice 1), `30-details.css` (A4), `35-specimens.css` (A6), `40-pages.css` (A8), `45-blog.css` (the blog, step 7b).

- Colours come only from the tokens; no other part writes a colour value.
- Focus: `outline: var(--focus-ring); outline-offset: var(--focus-offset);` on `:focus-visible`. No sticky header, so focus is never hidden (2.4.11).
- Breakpoints (custom properties don't work in media queries, so these are fixed): narrow below `60rem` (filters behind the button), phone below `40rem` (specimen box 48 px, the compact first screen and `visually-hidden-phone`), and the header's wordmark 300 px below `52rem`. The first screen's phone rules are written `not all and (min-width: 40rem)`, so that they and the `(min-width: 40rem)` rules never both apply at exactly 640 px.
- Specimens: `.spec { mask-size: contain; mask-repeat: no-repeat; mask-position: left center; height: var(--spec-h); }` and `.spec[data-state="set"] { background-color: var(--c-spec); }`, so the box fills only once its mask is set (an unmasked fill is a solid bar); `.spec` is hidden under `(scripting: none)`, where the `<noscript>` image shows instead; under `forced-colors`, `forced-color-adjust: none` (the token becomes `CanvasText`). The noscript image gets `filter: invert(1)` in dark mode.
- The name once: `.font-title.is-drawn > .font-name { color: transparent; forced-color-adjust: none; }` inside `@supports (mask-image: none)`, and `.font-title.has-spec > .font-name` likewise under `@media (scripting: none)` (section 4); never `opacity`, which hides a selection's or a find-in-page match's highlight too, and `forced-color-adjust: none` keeps forced colours from painting the text over the drawn name. That heading is `align-self: center` over the box, and a ranked row's `.rank` has `min-height: var(--spec-h)` unless its title lacks `has-spec` (`:has()`), so the score is centred on the box (`score_centred`).
- No `@import`, no `@font-face`, and no `url()` with a scheme or another host, a `data:` URL included: the page loads only its own files. The build's lint refuses them.
- The interface font (AUTHORITY.md, "Interface font"): the build writes one `@font-face` for Arimo upright and one for its italic ahead of the parts, both `font-weight: 400 700` and `font-display: optional`, from `/assets/ui/` (section 2). Every page preloads the upright with `<link rel="preload" as="font" type="font/woff2" crossorigin>`, so it is usually there by the first paint. A font that comes later is never swapped in, so no text moves: that page view keeps Liberation Sans or Arial, which have Arimo's widths, and the next page has Arimo from the cache. `tff-site check` holds each file to 30 KB.
- Rows: `li.font { content-visibility: auto; contain-intrinsic-size: auto var(--row-est-h); }`.

**Tokens** (defined in `00-tokens.css` on `:root`; every `--c-` token is redefined for dark mode and for forced colours):

| Token | Use |
|---|---|
| `--font-ui` | all interface text: Arimo, then Liberation Sans and Arial (same metrics) |
| `--font-mono` | the system monospace stack |
| `--fs-small` | small text: badges, meta lines |
| `--fs-base` | body text |
| `--fs-large` | row names, `h3` |
| `--fs-xl` | `h2` |
| `--fs-2xl` | `h1` |
| `--lh-body` | body line height |
| `--lh-tight` | heading line height |
| `--space-1` | 0.25rem |
| `--space-2` | 0.5rem |
| `--space-3` | 0.75rem |
| `--space-4` | 1rem |
| `--space-5` | 1.5rem |
| `--space-6` | 2rem |
| `--space-7` | 3rem |
| `--radius` | corner radius |
| `--measure` | maximum line length of prose |
| `--sidebar-width` | the filter sidebar on wide screens |
| `--target-min` | minimum target size, 24 px (2.5.8) |
| `--spec-h` | specimen box height: 64 px, 48 px on phones (`specimen_box_heights`, 2026-10-05) |
| `--row-est-h` | estimated row height for `contain-intrinsic-size` |
| `--focus-width` | focus outline width |
| `--focus-offset` | focus outline offset |
| `--focus-ring` | the focus outline shorthand |
| `--duration` | transition length; 0 under reduced motion |
| `--c-bg` | page background |
| `--c-surface` | raised areas: sidebar, details panel |
| `--c-fg` | text |
| `--c-muted` | secondary text (still 4.5:1) |
| `--c-border` | control borders (3:1) |
| `--c-divider` | decorative rules only |
| `--c-link` | links |
| `--c-link-visited` | visited links |
| `--c-focus` | focus outline (3:1 on every background) |
| `--c-accent` | primary buttons, and a row's Download link (`download_button`) |
| `--c-accent-fg` | text on `--c-accent` |
| `--c-badge-bg` | badge background |
| `--c-badge-fg` | badge text |
| `--c-warn-bg` | warning background (a font file that didn't load) |
| `--c-warn-fg` | warning text |
| `--c-spec` | specimen fill: `currentColor`, `CanvasText` under forced colours |
| `--c-header-bg` | the header's background: white in both themes |
| `--c-header-fg` | the header's text (the light `--c-fg`, in both themes) |
| `--c-header-link` | the header's links (the light `--c-link`) |
| `--c-header-focus` | the focus outline inside the header, and the skip link's, which shows over it (the light `--c-focus`) |
| `--c-wordmark-bg` | the plate behind the wordmark image: white, under forced colours too (the SVG also draws its own) |

**The blue** is lapis lazuli (the owner's site ruling of 2026-10-07, `lapis_lazuli_blue`): `#26619c` for `--c-link`, `--c-focus` and `--c-accent` in light mode and for `--c-header-link` and `--c-header-focus` in both themes (6.4:1 on white, 5.4:1 on `--c-badge-bg`), and a lighter tint, `#8cb6e3`, for `--c-link`, `--c-focus` and `--c-accent` in dark mode (8.4:1 on the dark `--c-bg`, where true lapis is about 2.8:1). `--c-link-visited` keeps its purple, and forced colours keep the system colours. The favicon, the touch icon and the share image (`site/static/`, drawn by `site/static/_src/make_static.py`) still use the old blue, `#0a56c2`: the ruling names the tokens only, and the images wait for the owner.

## 7. List index JSON

`/assets/list.<h>.json`, built by `tff_site.data.list_index`, preloaded by `<link rel="preload" as="fetch" href>` in the list page's `head` block and fetched from `#list[data-index]`. Columnar: every per-font array has `n` entries, indexed by font index.

- **One request.** `Data.loadIndex` fetches the index as the preload asks for it, `{ mode: 'no-cors', credentials: 'include' }` (`PRELOADED`), so the fetch reuses the preloaded response in every browser. A fetch reuses a preload only when their modes and credentials match. With `crossorigin` on the preload and a plain `fetch()`, Chromium and Firefox matched them, but in WebKit the preload carried an `Origin` header the same-origin fetch didn't, so the two never matched and the index was downloaded twice (2026-11-01). The URL is on the page's own origin (section 5), so the no-cors response is readable. `tests/site/test_list.py` counts one request for it. No CORS pairing was reused in WebKit, `crossorigin="use-credentials"` with `credentials: 'include'` included. In WebKit, unlike Chromium and Firefox, a no-cors preload also holds the page's load event until the index has arrived (the CORS one didn't). The page waits on no load event, and a test that holds the index back loads the page with `wait_until="domcontentloaded"`.

**Font index** `i` is the server-rendered order: fonts ranked in the default rank, Projects (`tff_site.data.DEFAULT_VIEW`, `project`), by score, best first, ties by `order` (`tff_site.data.score_order`), then fonts unranked there by Python `str.casefold()` of the family, then by id.

| Key | Type | Contents |
|---|---|---|
| `v` | int | format version, `4` (`no_tiers_or_ranges`: `u` in place of `tier`; `3`, 2026-09-30: scores, `r.<key>.s`, `held` and `note`, and `order` by score; `2`: `cat` is the site category, and `lics`/`lic` are gone) |
| `commit` | string | the commit in `version.txt` |
| `run_date` | string | `run.date` |
| `n` | int | number of fonts |
| `ids` | string[n] | font ids |
| `cats` | string[] | the five categories, in schema order |
| `cat` | int[n] | index into `cats` of the site category: `monospace` for every monospaced font, else the catalog's `category` (`tff_site.data.site_category`, owner ruling of 2026-09-30) |
| `bits` | int[n] | flags, below |
| `keys` | string[n] | `search_key` of the family, then of each alias in catalog order, joined by `\|` |
| `by_name` | int[n] | font indexes sorted by Python `str.casefold()` of the family, then id |
| `views` | object[] | the catalog's `views` in `config/site.toml`'s order, with each view's `label` and `measures` from it (section 1, `view_labels_short`), and `available: false` for a view it retires (Overall, `overall_retired`) |
| `bands` | string[] | band labels, in order |
| `why_labels` | string[] | unranked-reason labels, in the order `no_deliberate_evidence`, `no_evidence`, `too_new` |
| `score_words` | object | the words around a score for screen readers: `before` ("Score "), `after` (" of 100"), `held` (", from one kind of source"); and `tag` ("Score from one kind of source"), the tag that ends a held row's tags |
| `r` | object | one entry per view with `available: true`, keyed by rank key, below |

**`bits`**: 1 monospace (`is_monospace`), 2 variable, 4 limited accents (`latin.coverage` basic), 8 attribution required, 16 unused (it was "not redistributable" until Rule 3 of 2026-09-30), 32 has a specimen, 64 "Type your own text" available, 128 comes with Windows, 256 macOS, 512 Linux, 1024 Android (from `preinstalled_on` systems' `os`, so 512 is any Linux system, though the row's tag names the systems, up to three or else two and a count, and the details every one (section 3): `comes_with_up_to_three`; a system with `os` `app`, an application's own bundle such as LibreOffice's, sets none; `pulled_in_by` doesn't count), 2048 new (flag `too_new`), 4096 pulled in by a package (`pulled_in_by` is not empty; no filter hides by it), 8192 a Nerd Font build (`links.nerd` is not null; "Nerd Font available" keeps only these, site ruling 2026-09-29). Category Monospace is exactly the fonts with bit 1.

**`r.<rank key>`:**

| Key | Type | Contents |
|---|---|---|
| `order` | int[] | the font indexes ranked in this view, best score first, ties by the catalog's `order` (a font the two-source rule holds back takes its score's place) |
| `s` | int[n] | the score, 1 to 100 (max(1, ⌈100·clip(`score` / 3, 0, 1)⌉), on the score's decimal value), if ranked; else -1 |
| `held` | string (n chars) | `1` if ranked and held back by the two-source rule (`gate_held`), else `0` |
| `note` | string or null | a note shown above the list in this view instead of held markers (Developers & apps) |
| `top` | int[n] | exact rank 1–100, or 0 |
| `band` | int[n] | index into `bands`, or -1 |
| `u` | string (n chars) | `+` if ranked; `-` if in the view's universe but unranked; `.` if not in the universe (a non-monospace font in Coding). It replaced `tier` (format 4): the site shows no tiers |
| `why` | int[n] | index into `why_labels` for unranked fonts, else -1 |

## 8. Details JSON

`/assets/details.<h>.json`, built by `tff_site.data.details`, fetched from `#list[data-details]` on the first details open or a `#font=` load.

| Key | Contents |
|---|---|
| `v` | `2` (`no_tiers_or_ranges`: no `tiers`, and no `tier` or `range` in a font's ranks) |
| `run_date` | `run.date` |
| `views` | the catalog's `views` in `config/site.toml`'s order, with each view's `label` and `measures` from it (section 1, `view_labels_short`), and `available: false` for a view it retires (Overall, `overall_retired`) |
| `bands`, `sources`, `license_classes`, `nerd` | as in the catalog |
| `systems` | the catalog's, best-known first in `tff_site.data.SYSTEM_ORDER` (`data.ordered_systems`; `comes_with_up_to_three`): the order in which the details' "Comes with" names every system that ships a font, and the row's tag the first of them, up to three (section 3) |
| `state_labels` | `{observed, censored, not_covered, too_new}` → label (`censored` → "below the floor") |
| `why_labels` | `{no_deliberate_evidence, no_evidence, too_new}` → label |
| `report` | `{issue_url, email}`: `https://github.com/byronshock/purelyfreefonts/issues/new?template=license.yml`, to which `Details` appends `&font_id=<id>&data_date=<run_date>`, and the fallback address for a `mailto:` link |
| `fonts` | `{<id>: font}`: the catalog's font object without `preview` and `font_file`, and each of its `ranks` without `tier` and `range`, plus `type_own`: `{url, size}` (the hashed `/assets/fonts/…` URL and its size in bytes) or `null` |

Each source links to its credit at `/methodology/#source-<id>`.

## 9. URL hash

The view lives after `#`, so it never reaches the server and nothing is stored.

```
hash  = "#" [ pair *( "&" pair ) ]
pair  = key "=" value              ; value encoded with encodeURIComponent; list items joined by ","
key   = "rank" / "cat" / "var" / "nerd" / "hide" / "q" / "sort" / "font"
      / retired-key / ext-key      ; below
```

| Key | Value | Default (omitted) |
|---|---|---|
| `rank` | a view key with `available: true` | `project` (Projects) |
| `cat` | `sans-serif`, `serif`, `display`, `handwriting` or `monospace` (every monospaced font) | any category |
| `var` | `1`: variable fonts only | off |
| `nerd` | `1`: "Nerd Font available", fonts with a Nerd Font build only | off |
| `hide` | any of `limited` (shown as "Accented letters"), `attr` ("No credit required"), and at most one of `windows`, `macos`, `linux`, `android`, in this order; a second system is dropped | nothing hidden |
| `q` | search text, at most 100 characters | empty |
| `sort` | `rank-desc` (the whole rank order reversed, unranked fonts first), `name` (A–Z) or `name-desc` (Z–A); with a search on, the fonts whose own name holds it come first, then those found only through another name, each part in the sort's order, so `rank-desc` reverses each part rather than the whole list (section 5, step 7: `search_name_first_every_sort`) | `rank` (most popular first) |
| `font` | a font id: its details panel is open | none |

- **Writing:** keys in the table's order, defaults left out; the default view is the empty hash, restored with `history.replaceState(null, '', location.pathname + location.search)`. Discrete changes use `pushState`; search typing uses `replaceState`, debounced 300 ms.
- **A refused write:** WebKit refuses a page's history writes once it has made 100 in 10 seconds, with a `SecurityError` (holding Enter on a sort button gets there). `State` then keeps the change and runs its listeners, so the page, the controls and the state agree and only the URL is behind; it catches the URL up with one `replaceState` a second after the last refusal (`RETRY_MS`), or with the next write the browser takes, and Back skips the entries the refused pushes would have made. While the URL is behind, its `font` pair is older than the state's and isn't adopted. Any other error from a write is thrown as before.
- **Reading:** split on `&`, then each pair at its first `=`; a key seen twice keeps the last value; for the keys in the table, undecodable and invalid values fall back to the default. If the canonical form differs from `location.hash`, it is rewritten with `replaceState`. `popstate` and `hashchange` apply the hash without pushing.
- **Retired keys** (owner rulings of 2026-09-30): `spacing`, `lic` and `redist` are read and dropped, so old links still open and the rewritten hash no longer has them. `spacing=monospaced` becomes `cat=monospace` when the hash has no `cat`; `spacing=proportional`, `lic` and `redist` add nothing (every listed font is redistributable). Milestone 3 must not use these names as extension keys.
- **Extension keys.** A key not in the table and not retired belongs to someone else, for example Milestone 3's system tabs (`os=linux`). `State` never interprets or drops one: when it reads, canonicalises or writes the hash, it keeps every extension pair exactly as written (key and raw value), in its original order, after its own keys. When it writes, it takes the extension pairs from `location.hash` as they stand at that moment, so a change Milestone 3 made meanwhile survives. The default view with extension keys is `#` plus those pairs. `State`'s tests must show that `#rank=coding&os=linux` survives the first load, a filter change and Back.
- **In-page anchors.** `State` runs only on pages with `#list`. A hash of one token with no `=` or `&` that names an element in the document (the skip link's `#main`, `#font-<id>`) is not a view: `State` leaves `location.hash` alone for it, and its next write drops the anchor. A single token that names no element is read as a hash like any other.
- **`font`.** A font the current view hides stays in the hash; its panel opens when a later view shows it.
- **The hopper has no key** (M3-D13 a, amended by `inventory_slice_1_defaults`): nothing of a visitor's list, nor its system or the Show menu, enters the hash, the history or the title. Its controls have no `name`, so `FiltersUI` never reads them as hash keys, and `State` never sees them, and the paste box and the Show menu have `autocomplete="off"`, and so has their form (WebKit heeds it only there), so the browser's session history neither keeps nor restores them on a reload or Back. A link opens the list as it is for everyone; "Clear filters" leaves the hash as section 9 says and sets the Show menu back.
- `rank=rising` while Rising has `available: false` means the default, `project`. So does `rank=overall`: Overall retired on 2026-09-30 (owner ruling `overall_retired`) and has `available: false`, so an old link opens the default view and the rewritten hash drops the pair, as it drops a retired key.
- Example: `#rank=desktop_chosen&cat=serif&hide=limited,windows&font=inter`.

## 10. Milestone 3 hook (`globalThis.tff`)

`Ext` publishes one frozen object once the list is ready, then announces it:

```js
globalThis.tff = Object.freeze({
  version: 1,
  keys: Keys,                                    // { matchKey(s), searchKey(s), DROP_CODEPOINTS, CASEFOLD_EXTRA }
  list: Object.freeze({
    addFilter(id, { classify, note, affectsNumbering = false }),
                                                 // classify(fontId) -> 'show' | 'dim' | 'hide'
                                                 // note(fontId) -> null | string | { text?, badge?,
                                                 //   links?: [{ label, href }], actions?: [{ id, label }] }
                                                 //   shown in the row's div.ext slot (section 4), on any shown row
    removeFilter(id),
    refresh(),                                   // recompute after a filter's inputs change
    getState(),                                  // a copy of the state (section 9's keys, no extension keys)
    setState(partial, { push = true } = {}),     // validated like the hash
    index(),                                     // Promise of the list index (section 7), frozen
    on(type, fn),                                // 'change': fn({ state, shown, total }); returns an off() function
    setSummary(text),                            // text in #ext-summary; null hides it
    specimens: Object.freeze({ pause(), resume(), get paused() }),   // see Previews, below
  }),
});
document.dispatchEvent(new CustomEvent('tff:list-ready', { detail: globalThis.tff }));
```

- **Edge cases.** `addFilter` with an existing id replaces that filter in place; bad arguments throw `TypeError`. `classify` and `note` are called with the options object as `this`. A `classify` that throws or returns anything but `show`, `dim` or `hide` counts as `show`, and a `note` that throws gives no note; each is reported once per filter through `reportError`. Note links keep only relative same-site or `https://` hrefs. `on` knows only `'change'`. `setSummary('')` hides like `null`. `index()` is a deep-frozen copy, loaded once.
- Filters run in the order added; `hide` from any filter wins over `dim`. `affectsNumbering: true` filters run first (View step 3), then the others (step 6). Since scores replaced numbers (2026-09-29), no filter changes a score, so the flag no longer changes what is shown; it stays, as the hook is frozen.
- `dim` rows get `li.font.is-dim`; dimmed text must keep 4.5:1 contrast (no opacity). A note shows on any row that is shown, dimmed or not; when several filters give a note, each gets its own `div.ext`, in the order the filters were added.
- A click on `button.ext-action` dispatches `document` event `tff:row-action` with `detail: { filterId, fontId, actionId }` (delegated from `#list`). Focus stays on the button; if the action hides its row, focus moves to the `.details-toggle` of the next shown row, or to `#main` when none is left.
- **Previews.** `specimens.pause()` and `resume()` take no arguments and are one holder of the previews' pause (`Specimens`, section 5), whoever calls them: `resume()` lifts only the hook's own `pause()`, never the hopper's. The hopper holds its own pause, which the hook can't lift, from the moment a list arrives, lets go of it if that list fails while none has loaded, and once a list loads, only on "Forget this list" (`hopper_previews_all_at_once`, 2026-11-03, amending M3-D10 a); a list that fails never lifts the hook's pause either, nor does Forget. A list that loads asks for every preview not yet asked for, whatever the hook holds: the same files for every list (section 5). `paused` is true while any holder holds the previews.
- `index()` gives what Milestone 3 needs for counts such as "You have 41 of the top 100 in this view": `r[rank].top[i] > 0` marks the exact top 100 of a view, and `ids[i]` names font `i`.
- Milestone 3 keeps its own URL state in extension keys (section 9), which `State` preserves.
- The hook works for either Milestone 3 design (M3-D8): the same list markup (`_list.html.j2`) on the home page or on a `/check/` page.
- **Open for Milestone 3 step 0:** the hook has no way to announce a change it makes (WCAG 4.1.3), for example `refresh({ announce })` or `announce(text)` routed to `Announce`. It is added then, as an additive v1 field, not by changing the frozen hook now.

## 11. Match JSON

`/assets/match.<h>.json` is the hopper's match data (Milestone 3, slice 1). The owner's ruling of 2026-10-22, `inventory_match_data_site_build`, amends Milestone 3 step 3: the build makes the file with `tff_catalog.owned.match_document`, from `names.json` and the catalog's ids (section 1) and the reviewed list's recodes and names, in `tff_site.matchfile`, and no pipeline stage writes it. It is canonical compact JSON like the other payloads, so the same inputs always give the same bytes and the same name. Its schema is `schemas/match.schema.json`, which docs/catalog-schema.md ("The hopper's match file") describes in plain words. `tff-site check` holds it to `budgets.MATCH_MAX` (50 KB gzip -9).

**What the build refuses**, listing every problem (`tff_site.matchfile.match_file`). A names file it can't read, of another run or of the wrong shape (in the stages of section 1), and a malformed reviewed list, are listed together and stop it first, since the checks read both. Past them, a refused recode or reviewed name and what the collision check finds come together, the check running without the refused recodes and names: a refresh that moves a recoded alias and changes the ambiguous set fails once, naming all of it, so the owner is asked once (ops/MONTHLY.md step 5). It refuses:

- a names file of another run, or of the wrong shape (section 1), or a reviewed list that is malformed;
- a `distinct_from` pair that meets (a name of one family that, stripped, is a key at which the other could count as owned: Inter Tight never reaches Inter, M3-D5 a). Only a catalog family can: one outside the catalog is coded `-` and never owned, so a name that reaches it hides nothing, and the build lets it pass;
- a key that a catalog family owns with another family, in the catalog or not: a list's name there would count the catalog family as owned (a key that only families outside the catalog share hides nothing, so the build lets it pass). Step 3 fails one "outside the ambiguous set", and the build fails one in it too: there the hopper doubts only an untrusted name, and a trusted one counts every owned code at the key (`inventory_ambiguous_names` fails the build "on any new, changed or dropped name until the owner has reviewed it"). A family that gains a name at a reviewed ambiguous key leaves the entry's `families` as they were, and changes its `owners`, below, so it gets that line too;
- a catalog name that strips to the key of a family outside the catalog;
- an ambiguous set other than the reviewed one: an ambiguous name nobody has reviewed (the message names its families and its key's owners, what its entry records), a reviewed one whose families or whose key's owners changed, or one that is no longer ambiguous;
- a recode whose key isn't an alias of exactly the family it names, whose family `names.json` has outside the catalog or whose aliases it already gives no owned relation (stale entries that change nothing), or that another name of that family bypasses (a patched build of the recoded name would own the family again, so it needs a recode of its own; every such name is listed in one run, and when the name is one the build can't recode, at the family name's key, which no recode touches, or at a key that another family's alias also has, the message says so instead of asking for its recode; a recode at its family name's key is refused for that alone, since no other recode could save it, and a name whose own listed recode the build left out, bypassed in turn, isn't asked for again);
- a reviewed name whose family `names.json` lacks or has outside the catalog, or whose key `names.json` has already (`matchfile.refused_names`): its own family's is a stale entry, which the data has caught up with, so the entry goes, or turns into a `[[recode]]` where the hopper's relation differs; another family's, or an ineligible name's, is a collision the owner rules on. A reviewed name is otherwise checked as an alias: one that makes a meeting, a shared key or an ambiguous name fails as above, and one that bypasses a recode is named asking for a near-match relation of its own, since a recode names an alias of `names.json`. A recode's advice names the reviewed names that would bypass it with the aliases (`matchfile.RECODABLE_REVIEWED`), so the owner is asked once, and a meeting or a shared key at a reviewed name's key, or a reviewed name that strips to a family outside the catalog, ends naming its entry, which the owner's ruling edits (`REVIEWED_NEAR`, `REVIEWED_GONE`), not `UNLISTABLE`;
- a match file that `owned.Table.from_document`, the reader the page mirrors, refuses.

Editing the reviewed list clears the ambiguous set's, the recodes' and the reviewed names' problems, and only some of the other three, which Milestone 3 step 3 fails "outside the ambiguous set" (and the build a shared key in it too): a `distinct_from` pair that meets, a key that a catalog family owns with another family, and a catalog name that strips to the key of a family outside the catalog (which the ambiguous set, holding catalog families only, can't take). No `[[ambiguous]]` entry clears them. A `[[recode]]` clears a meeting or a shared key when the build takes a recode at its key (`matchfile.recodable_keys`: the aliases there are of one catalog family alone, and not at its own name, and each other name of the family that reaches the key and would bypass the recode, as a HackGen NF build would HackGen's, is an alias the build recodes too, so none of the refusals above applies to the recodes it names) and that family's owned code there makes the problem: it is the meeting's other family, or a catalog family that shares the key with one other family, or only with families outside the catalog. The recode makes those aliases near-matches, which may share a key as a bundle that two families hold does, so that problem ends with `matchfile.RECODABLE`, naming the family and each name of it whose recode the build needs too (`Recodable.also`), so listing them all clears it in one round of review; another family's name at the key doesn't stop it, since a recode touches no family's name. One that a reviewed name makes ends naming its `[[name]]` entry instead (`matchfile.REVIEWED_NEAR` at its key, `REVIEWED_GONE` for a reviewed name that strips outside the catalog), since editing that entry clears it. The rest end with `matchfile.UNLISTABLE`, "no entry in the reviewed list clears this": a meeting at a family's own name, a shared key that families' own names keep shared whatever is recoded, a key whose aliases two families hold (the build refuses a recode there, which would recode both), a key whose recode a name the build can't recode would bypass (the family's own name, as for a family renamed "Sample Sans 08 Bold" that keeps "Sample Sans 08" as an old name, or an alias two families hold), and every stripped catalog name of `names.json` (stripping reads no relation). The owner rules on each: a recode it rules goes in the list on the refresh pull request, and otherwise an alias row through Milestone 1's review, or the change to the build that the ruling asks for, carries it out on `main` before the month runs again (ops/MONTHLY.md step 5). A catalog entry or exit can bring the last one: Archivo leaving the catalog while Archivo Black stays, or Alkalami Light entering while Alkalami stays out. A new catalog family whose name is another family's old name can bring a shared key that a recode clears.

**The reviewed list**, `names.reviewed.toml` beside the names file (section 1), is edited by hand after the owner's review, and each entry cites the ruling in `data/reviews/` that records it. `tests/test_site_contracts.py` checks that every cited ruling is recorded; a ruling still to be asked is listed in its `RULINGS_PENDING`, as a strict xfail that fails once the ruling is recorded, so the exception can't outlive the question. A missing list reviews nothing, so any ambiguous name fails the build. A refresh that changes what the list reviews fails until the list is edited on its pull request; the tests read the ambiguous set, the recodes and the reviewed names from the list too, so they need no edit for any of them, except that an entry citing a newly recorded ruling also names that ruling in `tests/test_site_contracts.py` (`AMBIGUOUS_RULINGS`, `RECODES_RULED` or `NAMES_RULED`, below). The hopper's known answers (`tests/vectors/owned-known-answers.json`) also hold on the committed names, so a refresh that drops a family they name, or changes their result, edits them on the same pull request (ops/MONTHLY.md step 5).

- `[[ambiguous]]` entries (`name`, `families`, `owners`, `ruling`): names that are a family of their own and also, with a style word stripped, a catalog family's weight ("Archivo Black" may be Archivo's Black). The hopper treats them with doubt (`owned.match`): only a trusted name (fc-list's first family, a macOS family, or a PostScript name's part before its hyphen) counts as owned. The committed list holds the five the owner reviewed as a set: Archivo Black, Bungee Hairline, Gentium Book, Gentium Plus Book and Syne Italic (`inventory_ambiguous_names`, 2026-10-23). The ruling also covers Gentium Book as a weight of Gentium Plus, as on the October data, so that refresh edits the entry's families and cites the same ruling; `tests/test_site_contracts.py` checks that every entry citing it is one of those five, with the families it names and the owners read from it (`AMBIGUOUS_RULED`). A refresh that drops one, adds a new name or makes another change to one of the five waits for the owner's review (ops/MONTHLY.md step 5); then a drop removes the entry, and a new name or a change cites the ruling that reviews it instead, so that test needs no edit (the new ruling is named by its kind, below). Besides the families its name may be a weight of, an entry records its key's `owners`: the families that `names.json` gives an owned code there, in the catalog or not (its family name, or an alias that is a build, a rename or a PostScript name; `matchfile.key_owners`), recodes aside, since a recode is reviewed in its own entry. For the five these are each name's own family, the lead's reading of the ruling's "a family of their own" (2026-10-26; the ruling names no owners): archivo-black, bungee-hairline, gentium-book, gentium-book-plus (Gentium Plus Book is its old name) and syne-italic. On the October data Gentium Book is gentium-book-plus's old name too, so that refresh's entry has `owners = ["gentium-book-plus"]` beside `families = ["gentium-plus"]`. The build fails on any change to either, so it sees a drop, a family gaining a name at the key (and a shared key too, above, when a catalog family is among the key's owners), and a one-for-one change of owner, one family leaving `names.json` in the run in which another gains the name, which the families alone missed. They only pass or fail the build: the match file's `amb` is derived, so they change none of the match file's bytes (`version.txt`'s `reviewed_sha256` still records the list, section 2).
- `[[recode]]` entries (`name`, `family`, `relation`, `ruling`): an alias that the hopper codes as a near-match only (`related`, `sibling` or `bundle`), though `names.json` gives it an owned relation. HackGen, a build of Hack in `names.json` through an alias row the ranking keeps, is only related to Hack here (`hopper_hackgen_related`, 2026-10-23). The ruling covers the names of Hack that reach HackGen's key too (`owned.candidates`): a HackGen NF build would own Hack again, so the build asks for its recode, which cites the same ruling. `tests/test_site_contracts.py` checks that every recode citing it is HackGen or such a name, on `hack`, as `related`, and the other way round, that every recode of such a name cites it, so HackGen's can't change relation or ruling unreviewed (a new ruling on HackGen is cited while it is in `RULINGS_PENDING`, and once recorded is added to the test's `RECODES_RULED` with what it covers); a recode of anything else cites the ruling that reviews it. No entry may cite a ruling of the other kind of entry: the test names each ruling the list cites by its kind (`RECODES_RULED` or `NAMES_RULED`, with what it covers, or `AMBIGUOUS_RULINGS`) and fails on a recorded one in none, so each new ruling is added there once recorded. Rec Mono's names are recoded too, as siblings of Recursive (`hopper_rec_mono_near`, 2026-10-28): RecMono and its Nerd Fonts suffixes, and Recursive Code; `RECODES_RULED` covers the names that reach either. A recode changes the match file's codes, and nothing in `names.json`.
- `[[name]]` entries (`name`, `family`, `relation`, `detail`, `evidence`, `ruling`): a name that fonts install under and `names.json` lacks, read from a file that carries it (`evidence`, an https URL; an archive's member after the `#`), with the relation the hopper gives it: a build, with a detail the match file knows, or a near-match (`owned.EXTRA_RELATIONS`). The build adds them as alias rows of their families (`owned.with_extra`), so the match file gains their keys, coded as `names.json`'s aliases are, and `names.json`, the ranking and each font's "Also known as" don't change (`hopper_installed_names`, 2026-10-28). The hopper's suffix rule reaches one from a Nerd Fonts build of it ("MesloLGLDZ Nerd Font Mono" from "Meslo LG L DZ"), and nothing reaches it by prefix. The committed list holds the names a real CachyOS list and staging found missing, and a sweep of Nerd Fonts v3.5.1: Meslo LG's line-gap, DZ and Powerline cuts, ProFont's IIx and Windows files, iA Writer's S and V files and Nerd Fonts' iMWriting names, Cozette's vector and crossed-seven cuts, ET Book's ETBembo, the 33 families of GUST's Latin Modern (`hopper_latin_modern_lm`), Rec Mono's cuts as siblings of Recursive (`hopper_rec_mono_near`), and Nerd Fonts' names for Liberation Sans and Serif, Noto Sans Mono, Overpass Mono and four Monaspace families (`hopper_nerd_sweep`). `tests/test_site_contracts.py` checks that every entry citing one of these rulings is of a family and relation it covers (`NAMES_RULED`); a recode and a name both give a name the hopper's relation, so one ruling may review both. A refresh whose `names.json` gains one of these names fails until the entry goes (ops/MONTHLY.md step 5).

**Loading** (M3-D7 a; `inventory_matcher_on_demand`, 2026-10-23, which amends Milestone 3 step 9's "exactly one new request"): the page names the file in `#list[data-match]` and the hopper's parser and matcher, a script module of their own (section 5), in `#list[data-matcher]`, and nothing else names either (section 4). Nothing loads them with the page. Once a visitor's list arrives (a drop, a chosen file or a paste), the script asks for both, `Data.loadMatch()` and `Data.loadMatcher()`: exactly two new requests, both GETs of those same-origin hashed URLs as the DOM gives them, with no query string and no body. There is a third only when the list index failed to load with the page: `Data.loadMatch` needs the index's `run_date`, and `Data.loadIndex` forgets any failure but `Data.Stale`, so it asks for the index again, a GET of `#list[data-index]`, another fixed hashed URL; each call made while the index still fails asks for it once more. The hopper never makes that call: while the index has failed it takes no list and asks for nothing (section 4), and a list on its way while the index still loads shares the page's one request for it. Nothing from the list goes in any of them, so they are the same for every visitor and every list, all are cached as immutable, and once they have loaded a second list asks for nothing. The matching runs in the page. A 404 or 410 of the match file means the page is more than one deploy old: the receiver keeps one generation of assets for open tabs. The hopper then says the list was updated and asks for a reload, as `Data.Stale` does for the details payload (section 5); the matcher module's script can't tell a 404 from a network error (`load`), so the hopper reads the match file's answer for that. Any other failure gives an error message: a network error, another status, a body that isn't JSON, a file the reader refuses (`format` not `tff-match`, `v` not 1, or a malformed part), or a matcher that failed to load, whose hand-off `Data` refused (section 5) or that took over 30 seconds. The page adds the matcher's script once, ever. A browser may keep a module's failed fetch for the page, so another script for the same URL would fail at once without a request (Chromium does; Firefox asks again), and a module that has run never runs again. So `Data.loadMatcher` keeps a `load` or a `handoff`, as it keeps `Data.Stale`: the hopper's message for either asks for a reload, as for a stale page, and offers no "try again", which could never work. A `timeout` is forgotten: the script may still arrive, and a later call adds no script, but waits on the same one for another 30 seconds and takes its hand-off once it has run; if that script fails in the end, the later call is a `load`, kept. `Data.loadMatch` keeps only `Data.Stale` and forgets every `MatchError`, so a later call asks again, but a retry mends only some of them: a `network`, `status`, `json` or `index`, and `Data.loadMatcher`'s `timeout`. The hopper may offer a retry for those alone. For a `url`, a `format` or a `run_date`, and a file `OwnedMatch.table` refuses (`malformed`), it gives the error message with no "try again": a `url` makes no request and reads the same `#list` attribute again (`Data.loadMatcher` keeps its `url`, as it keeps all but a `timeout`; `Data.loadMatch` forgets its own, which comes back the same), and the others come from hashed files cached as immutable, so a retry reads the browser's copy and fails the same way. The hopper never shows a result it couldn't compute, and never an empty one in its place. `tff-site check` holds the matcher module to `budgets.MATCHER_MAX` (25 KB gzip -9), outside the page's budget, and fails a site where anything but `#list[data-matcher]` names it.

**In the hopper** (`Mine`, section 5; `tests/site/test_mine.py` and `test_privacy.py`). A list arrives as a file dropped on the page or chosen, or a paste checked; an empty paste box is no list and asks for nothing. Then, and only then, `Mine` calls both loaders at once, so the two requests go together, whatever comes of the list; while the list index has failed (the page's note shows) it takes no list and calls neither. It pauses the previews first, as the list arrives, since it then brings `#mine-busy` into view (section 4) and a row the scroll brings near the screen would ask for its preview; a list that fails while none has loaded lets them go on again, unless the hook holds its own pause (section 10). The parser runs as soon as the module has handed over, and its refusal (`OwnedParse`'s `error`: `empty`, `too_big`, `binary`, `font_file`, `html`, `command`, `not_found` or `no_names`) is said in plain words without waiting for the match file, unless the page's note shows by then, which answers it instead (section 4). The matcher reads the match file once (`OwnedMatch.table`), keeps that table, which holds only the file, for later lists, and matches each list in memory; the page keeps the ids of the fonts the list has and a few counts, nothing of its names, and holds the previews' pause (`Specimens.pause`, its own holder) before it redraws, then asks for every preview not yet asked for (`Specimens.loadAll`, `hopper_previews_all_at_once`, amending M3-D10 a). Once both files have loaded, a later list asks for nothing but the previews still not asked for, if any, and the hopper works offline. A failure of either loader is told apart as the Loading paragraph says, the matcher's first, with the match file's own outcome where the matcher's script failed (a stale page shows there):

| What failed | The hopper says | "Try again" |
|---|---|---|
| `Data.Stale`: the match file answered 404 or 410 | "The list was updated. Reload the page to check your fonts." | no: a reload |
| the matcher's `load` or `handoff`, kept by `Data.loadMatcher` | "The font check didn’t load. Check your connection, then reload the page." | no: a reload |
| `network`, `status` or `json` (`Data.loadMatch`), or the matcher's `timeout` | "The font check didn’t load. Check your connection, then try again." | yes, with the same list, which waits in memory until then |
| the list index failed while the list was on its way (`index`, or `Data.Stale` for a 404 or 410), so the page's note shows | nothing of its own: the note above the count ("Filters and search didn’t load. Check your connection, then reload the page.", or "The list was updated. Reload the page to use filters and search." for a stale page) is said again and brought into view | no: a reload (the list can't go live without one) |
| `url`, `format`, `run_date`, a file `OwnedMatch.table` refuses (`malformed`), or anything else | "The font check can’t run on this page, so nothing was left out of the list." | no |

A failure leaves the last list's result as it was, or none: never a result the hopper couldn't compute, and never an empty one in its place.

**In the page.** `Data.loadMatch()` fetches the file, reads it with `response.json()` and checks its `format`, `v` and `run_date` (section 5). `Data.loadMatcher()` defines `globalThis.tffMatcher` as a permanent setter, adds the matcher module's script and takes the one value the module gives it there: a frozen `{ OwnedParse, OwnedMatch }` (section 5). `OwnedMatch.table` reads the match file's object and refuses a malformed one. `OwnedParse.parse` reads a visitor's list and `OwnedMatch.match` matches it, both in memory, and once either returns no script can read anything of the list but its result: they keep nothing from call to call, and each resets the engine's legacy RegExp statics (`RegExp.input`, `lastMatch` and the rest, which hold the text of the last successful match) on its way out. They are ports of `tff_catalog.owned`, and `tests/site/test_owned_js.py` holds them to it in Chromium and Firefox: every vector of `tests/vectors/owned-fonts.json`, the known answers of `owned-known-answers.json` on the committed `build/names.json`'s match file, and lists, match files and words drawn by Hypothesis. Any JSON in a visitor's list reads the same on both sides: one scanner, not `JSON.parse` or `json.loads`, finds its objects, members and strings, so duplicate keys, huge numbers and deep nesting read alike; `JSON.parse` and `json.loads` only decode a single string token that holds an escape. `tests/site/test_perf.py` times them (Milestone 3 steps 4 and 5).

| Key | Type | Contents |
|---|---|---|
| `format` | string | `"tff-match"` |
| `v` | int | format version, `1` |
| `run_date` | string | `run.date` of both files |
| `names_sha256` | string | sha256 of `names.json` in canonical form (`jsonio.canonical_bytes`). It is not the file's hash: `version.txt`'s `names_sha256` is that (section 2) |
| `ids` | string[] | the catalog's font ids, sorted; `<i>` in a code indexes this |
| `k` | object | the `match_key` (`Keys.matchKey`) of every known name → its codes, comma-joined: every `names.json` family's `family` and `names[]`, catalog or not, every `ineligible[]` name, and every name of the reviewed list's `[[name]]` entries. Look keys up in a `Map` or with `Object.hasOwn`: "Constructor" is a font name too |
| `amb` | object | ambiguous keys (step 3's collision check, `owned.check_document`) → the indexes of the catalog families their name may be a weight of |
| `reasons` | string[] | the ineligible reasons in use, sorted; `!<j>` indexes this |
| `words` | object | what `owned.candidates` strips (`owned.WORDS`): `whitespace`, `dashes`, `joiners` and `separators` (hex code points), `style`, `modifiers`, `postscript`, `abbreviations`, `variable`, `variable_joined`, `nerd`, `nerd_tokens`, `cased` |

**Codes**, one per catalog family per key (the strongest), by index; then `-` once at most; then `!` codes:

| Code | The name is | Owned? |
|---|---|---|
| `<i>` | the family `ids[i]` | yes |
| `<i>p` | its PostScript name | yes |
| `<i>b` | a build of the same font (`detail` empty, `variable`, `static`, `opsz`) | yes |
| `<i>r` | an old name (M3-D3 a) | yes |
| `<i>n` | a patched build (`nerd`, `nf`, `nfm`, `nfp`, `propo`, `powerline`, `nl`, `cjk`; M3-D4 a) | yes, while patched builds count |
| `<i>s` | a width sibling folded into it, or an alias the reviewed list recodes, or a reviewed name, as a sibling (Rec Mono of Recursive) | never (M3-D5 a): a near-match |
| `<i>x` | a related family, or an alias the reviewed list recodes, or a reviewed name, as related | never: a near-match |
| `<i>u` | a bundle or package holding it, or an alias the reviewed list recodes, or a reviewed name, as a bundle | never: a near-match |
| `-` | a known family outside the catalog | no; known, so no near-match |
| `!<j>` | an ineligible name, for `reasons[j]` | no |

A reviewed name (`[[name]]`) takes the code its relation gives, as an alias of `names.json` does: a build `b` or `n` by its detail, a rename `r`, a PostScript name `p`, a sibling `s`, a related name `x`, a bundle `u`.

**A worked example.** With the catalog ids `["foo-sans"]` and the run date 2026-01-01, this `names.json`:

```json
{
  "schema_version": "0.1.0-draft",
  "run": {"date": "2026-01-01", "method_version": "2026-01-01"},
  "families": [
    {"id": "foo-sans", "family": "Foo Sans", "in_catalog": true, "superfamily_id": null,
     "names": [
       {"name": "FooSans-Regular", "relation": "postscript"},
       {"name": "Foo Sans Variable", "relation": "build", "detail": "variable"},
       {"name": "Foo Grotesk", "relation": "rename"},
       {"name": "Foo Sans NF", "relation": "build", "detail": "nf"},
       {"name": "Foo Sans Gen", "relation": "build", "detail": ""},
       {"name": "Foo Sans Narrow", "relation": "sibling"},
       {"name": "Foo Text", "relation": "related"},
       {"name": "Foo Collection", "relation": "bundle"}
     ],
     "distinct_from": []},
    {"id": "foo-sans-black", "family": "Foo Sans Black", "in_catalog": false,
     "superfamily_id": null, "names": [], "distinct_from": []}
  ],
  "ineligible": [{"name": "Foo Icons", "reason": "icon"}]
}
```

with this reviewed list beside it ("Foo Sans Black" is ambiguous: a family, and also Foo Sans's Black; "Foo Sans Gen" is recoded):

```toml
[[ambiguous]]
name = "Foo Sans Black"
families = ["foo-sans"]
owners = ["foo-sans-black"]
ruling = "example_ambiguous"

[[recode]]
name = "Foo Sans Gen"
family = "foo-sans"
relation = "related"
ruling = "example_recode"
```

gives this match file, `names_sha256` and `words` left out. `tests/test_site_contracts.py` checks it.

```json
{
  "format": "tff-match",
  "v": 1,
  "run_date": "2026-01-01",
  "ids": ["foo-sans"],
  "k": {
    "foocollection": "0u",
    "foogrotesk": "0r",
    "fooicons": "!0",
    "foosans": "0",
    "foosansblack": "-",
    "foosansgen": "0x",
    "foosansnarrow": "0s",
    "foosansnf": "0n",
    "foosansregular": "0p",
    "foosansvariable": "0b",
    "footext": "0x"
  },
  "amb": {"foosansblack": [0]},
  "reasons": ["icon"]
}
```
