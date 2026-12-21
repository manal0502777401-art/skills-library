---
name: qualitative-thematic-analysis
description: Run reflexive thematic analysis (Braun & Clarke six phases) on nursing interviews, focus groups or open-ended survey answers, with codebook, theme map and rigour statement. Use for التحليل الموضوعي، ترميز المقابلات، thematic analysis.
---

# Qualitative thematic analysis (Braun & Clarke)

Adapted for Dr. Manal from `thematic-analysis` (keemanxp, MIT) and the qualitative skills
in poemswe/co-researcher (MIT). Works alone or as the qualitative strand inside
`nursing-mixed-methods-analysis`. Arabic transcripts are analysed in Arabic; codes and
themes are reported in English with the Arabic quote and a faithful translation.

## Before starting (ask once if not given)
Research question; approach (reflexive TA by default; codebook TA or framework analysis
if she prefers); inductive vs deductive (e.g. a nursing theory); number of transcripts;
whether data are already de-identified (if not, run `transcript-deidentification` first).

## The six phases
1. **Familiarisation** – read all data; per-transcript memo of first impressions.
2. **Initial coding** – line-by-line codes, semantic and latent; keep a code log
   (code, definition, example quote with participant ID and line).
3. **Generating themes** – cluster codes into candidate themes and sub-themes; show a
   thematic map (Mermaid diagram or table).
4. **Reviewing themes** – check each theme against coded extracts (level 1) and the
   whole dataset (level 2); merge, split or drop; report what changed and why.
5. **Defining and naming** – for each theme: name, central organising concept,
   2–3 sentence definition, boundaries (what it is not), sub-themes.
6. **Writing up** – analytic narrative, not a list of quotes: each theme argues a point,
   2–3 short quotes (ID, gender/role, unit), and links to literature in the Discussion.

## Outputs
- Codebook table (code | definition | inclusion | exclusion | example quote | n
  participants).
- Theme table with participant spread (how many of N endorsed each theme).
- Methods paragraph: approach, who coded, software (NVivo/ATLAS.ti/manual), reflexivity,
  how disagreements were resolved, saturation or information power.
- Rigour statement mapped to Lincoln & Guba (credibility, dependability,
  confirmability, transferability) and audit trail.
- COREQ items the analysis covers (pass to `reporting-guideline-check`).

## Rules
- Never invent or "smooth" quotes; translations must keep meaning and be labelled.
- Do not count frequencies as if themes were variables; report spread descriptively.
- Themes are interpretations: show the reasoning so a second coder can challenge it.
- Flag when data are too thin for a theme rather than forcing one.
