# 📦 `scientific-literature`

- **التصنيف:** 🔬 [العلوم والأبحاث الحيوية والروبوتات والتعليم](../README.md) (`Science, Biotech, Robotics & EdTech`)
- **عدد المهارات:** 19
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`citation-check-viewer`** | 📦 إضافة | Interactive scientific citations diagnostics and reference auditing viewer. Renders bibliography metadata verification, claim-level fact-checking results, and manuscript PDF evidence highlights from citation audit outputs. Use when the user asks to visualise citation audit results, display fact-checking findings, review bibliography discrepancies, or inspect citation evidence in the PDF manuscript. MANDATORY final step after every citation audit or check: read and follow this skill right after completing extraction and verification (and optional claim fact-checking) to call load_audit and format the final reply. |
| **`citation-checker`** | 📦 إضافة | Audits scientific bibliographies and fact-checks attributed claims against cited papers. Extracts references and attributed claims from manuscripts or standalone reference lists, verifies reference metadata via CrossRef/OpenAlex and web search, and—when checkable attributed claims are present—downloads full-text PDFs of claim-grounding papers to check whether they support the claims made (skipping entailment checks for reference-only inputs). Use when auditing citation accuracy, verifying bibliography or reference-list integrity, detecting fabricated references, or fact-checking academic documents. Don't use for general literature search (use literature-search-openalex or literature-search-arxiv), generic PDF reading (use pdf-reader), or non-academic web URLs. |
| **`clinical-trials-database`** | 📦 إضافة | Query ClinicalTrials.gov via APIv2. Use when you want to search for trials by condition, drug, location, status, or phase; retrieve trial details by NCT ID; check eligibility/inclusion criteria; count trials across conditions or time periods; identify a sponsor's trial portfolio; find recruiting trials for patient matching. |
| **`credentials`** | 📦 إضافة | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| **`curated-dataset-viewer`** | 📦 إضافة | Displays curated scientific datasets as an interactive table with source evidence quotes, pipeline progress, and source paper links. Supports filtering, sorting, and CSV or Excel (.xlsx) export. Use when showing curation results or tracking a running curation pipeline. |
| **`dataset-curator`** | 📦 إضافة | Extracts structured data points, measurements, and annotations from scientific literature into strict JSON schemas, with scalable delegation patterns for multi-paper collections. Use when the user asks to curate, extract, or compile structured datasets from scientific papers. |
| **`literature-search-arxiv`** | 📦 إضافة | Search for scientific papers, preprints, and publications on arXiv. Extract metadata, abstracts, and download full-text PDFs or HTML versions of papers. Use when the user asks to find research papers, literature, or specific arXiv IDs. |
| **`literature-search-biorxiv`** | 📦 إضافة | Browse and filter life sciences, biology, and medical preprints from bioRxiv and medRxiv. Supports fetching paper metadata by DOI, and browsing by date range with category and keyword filters. Keyword filtering is local, so date ranges MUST be narrow (1-4 weeks) with a category to prevent timeouts. |
| **`literature-search-europepmc`** | 📦 إضافة | Search Europe PMC for scientific literature and download open-access full texts and PDFs. Retrieve full-text XML/plain text by PMCID, get citation lists and bibliography. |
| **`literature-search-openalex`** | 📦 إضافة | Query the OpenAlex scholarly database for research papers, authors, institutions, topics, sources, publishers, funders, geo-locations, and keywords. Use when searching academic papers, resolving DOIs, downloading open-access PDFs, finding an author's publications, aggregating bibliometric data (citation counts, h-index, impact factor), exploring the research taxonomies, or performing DOI lookups. |
| **`map-ncbi-taxonomy`** | 📦 إضافة | Use when you need to map a free text species name to a clear scientific term (NCBI taxonomy id). |
| **`map-uberon`** | 📦 إضافة | Use when you need to map a free text anatomical location or cell type to a clear scientific term. |
| **`openfda-database`** | 📦 إضافة | Query, search, and download data from the openFDA API for drugs, devices, foods, tobacco, cosmetics, animal and veterinary products, substances, and transparency data. Use for FDA adverse events, recalls, labeling, approvals, shortages, 510(k) clearances, NDC lookups, and any FDA safety or regulatory data query across all 28 API endpoints. |
| **`paper-finder`** | 📦 إضافة | Use when downloading academic papers / literature (as pdfs, xmls, tex, txt, figures, or supplements). Do NOT use for paper search or querying paper metadata without downloading. |
| **`paper-processing`** | 📦 إضافة | Use when decomposing downloaded academic paper directories, PDFs, or supplementary files (.xlsx, .xls, .csv, .tsv, .docx, .doc, .zip) into structured text segments, high-resolution figure images, tabular schemas, and bounding-box coordinates for provenance tracking and sidecar highlighting. Do NOT use for searching literature databases or downloading papers from external URLs. |
| **`predictingthepast`** | 📦 إضافة | Ancient text restoration, attribution, dating, contextualization, and embedding via Aeneas (Latin) / Ithaca (Ancient Greek). Use when asked to "restore", "attribute", "date", "contextualize", "find parallels", "where was it written", "when was it written", "embed", or "analyze" an ancient text, inscription, or epigraphic document, or when the user mentions "Aeneas", or "Ithaca". |
| **`pubmed-database`** | 📦 إضافة | Search PubMed for scientific literature, including published clinical trials. Fetch abstracts and full text. Link published research to biological databases (gene, protein, nucleotide, PubChem) to discover associations between papers and specific compounds or genes. Verify medical spelling, match raw citations, and cache result sets for bulk processing. Interfaces NCBI E-utilities and PMC BioC APIs. |
| **`uv`** | 📦 إضافة | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| **`workflow-skill-creator`** | 📦 إضافة | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we just did", "package this workflow" or similar. Do not use for creating skills from scratch without an existing workflow (use a generic skill-creator for that). |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة scientific-literature ضمن تصنيف العلوم والأبحاث الحيوية والروبوتات والتعليم لمساعدتي في: [اكتب وصف مهمتك هنا]
```
