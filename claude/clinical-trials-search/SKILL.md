---
name: clinical-trials-search
description: Search ClinicalTrials.gov for registered trials on a nursing topic, intervention or condition, and summarise designs and outcomes. Use for التجارب السريرية المسجلة, ClinicalTrials.gov, or NCT lookups.
---

# Clinical trials registry search

Adapted from the Antigravity `clinical-trials-database` skill.

## When it helps
- Checking whether a nursing intervention is already being trialled (novelty and gap).
- Finding outcome measures and sample sizes others used, to plan her own study.
- Finding unpublished or ongoing trials for a systematic review (reduces publication bias).

## How
Use the ClinicalTrials.gov API v2 (no key needed):
- Search: `https://clinicaltrials.gov/api/v2/studies?query.cond=<condition>&query.intr=<intervention>&query.term=<other terms>&pageSize=100`
  - Optional filters: `filter.overallStatus=RECRUITING|COMPLETED|...`,
    `query.locn=Saudi Arabia`, `filter.advanced=AREA[StudyType]INTERVENTIONAL`.
  - Page with `pageToken` from `nextPageToken`.
- One trial: `https://clinicaltrials.gov/api/v2/studies/<NCT id>`.
Fall back to web fetch of the same URLs if code has no network. Mention that WHO ICTRP
and the Saudi Clinical Trials Registry may hold trials not on ClinicalTrials.gov.

## Output
- Arabic summary: number of trials, status split, countries, typical designs and sample
  sizes, most common primary outcomes and instruments, and whether results are posted.
- Table (`trials.xlsx`): NCT | Title | Status | Phase/type | Country | Population | n |
  Intervention | Comparator | Primary outcome (measure, time point) | Start–end | Results posted | Linked publication (PMID).
- One paragraph she can adapt for a "gap" or "rationale" section, citing NCT numbers.

## Rules
Report only what the registry returns. Registered ≠ published: say which trials have
results or publications.
