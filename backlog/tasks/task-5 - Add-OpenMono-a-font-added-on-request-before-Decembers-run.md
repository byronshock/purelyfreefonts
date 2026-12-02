---
id: TASK-5
title: 'Add OpenMono, a font added on request, before December''s run'
status: To Do
assignee: []
created_date: '2026-12-02 04:06'
labels: []
dependencies: []
references:
  - 'https://openmono.com'
  - 'https://github.com/anomalyco/openmono'
  - 'https://news.ycombinator.com/item?id=50724381'
documentation:
  - docs/milestone-more-fonts.md
  - docs/ranking-methodology.md
type: task
ordinal: 5000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
OpenMono, a new monospace family, was posted to Hacker News (https://news.ycombinator.com/item?id=50724381). It is handled as a font added on request (owner ruling `font_requests` of 2026-09-29; AUTHORITY.md, "Every qualifying font is listed").

It waits for December's monthly run. November's run is about to be replayed from `main` as the site's first monthly update (PLAN-launch.md), and a family added to `config/foundries.toml` before then would change that run. It should still land before December's run, since GitHub release evidence is the growth between two snapshots, so collection should start as early as it safely can.

No scored source carries it yet, so it will stay unranked. It reaches the site only when it earns a rank (most likely once a Homebrew cask appears, and 60 days after that) or when the A–Z list of docs/milestone-more-fonts.md ships. It can be that milestone's test family added on request.

Facts from a web read on 2026-12-01, not yet checked by the pipeline:
- Maker: Anomaly (https://anoma.ly), the team behind OpenCode. Site https://openmono.com; repository https://github.com/anomalyco/openmono.
- A custom Iosevka build, like Ioskeley Mono and Zed Sans, which are families of their own. v1.000 on 2026-11-21, v1.001 on 2026-11-28.
- License: SIL OFL 1.1 with no Reserved Font Name. Copyright lines: Renzhi Li (Belleve Invis), Ahmed Hatem (Ioskeley Mono's designer) and Anomaly.
- 90 static styles (9 weights, 5 widths, upright and italic) and about 3,527 characters: Latin with Vietnamese and IPA, plus Greek, Cyrillic and Armenian.
- Ships with OpenMono Nerd, the maker's own Nerd Font build, and OpenMono Kinky.
- Not on Google Fonts, Fontsource, Homebrew (its README says a cask is not available yet) or npm.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 The owner has ruled in chat, with the rulings recorded under `data/reviews/`, on accepting OpenMono, on whether OpenMono Kinky is a family of its own or a style of OpenMono, on its download link (gate K), and on OpenMono Nerd as a Nerd Font build by the maker
- [ ] #2 The license and Latin gates pass on files pinned to a commit: the OFL text in `config/license-texts.toml` and a Regular font file in `config/foundries.toml`
- [ ] #3 OpenMono is in `config/foundries.toml` with the date it was added and that it came by request, never who asked
- [ ] #4 The releases of anomalyco/openmono are collected as a main-channel repository, and every release file maps to a family through the alias table, the Nerd files as Nerd builds
- [ ] #5 The change lands on `main` only after November's run has merged
- [ ] #6 The first monthly run after it lands shows OpenMono in `review.md` as passing the gates and unranked, and snapshots its GitHub releases
<!-- AC:END -->
