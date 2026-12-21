---
name: paper-retrieval-extraction
description: Get open-access full texts of research papers and extract their key data into an evidence table. Use for جلب الأبحاث، استخراج البيانات، جدول الأدلة, download papers, or data extraction.
---

# Paper retrieval and data extraction

Adapted from the Antigravity skills `paper-finder` and `paper-processing`, focused on
building evidence tables for nursing reviews and introductions.

## Input
DOIs, PMIDs, titles, a results file from `nursing-literature-search`, or PDFs she uploads.

## 1. Retrieve (legally only)
For each paper, try in order:
1. Europe PMC full text for papers with a PMCID:
   `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`.
2. OpenAlex `open_access.oa_url` / `best_oa_location.pdf_url` via `https://api.openalex.org/works/doi:<doi>`.
3. The publisher page if it is open access.
Never use shadow libraries. When no legal copy exists, mark "abstract only" and list
these papers so she can get them through her university library.

## 2. Process each paper
From PDF/XML, pull out structured text by section (Background, Methods, Results,
Discussion, Limitations), tables, and supplementary files (.xlsx, .csv, .docx). Keep page
or section references so every extracted value can be traced.

## 3. Extraction form (default for nursing studies)
Author (year) | Country / setting | Aim | Design | Theory/framework | Sample (n, who,
sampling) | Instruments (name, reliability) | Intervention / phenomenon | Key findings
(with numbers: means, %, OR/β, p, CI, effect size) | Qualitative themes | Limitations |
Relevance to her study.
Adjust the columns when she provides her own form or review protocol.

## 4. Deliver
- `evidence_table.xlsx`, one row per study, plus a sheet for papers not retrieved.
- A short Arabic summary: what was retrieved, what was not, and patterns seen across
  studies (designs, regions, instruments used most).
- The same table formatted for a manuscript (Word-ready) when asked.

## Rules
- Extract only what the paper reports. Write "NR" (not reported) rather than guess.
- Copy numbers exactly; double-check a sample of rows against the source.
- Flag discrepancies between abstract and full text.
