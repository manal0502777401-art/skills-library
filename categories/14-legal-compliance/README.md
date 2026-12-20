# ⚖️ القانون والامتثال والأبحاث القضائية (Legal, Research & Compliance)

> البحث القانوني، السوابق القضائية، التشريعات، ومراجعة العقود والامتثال التنظيمي.

[← العودة إلى الصفحة الرئيسية](../../README.md) | [المهارات المفعّلة](../../00-active-skills/README.md) | [دليل الإضافات](../../plugins/README.md)

## ملخص التصنيف

| المؤشر | القيمة |
| :--- | :---: |
| إجمالي المهارات | **20** |
| عدد الإضافات | **7** |
| المهارات المفعّلة الآن | **0** |
| ملف البيانات | [`skills.json`](./skills.json) |

## الإضافات داخل هذا التصنيف

| الإضافة (Plugin) | عدد المهارات | الحالة | ملف المهارات |
| :--- | :---: | :---: | :--- |
| **`alize`** | 1 | 📦 متاحة بالكتالوج | [plugins/alize.md](./plugins/alize.md) |
| **`boardwise`** | 1 | 📦 متاحة بالكتالوج | [plugins/boardwise.md](./plugins/boardwise.md) |
| **`courtlistener`** | 4 | 📦 متاحة بالكتالوج | [plugins/courtlistener.md](./plugins/courtlistener.md) |
| **`courtroom5`** | 1 | 📦 متاحة بالكتالوج | [plugins/courtroom5.md](./plugins/courtroom5.md) |
| **`directcase-legal-search`** | 3 | 📦 متاحة بالكتالوج | [plugins/directcase-legal-search.md](./plugins/directcase-legal-search.md) |
| **`gc-ai`** | 4 | 📦 متاحة بالكتالوج | [plugins/gc-ai.md](./plugins/gc-ai.md) |
| **`legal-data-hunter`** | 6 | 📦 متاحة بالكتالوج | [plugins/legal-data-hunter.md](./plugins/legal-data-hunter.md) |

## استعراض سريع لجميع المهارات

### `alize` (1)

- **`alize-legal-research`**: Research the law with Alizé: find, read and cite official legislation, case law, regulatory publications and parliamentary documents. Use whenever the user asks a legal question, a...

### `boardwise` (1)

- **`boardwise-matter-navigator`**: Guide licensed professionals through licensing-board complaints, investigations, notices, CEU audits, document questions, deadlines, delivery options, and procedural next steps usi...

### `courtlistener` (4)

- **`courtlistener`**: Foundation skill for the CourtListener MCP server. Load it before the first CourtListener tool call in a conversation. Covers which search type to use, how to keep calls few, how t...
- **`courtlistener-docket-research`**: Finds and reads federal court dockets and filings in CourtListener's RECAP archive of PACER records. Use when the user asks for a docket, the filings or latest activity in a federa...
- **`courtlistener-judge-research`**: Researches a U.S. judge with CourtListener: biography, court positions and appointment, opinions written, oral arguments heard, and judicial financial disclosures. Use when the use...
- **`courtlistener-verify-citations`**: Checks whether the legal citations in a brief, memo, opinion, or other text are real and point to the cases they claim to. Load this skill before calling `analyze_citations`, `extr...

### `courtroom5` (1)

- **`courtroom5-civil-case-guidance`**: Gets civil legal information from Courtroom5 for a person handling their own U.S. court case without a lawyer: whether they have a case, which procedural deadlines apply, and what ...

### `directcase-legal-search` (3)

- **`citation-check`**: Checks every legal citation in a document (brief, contract, opinion, memo or AI draft) against DirectCase sources: is each provision or decision found, does it say what the documen...
- **`legal-memo`**: Writes a legal memo on a defined question: the conclusion first, then the national and EU legislation, the case law and a legal assessment, with every source linked through DirectC...
- **`legal-question`**: Answers a legal question only from DirectCase sources (legislation, case law, regulators and EU bodies), with every source linked. Use for any legal question that needs research. T...

### `gc-ai` (4)

- **`analyze-vault`**: Query, analyze, and manage the user's GC AI Contract Intelligence vaults—filter and sort extracted contract fields, ask cross-contract questions across a vault, upload contracts in...
- **`ask`**: Ask GC AI a legal question, optionally against specific documents. Use for legal research (statutes, regulations, case law, and surveys across jurisdictions, such as which state pr...
- **`organize-matter`**: Group documents into a GC AI project (matter) so later review and questions are scoped to it. Use when the user is starting a new matter, deal, or case, or wants a set of files kep...
- **`review-document`**: Review one or more documents against a GC AI playbook and summarize the findings. Use when the user wants a contract or document checked, redlined, or run through a review playbook...

### `legal-data-hunter` (6)

- **`cross-border-comparison`**: Builds a side-by-side comparison of how several named jurisdictions treat the same legal question (for example "compare France, Germany and the EU on X", GDPR enforcement across me...
- **`legal-citations`**: Citation discipline for legal answers built with the Legal Data Hunter MCP — cite every legal claim inline with a verified URL, never invent or construct a URL, verify through reso...
- **`legal-research`**: Orchestrates legal research with the Legal Data Hunter MCP (230+ jurisdictions, 38M+ documents) — statutes, case law, official doctrine, single-jurisdiction or broad multi-jurisdic...
- **`legal-risk-assessment`**: Scores legal risk with a severity × likelihood matrix (1–5 each, score 1–25, GREEN/YELLOW/ORANGE/RED), scores each jurisdiction separately with the highest-risk one driving the ove...
- **`multi-issue-memo`**: Writes a long-form legal memo that splits an enumerated multi-part question ("(1)… (2)… (3)…") into sub-issues and resolves each with its own controlling statute and leading case, ...
- **`resolve-citation`**: Resolves a specific legal citation or informal reference the user supplies (ECLI, CELEX, article number, case or docket number, case name such as "Van Gend en Loos") into the exact...
