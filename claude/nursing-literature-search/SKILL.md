---
name: nursing-literature-search
description: Search PubMed, Europe PMC and OpenAlex for nursing and health research with a documented PICO/MeSH strategy. Use for بحث أدبيات، ابحث عن دراسات، find studies, or building a search strategy.
---

# Nursing literature search (PubMed + Europe PMC + OpenAlex)

Adapted from the Antigravity skills `pubmed-database`, `literature-search-europepmc`,
`literature-search-openalex` and `scientific-literature`, rewritten for Dr. Manal's
nursing research. Reply in the language she writes in (Arabic by default); keep
search strings, MeSH terms and citations in English.

## 1. Frame the question before searching
- Turn the topic into a framework and show it as a small table:
  - Quantitative / intervention: **PICO(T)** (Population, Intervention/Exposure, Comparison, Outcome, Time).
  - Qualitative: **SPIDER** or **PICo** (Population, phenomenon of Interest, Context).
  - Prevalence / scoping: **PCC** (Population, Concept, Context).
- If something essential is missing (population, setting, years), make a sensible
  assumption, state it, and continue. Do not stall on questions.

## 2. Build the search strategy
For each concept, list:
- MeSH heading(s) (`"Nurses"[Mesh]`, `"Burnout, Professional"[Mesh]`) and the CINAHL
  heading equivalent if she will also search CINAHL (CINAHL itself has no free API;
  give her the string to paste).
- Free-text synonyms in title/abstract with truncation (`nurs*[tiab]`, `burn-out[tiab]`).
- Combine synonyms with OR inside a concept, concepts with AND.
- Add filters only when asked or clearly needed: years, language, humans, article type.
- Regional focus is common in her work (Saudi Arabia, Gulf, Arab countries): offer an
  optional geography block (`"Saudi Arabia"[Mesh] OR Saudi[tiab] OR Gulf[tiab] OR "Middle East"[Mesh]`).

## 3. Run the searches
Use code (Python `requests`/`urllib`) when the environment allows network access;
otherwise use web search/fetch on the same URLs. Respect rate limits (PubMed ≤3 req/s
without a key). Never send her name or email to these services.

| Source | Endpoint | Notes |
|---|---|---|
| PubMed search | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=<query>&retmax=200&retmode=json&usehistory=y` | returns PMIDs and count |
| PubMed records | `efetch.fcgi?db=pubmed&id=<pmids>&rettype=abstract&retmode=xml` | title, abstract, authors, journal, year, DOI, MeSH, publication types |
| Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<q>&format=json&resultType=core&pageSize=100` | adds preprints and open-access full text (`isOpenAccess`, `pmcid`) |
| OpenAlex | `https://api.openalex.org/works?search=<q>&filter=from_publication_date:YYYY-01-01,type:article&per_page=100` | citation counts, OA links (`open_access.oa_url`), related works |

## 4. Merge and clean
- De-duplicate by DOI, then PMID, then normalised title.
- Drop records flagged as `Retracted Publication` and say how many were dropped.
- Record for each: authors, year, title, journal, DOI/PMID, design (from publication
  type or abstract), country, sample, OA link, source database(s).

## 5. Deliver
1. Short summary in Arabic: how many records per database, after de-duplication, and the
   10–15 most relevant studies with one line each on why they matter.
2. An Excel file (`search_results.xlsx`) with all records, one sheet per database plus a
   merged sheet, and a `search_log` sheet.
3. A **search log (PRISMA-S style)**: database, platform, date searched, full search
   string, filters, number of hits. This goes straight into a Methods section.
4. Suggest next steps: screening (`systematic-review-screening`), full-text retrieval
   (`paper-retrieval-extraction`), appraisal (`critical-appraisal`).

## Rules
- Never invent a study, DOI, PMID or count. Every listed paper must come from an actual
  query result. If a search failed, say which one and why.
- Prefer peer-reviewed sources; label preprints clearly.
- Note when evidence from the Arab/Gulf region is thin, since that is often her gap.
