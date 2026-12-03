---
id: TASK-5
title: 'Add OpenMono, a font added on request, before December''s run'
status: In Progress
assignee:
  - '@claude'
created_date: '2026-12-02 04:06'
updated_date: '2026-12-03 16:58'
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
- [x] #1 The owner has ruled in chat, with the rulings recorded under `data/reviews/`, on accepting OpenMono, on whether OpenMono Kinky is a family of its own or a style of OpenMono, on its download link (gate K), and on OpenMono Nerd as a Nerd Font build by the maker
- [x] #2 The license and Latin gates pass on files pinned to a commit: the OFL text in `config/license-texts.toml` and a Regular font file in `config/foundries.toml`
- [x] #3 OpenMono is in `config/foundries.toml` with the date it was added and that it came by request, never who asked
- [ ] #4 The releases of anomalyco/openmono are collected as a main-channel repository, and every release file maps to a family through the alias table, the Nerd files as Nerd builds
- [ ] #5 The change lands on `main` only after November's run has merged
- [ ] #6 The first monthly run after it lands shows OpenMono in `review.md` as passing the gates and unranked, and snapshots its GitHub releases
- [ ] #7 OpenMono's Nerd Font link is labelled "OpenMono Nerd", the maker's name for it (owner ruling openmono_links of 2026-12-03)
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Check OpenMono against Rules 1-4, D3, D4 and the link policy on files pinned to the commit of release v1.001, then ask the owner the four rulings in chat and record them in data/reviews/config/2026-12-03.toml and AUTHORITY.md.
2. config/foundries.toml takes families added on request: new keys added and by_request in config_model.FoundryFamily, checked by config.check_foundries, kept in the foundries snapshot and carried to the family's record as added_by_request. Add Anomaly with OpenMono and OpenMono Kinky, and openmono.com to the collector's hosts.
3. Pin OFL.txt for both families in config/license-texts.toml, as a researched text (it lacks one word of the OFL's disclaimer).
4. Collect anomalyco/openmono in config/sources/github_releases.toml, and give the github_repos alias miner its rules: OpenMono.zip and OpenMonoKinky.zip as packages, OpenMonoNerd.zip as a Nerd build of OpenMono, OpenMonoAll.zip as a bundle of both families.
5. Open the pull request as a draft and hold it until November's run (#133) has merged.
6. At the first run that collects the releases (December): review the miner's four alias candidates under gate A, so the rows land in data/aliases.csv; label the Nerd link 'OpenMono Nerd' (links.maker_build would say 'OpenMono NF'); check review.md shows OpenMono passing the gates and unranked.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-03: the owner ruled in chat (data/reviews/config/2026-12-03.toml): OpenMono accepted; OpenMono Kinky a family of its own (the owner's choice; Claude had recommended a build of OpenMono), so OpenMonoAll.zip is a bundle with half credit; download link https://openmono.com, and OpenMono Nerd as the maker's Nerd build linked to the releases page, labelled 'OpenMono Nerd'.

Checked by hand with the pipeline's own functions on the files at commit 3eeaab3859c4bc7e4bb1a3502900fcdb6c6cffff (tag v1.001): latin.glyph_test gives extended for OpenMono-Regular.ttf and OpenMonoKinky-Regular.ttf (no Kernel or Core code point missing, Latin share 0.63); both are monospace; name IDs 13 and 14 name only the OFL. OFL.txt (sha256 1cd7104e...) matches no canonical text because the disclaimer lacks the word 'any', so it is a researched text; read whole, it names no restriction and no other license.

Alias rows cannot be added before the family is in a run's universe: validate's alias_target check fails a row whose family is no family that run, and a replay of November's snapshots has no OpenMono. So the miner's table holds the mapping, and the rows land at the first run that collects the releases (gate A). The Nerd link and its label follow those rows.

2026-12-03, draft pull request #136 (claude/openmono-on-request), held until #133 merges. Criteria 1 to 3 are met in it: the four rulings are in data/reviews/config/2026-12-03.toml; the pinned OFL.txt and Regular files pass the license and Latin checks, run by hand with license_l3 and latin.glyph_test; config/foundries.toml lists both families with added = 2026-12-03 and by_request, which tests/collectors/foundries/test_foundries.py pins. A local offline replay of 2026-11-20 from the branch passes every hard check and leaves the catalog as #133 has it. Open: criterion 4's alias rows, 6 and 7 wait for the first run that collects the releases; 5 for the merge after #133.
<!-- SECTION:NOTES:END -->
