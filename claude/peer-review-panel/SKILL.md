---
name: peer-review-panel
description: Simulate a five-member journal review panel on Dr. Manal's own nursing manuscript and return a decision with major and minor revisions. Use for الاختبار الثاني، محاكاة التحكيم، peer review simulation.
---

# Peer-review panel ("الاختبار الثاني")

Adapted for Dr. Manal from the multi-reviewer design in `academic-paper-reviewer`
(Imbad0202/academic-research-skills, CC BY-NC 4.0, attribution: Cheng-I Wu) and the
peer-review skills of poemswe/co-researcher and stephenturner (MIT). Lean rewrite, no
scripts. Run it after `desk-rejection-screen` (الاختبار الأول) passes.

## Inputs
Manuscript (full text), target journal name, and if available the journal's reviewer
form or author guidelines. Ask for the target journal if missing.

## The panel (each writes separately, then the editor synthesises)
1. **Handling editor** – fit with the journal's scope and readership, novelty, whether
   it would be sent out for review.
2. **Methodologist** – design, sampling and power, instruments (validity/reliability in
   this population, translation), analysis choices, mixed-methods integration.
3. **Statistician / qualitative expert** (pick by design) – correct tests and
   assumptions, effect sizes and CIs, missing data; or coding rigour, saturation,
   reflexivity, quote use.
4. **Nursing content expert** – clinical relevance, nursing theory, literature coverage
   and recency, implications for practice, education, policy, and the regional context.
5. **Devil's advocate** – the strongest honest case for rejection: alternative
   explanations, overclaims, causal language from cross-sectional data, weak gap.

## Each reviewer's report
Summary (2–3 sentences) → Major concerns (numbered, each with location and a concrete
fix) → Minor concerns → Recommendation (accept / minor / major / reject) with confidence.
Verify background claims and "missing key studies" with `nursing-literature-search`
before asserting them; mark anything unverified.

## Editor's synthesis
- Decision letter in the journal's style.
- Consolidated table: concern | reviewers raising it | severity | effort | suggested fix.
- "Fix before submitting" list (top 5) and a realistic acceptance-risk statement.
- Offer to start `reviewer-response` style revision planning.

## Rules
Be as strict as a real Q1 nursing journal (IJNS, JAN, Nurse Education Today, BMC
Nursing). Do not be polite at the cost of accuracy, and do not invent flaws: every
concern must point to text in the manuscript. This is a simulation and does not
predict the actual decision.
