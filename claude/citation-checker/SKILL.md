---
name: citation-checker
description: Audit a manuscript's reference list and cited claims: verify each reference exists, fix metadata and style, flag retractions and unsupported claims. Use for تدقيق المراجع، فحص المراجع، or check my references.
---

# Citation checker for nursing manuscripts

Adapted from the Antigravity `citation-checker` skill. Use it on a full manuscript
(Word/PDF) or a standalone reference list. Report in Arabic unless she writes in English;
keep references in their original language.

## Steps
1. **Extract** every reference and every in-text citation (numbered or author–year).
   Note the style used (APA 7 is usual in nursing journals; Vancouver in some medical ones).
2. **Cross-match** in-text citations to the list: cited but missing, listed but never
   cited, numbering out of order, author–year mismatches.
3. **Verify each reference** online, in this order, never from memory:
   - DOI present → `https://api.crossref.org/works/<doi>`.
   - No DOI → Crossref `https://api.crossref.org/works?query.bibliographic=<title+first author+year>&rows=3`,
     then PubMed E-utilities, then OpenAlex.
   - Compare title, authors, year, journal, volume, issue, pages. Add the DOI when missing.
4. **Retractions and corrections**: check PubMed publication type `Retracted Publication`
   and Crossref `update-to` / `relation` fields. A retracted source is a critical issue.
5. **Claim check** (on request, or for claims that carry the argument, such as
   prevalence figures and key effects): fetch the abstract or open-access full text and
   judge whether the cited source supports the sentence: Supported / Partly / Not supported /
   Could not access. Quote the supporting line.
6. **Currency**: flag when more than half the references are older than 10 years, or when
   key claims rest on old sources and newer evidence exists.
7. **Self-citation and predatory journals**: mention a high self-citation share; flag
   journals that look predatory, with the reason, but do not assert it as fact.

## Output
- A summary first: total references, verified, corrected, not found, retracted,
  unsupported claims.
- A table (also saved as `citation_audit.xlsx`): No. | Reference as written | Status |
  Problem | Corrected reference (in the target style) | DOI.
- A clean, corrected reference list in the journal's required style, ready to paste.
- If she gives a target journal, check its reference rules (style, max number, DOI required).

## Rules
- Never invent a DOI or correct a reference to a paper you did not find. "Not found" is a
  valid result.
- Keep her original wording in the manuscript; only propose edits.
