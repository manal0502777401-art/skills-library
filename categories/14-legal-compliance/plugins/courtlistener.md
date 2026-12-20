# 📦 `courtlistener`

- **التصنيف:** ⚖️ [القانون والامتثال والأبحاث القضائية](../README.md) (`Legal, Research & Compliance`)
- **عدد المهارات:** 4
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`courtlistener`** | 📦 إضافة | Foundation skill for the CourtListener MCP server. Load it before the first CourtListener tool call in a conversation. Covers which search type to use, how to keep calls few, how to handle rate limits and sign-in errors, when the account-changing tools may be used, and how to report results. Use when the user asks to find a court opinion, case, docket, filing, judge, or oral argument, asks about U.S. case law, or mentions CourtListener, RECAP, or PACER. Don't use for legal advice or for courts outside the United States. |
| **`courtlistener-docket-research`** | 📦 إضافة | Finds and reads federal court dockets and filings in CourtListener's RECAP archive of PACER records. Use when the user asks for a docket, the filings or latest activity in a federal case, a complaint, motion, order, or brief, cases involving a party or attorney, or cases before a particular judge, wants to follow a case or get docket alerts, or mentions RECAP or PACER. Load the `courtlistener` skill first. Don't use for finding case law by topic; use an opinion search for that. |
| **`courtlistener-judge-research`** | 📦 إضافة | Researches a U.S. judge with CourtListener: biography, court positions and appointment, opinions written, oral arguments heard, and judicial financial disclosures. Use when the user asks who a judge is, who appointed them, what they have ruled or written on a topic, what cases are before them, or what their financial disclosures show. Load the `courtlistener` skill first. |
| **`courtlistener-verify-citations`** | 📦 إضافة | Checks whether the legal citations in a brief, memo, opinion, or other text are real and point to the cases they claim to. Load this skill before calling `analyze_citations`, `extract_citations`, or `resume_citation_analysis`. Use when the user asks to verify, check, validate, or audit citations, asks whether a citation or case is real, or wants a cite-check or a table of authorities reviewed. Load the `courtlistener` skill first. |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة courtlistener ضمن تصنيف القانون والامتثال والأبحاث القضائية لمساعدتي في: [اكتب وصف مهمتك هنا]
```
