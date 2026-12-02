---
id: TASK-4
title: 'Score display: a green rising or red falling triangle beside each score'
status: To Do
assignee: []
created_date: '2026-09-30 12:19'
updated_date: '2026-09-30 13:05'
labels:
  - site
dependencies: []
references:
  - docs/milestone-2.md
  - AUTHORITY.md
priority: medium
ordinal: 4000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
On 2026-09-30 the owner asked for the score display to be coded with a green rising or red falling triangle. Milestone 2 replaces rank numbers with scores, 100·Φ(z) of the engine's fused z-score, drawn as blue bars (AUTHORITY.md, "Scores instead of numbers"; docs/milestone-2.md step 3 already lists the bars, their accessible text and the sort). This task adds only the marker for how a font's score moved since the previous monthly refresh, so a visitor can see which fonts are gaining or losing ground. It needs a previous month's data, which exists only once the monthly refresh runs (Milestone 1 step 19). catalog-site.json carries each rank's current score but not the previous one, so the site data must gain it: before the step 20 freeze, or as an additive change after it. Open questions for the owner before building: how large a move counts as rising or falling; whether the value shown is the 0 to 100 score or the z-score itself; and whether the triangle appears in the row, in the details panel, or both.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A ranked font whose score rose since the previous refresh shows a green upward triangle beside its score, and one whose score fell shows a red downward triangle
- [ ] #2 A font with no previous score, or one that moved less than the owner's threshold, shows no triangle
- [ ] #3 The direction is carried by the triangle's shape and by accessible text (for example "up 4 since August"), not by colour alone (WCAG 1.4.1); both colours reach 3:1 against the background in light and dark themes, and the triangle stays visible under forced colours
- [ ] #4 catalog-site.json carries what the site needs for the comparison, documented in its schema and in site/CONTRACT.md
- [ ] #5 The owner's answers to the open questions are recorded in AUTHORITY.md and in data/reviews/site/
- [ ] #6 Browser tests cover rising, falling, unchanged and new fonts, in both themes and under forced colours
<!-- AC:END -->

## Comments

<!-- COMMENTS:BEGIN -->
created: 2026-09-30 13:05
---
2026-09-30, owner ruling score_previous_bootstrap: the data this task needs now has its place before the catalog-site.json v1 freeze. Every rank entry in catalog.json and catalog-site.json carries previous_score, the font's score in the last published catalog, kept month to month in state/published_scores.json. To bootstrap, and only then, previous_score equals score until a monthly refresh has been merged, so no triangle can show yet; tff-catalog validate asserts it. The triangles themselves are deferred until there is real month-over-month data. See AUTHORITY.md, "Scores instead of numbers", and the pull request that adds the field.
---
<!-- COMMENTS:END -->
