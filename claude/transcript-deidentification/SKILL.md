---
name: transcript-deidentification
description: Remove or code personal identifiers from interview transcripts, open-ended answers and datasets before analysis or sharing, in Arabic and English. Use for إخفاء الهوية، إزالة البيانات الشخصية، de-identify transcripts.
---

# De-identifying transcripts and data

Concept adapted from `deidentify` in Aperivue/medsci-skills (MIT). Their Python script
was NOT used or reviewed; this version is instruction-only, and any code it writes is
shown to Dr. Manal and run locally on her data.

## When
Before any transcript or dataset is analysed with AI tools, shared with a co-author or
statistician, or attached as supplementary data. Ideally she uploads files that are
already de-identified; if not, process them first and analyse only the clean copy.

## Identifiers to find (Arabic and English)
Names and nicknames (including "أبو/أم + name", titles like د./أ.), hospital, ward,
unit, city and neighbourhood names; ID, file, phone and employee numbers; exact dates
(birth, admission), ages over 89; email, social media handles; rare job titles or
events that identify a person in a small unit (indirect identifiers).

## Procedure
1. Agree a coding scheme: participants P01…, nurses N01…, sites H1/H2, wards W-A…
2. Pass 1 (pattern rules): numbers, phones, emails, dates → placeholders.
3. Pass 2 (reading): names and indirect identifiers, including spelling variants and
   dialect forms; replace with codes in [brackets], e.g. [Nurse N03], [Hospital H1].
4. Keep the linkage key (real ↔ code) in a separate, protected file that is never
   uploaded or shared.
5. Produce a change log (line, type, replacement) and a list of uncertain cases for her
   to decide.
6. Check that meaning is preserved for analysis (role, gender, experience kept as
   categories where relevant).

## Output
Clean transcript(s), change log, uncertain-cases list, and a sentence for the Methods/
ethics section describing the de-identification.

## Rules
Never print the linkage key in chat. Automated detection misses things: she reviews the
uncertain list before the file is considered clean.
