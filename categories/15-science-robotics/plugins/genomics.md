# 📦 `genomics`

- **التصنيف:** 🔬 [العلوم والأبحاث الحيوية والروبوتات والتعليم](../README.md) (`Science, Biotech, Robotics & EdTech`)
- **عدد المهارات:** 18
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`alphagenome-atlas-website-links`** | 📦 إضافة | Constructs deep-links and URLs for the AlphaGenome Atlas website. Supports generating single-variant exploration links (1-based VCF-style coordinates), genomic locus views (1-based closed chr:start-end), candidate summary tables, and AlphaGenome reference vs. alternate predictions. Use when visualizing, exploring, charting, or linking genetic variants and genomic loci on the AlphaGenome Atlas, or when asked to inspect, view, or link predictions for a genomic variant. Don't use for computing raw AlphaGenome variant predictions directly without Atlas URLs (use alphagenome-model or alphagenome-variant-impact-score). |
| **`alphagenome-model`** | 📦 إضافة | Use when running live DNA sequence predictions, variant or interval scoring, track plotting, in silico mutagenesis (ISM), single-cell expression conditioning, input-gradient attribution, or GENCODE/condition lookups in human (GRCh38) or mouse (mm10) with the alphagenome Python SDK (v2 default, v1 legacy). Don't use for ClinVar pathogenicity, empirical GTEx eQTLs, precomputed Atlas AVI / batch VCF scans, or Atlas website deep links. |
| **`alphagenome-variant-impact-score`** | 📦 إضافة | Score, annotate, and analyze the functional impact of genetic variants using AlphaGenome Variant Impact (AVI) scores. Query variants by chromosome, position, and ref/alt alleles, annotate VCF/tabular callsets, perform saturation mutagenesis window scans (1-based closed chr:start-end), and extract GENCODE v46 GTF gene/exon/junction coordinates all via the AlphaGenome Atlas API. |
| **`clinvar-database`** | 📦 إضافة | Use when needing clinical significance, pathogenicity classifications (e.g., Pathogenic, Benign, VUS), clinical evidence rationales, or finding "hard positive" benchmark controls for human genomic variants. |
| **`credentials`** | 📦 إضافة | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| **`dbsnp-database`** | 📦 إضافة | Use when you want to look up, map, and search for short genetic variants (SNPs, indels) in NCBI's dbSNP database. Resolves between rsIDs, genomic coordinates in VCF format, and HGVS strings. For an rsID, returns variant type, gene associations, clinical significance, allele frequencies, and genomic coordinates (GRCh38). |
| **`embl-ebi-ols`** | 📦 إضافة | Query and search the EMBL-EBI Ontology Lookup Service (OLS) for biomedical ontology terms, definitions, and hierarchies across 250+ ontologies (e.g., GO, DOID, HP). Use when the user asks to search for terms, retrieve details, navigate hierarchies (parents, children, ancestors), look up properties and individuals, get autocomplete suggestions, or access ontology metadata and statistics. |
| **`encode-ccres-database`** | 📦 إضافة | Query the ENCODE Registry of cis-Regulatory Elements (cCREs) via the SCREEN GraphQL API, or make custom queries to the ENCODE Portal REST API for experiments and files (ChIP-seq peaks, etc.). Use when you want to query regulatory annotations or raw experimental data across human cell types. |
| **`ensembl-database`** | 📦 إضافة | Query the Ensembl database to resolve gene, transcript, and protein IDs, fetch genomic or protein sequences, retrieve gene structures (exons), and get variant consequence and effect predictions (VEP). Use this skill as a primary ID translator, genomic sequence database and variant effect prediction tool. |
| **`gnomad-database`** | 📦 إضافة | Query the Genome Aggregation Database (gnomAD). Use when determining the rarity or allele frequency of specific genetic variants, retrieving gene constraint metrics (pLI, LOEUF) to assess loss-of-function intolerance, finding variants in a genomic region or gene, or querying structural variants. Don't use for analyzing individual patient genomes, tracking somatic mutations in cancer (use COSMIC), or requesting raw sequencing reads (use ENA). |
| **`gtex-database`** | 📦 إضافة | Use when you want to retrieve quantitative RNA expression data and variant eQTL information from the GTEx (Genotype-Tissue Expression) Project across 54 non-diseased tissue sites. |
| **`jaspar-database`** | 📦 إضافة | Query the JASPAR database for Transcription Factor (TF) binding profiles. Use when retrieving Position Frequency Matrices (PFMs) or Position Weight Matrices (PWMs) for specific TFs, resolving gene symbols to JASPAR Matrix IDs, or getting TF metadata. Supports multiple output formats (MEME, TRANSFAC, PFM, JASPAR, YAML). |
| **`opentargets-database`** | 📦 إضافة | Query Open Targets Platform for target-disease associations, drug target discovery, tractability/safety data, genetics/omics evidence, known drugs, for therapeutic target identification. |
| **`quickgo-database`** | 📦 إضافة | Query the QuickGO and Evidence & Conclusion Ontology (ECO) REST API. Use this when you need to map genes to biological processes, molecular functions, or cellular components, find genes associated with a specific pathway/GO term, or explore the Gene Ontology hierarchy. Do not use for querying drug targets (use OpenTargets) or mechanistic signaling pathway diagrams (use KEGG). |
| **`ucsc-conservation-and-tfbs`** | 📦 إضافة | Fetch Evolutionary Conservation scores (phyloP, phastCons) and Transcription Factor Binding Sites (TFBS) from the UCSC Genome Browser. Use when analyzing whether genomic variants or regions are evolutionarily conserved, functionally important, or bounded by TF regulators across major projects (ENCODE, JASPAR, ReMap). |
| **`unibind-database`** | 📦 إضافة | Queries the UniBind database for experimentally validated transcription factor (TF) binding sites. Use when retrieving direct TF-DNA interaction datasets, downloading binding site coordinates (BED/FASTA) for local analysis, or listing available datasets by species, cell line, or TF name. Don't use to query specific intervals, locations, genes, motif models or expression data. |
| **`uv`** | 📦 إضافة | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| **`workflow-skill-creator`** | 📦 إضافة | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we just did", "package this workflow" or similar. Do not use for creating skills from scratch without an existing workflow (use a generic skill-creator for that). |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة genomics ضمن تصنيف العلوم والأبحاث الحيوية والروبوتات والتعليم لمساعدتي في: [اكتب وصف مهمتك هنا]
```
