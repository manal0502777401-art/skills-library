---
name: reviewer-response
description: Write a point-by-point response to journal reviewers and plan the manuscript revisions. Use for الرد على المحكمين، خطاب الرد، revision, or response to reviewers.
---

# Response to reviewers

New skill for Dr. Manal's library (gap noted in her review). Input: the decision letter
with reviewer comments, and her manuscript.

## Steps
1. **Parse** every comment into a numbered list (Reviewer 1.1, 1.2 …, Editor E.1). Split
   comments that contain several requests.
2. **Triage** in a table, in Arabic: comment | type (major / minor / editorial) |
   what is really being asked | suggested action (accept and revise, partly accept,
   respectfully disagree with reason) | effort | where in the manuscript.
   Flag requests that need new analysis or data, and any reviewers who contradict each other.
3. Wait for her decisions on contested points if she wants, otherwise draft with the
   suggested actions and say so.
4. **Draft the response letter** (English):
   - Short thanks to the editor and reviewers, once, not in every reply.
   - For each comment: the comment in italics, the response, and the change with page/
     line numbers and the new text quoted.
   - Disagree politely with evidence and citations, never defensively.
5. **Revise the manuscript text** for the agreed changes, ready for tracked changes, and
   list any new references (verify with `citation-checker`).
6. Final check: every comment answered, numbering matches, word limits still met.

## Output
`response_to_reviewers.docx` and a list of manuscript edits (or a tracked-changes copy
when she provides the .docx).

## Rules
Never claim a change was made that is not in the manuscript. Never fabricate analyses
or results to satisfy a reviewer; when new analysis is needed, use
`nursing-mixed-methods-analysis` on her data.
