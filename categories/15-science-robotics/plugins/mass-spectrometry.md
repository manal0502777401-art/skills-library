# 📦 `mass-spectrometry`

- **التصنيف:** 🔬 [العلوم والأبحاث الحيوية والروبوتات والتعليم](../README.md) (`Science, Biotech, Robotics & EdTech`)
- **عدد المهارات:** 13
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`adduct-mass`** | 📦 إضافة | Converts between the observed precursor m/z of an MS2 ion and the neutral monoisotopic mass of the analyte for a known ESI adduct, and looks up an adduct's charge, polarity and monomer ion. Use when the adduct is reported with the spectrum. Don't use for inferring an unknown adduct or for average molecular weights. |
| **`credentials`** | 📦 إضافة | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| **`gnps-spectral-search`** | 📦 إضافة | Searches the public GNPS spectral libraries for experimental reference MS2 spectra that match a measured MS2 spectrum, directly or as mass-shifted analogs, and annotates the top hits. Use when identifying a compound by library matching of its MS2 spectrum, as the first identification step after spectrum preprocessing and before formula prediction or in-silico fragmentation. Don't use for MS1 spectra, in-silico or de novo fragmentation, or molecular formula determination. |
| **`magma`** | 📦 إضافة | Annotates the MS2 fragment peaks of one candidate structure (SMILES) with in-silico substructures from MAGMa. Use when checking how well a known candidate explains a tandem mass spectrum of a singly charged protonated, deprotonated or common salt-adduct ion. Don't use for MS1 spectra, multiply charged ions, other adducts, or for retrieving or ranking candidates. |
| **`metfrag`** | 📦 إضافة | Ranks candidate molecular structures for an MS2 fragment spectrum by MetFrag in-silico fragmentation, with candidates from PubChem or a given list of SMILES. Use when identifying the structure behind a tandem mass spectrum whose neutral precursor mass and singly charged adduct are known. Don't use for MS1 spectra, multiply charged precursor ions, or to determine the molecular formula or the adduct. |
| **`mona-spectral-search`** | 📦 إضافة | Searches the MassBank of North America (MoNA) library for reference MS2 spectra (experimental, plus flagged in-silico ones) that match a measured MS2 fragment spectrum and ranks them by cosine similarity. Use when identifying a compound from its MS2 spectrum and observed precursor m/z, as the first identification step after spectrum preprocessing and before formula prediction or in-silico fragmentation. Don't use for MS1 spectra, in-silico fragmentation, formula or structure prediction, or other spectral libraries. |
| **`neutral-loss-lookup`** | 📦 إضافة | Matches m/z differences in a tandem mass spectrum (MS/MS) against a curated list of literature neutral losses, such as water, carbon dioxide, or sugar, sulfate and phosphate conjugate losses. Use when screening the MS/MS spectrum of a singly charged precursor ion for characteristic neutral losses. Don't use for multiply charged precursor ions, MS1-only spectra, or ranking candidate structures. |
| **`rdkit-smiles-validation`** | 📦 إضافة | Validates a SMILES structure with RDKit and reports its canonical SMILES, molecular formula, monoisotopic mass, ring and double-bond counts and degrees of unsaturation (RDBE). Use when asked whether a SMILES or structure is valid or chemically sensible (valences, charges), when checking a candidate structure, comparing it with a known or predicted formula, or counting its rings or degrees of unsaturation. Don't use for converting between ion m/z and neutral mass, compound lookup or scoring a structure against a spectrum. |
| **`sirius`** | 📦 إضافة | Ranks candidate molecular formulas for one singly charged MS2 precursor ion and annotates its fragment peaks with fragment formulas, de novo or for a known formula. Use when the molecular formula behind an MS2 spectrum is unknown or needs confirmation, or to explain fragment peaks by formula. Don't use for MS1-only spectra, multiply charged or radical precursor ions, or structure identification. |
| **`spectral-coverage`** | 📦 إضافة | Computes how much of a measured MS/MS spectrum a list of explained fragment peaks covers, by peak count and by intensity. Use when comparing how well candidate annotations or structures explain the same spectrum. Don't use for predicting fragments, annotating peaks, or searching spectral libraries. |
| **`spectrum-preprocessing`** | 📦 إضافة | Preprocesses (cleans and validates) a measured MS2 fragment peak list (m/z window, noise cut-off, peak-count limits, optional removal of peaks next to the precursor, merge of repeated m/z values). Use when an MS2 peak list or spectrum file must be preprocessed before formula, structure or library-search analysis. Don't use for MS1 spectra or for adduct or neutral-mass calculations. |
| **`uv`** | 📦 إضافة | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| **`workflow-skill-creator`** | 📦 إضافة | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we just did", "package this workflow" or similar. Do not use for creating skills from scratch without an existing workflow (use a generic skill-creator for that). |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة mass-spectrometry ضمن تصنيف العلوم والأبحاث الحيوية والروبوتات والتعليم لمساعدتي في: [اكتب وصف مهمتك هنا]
```
