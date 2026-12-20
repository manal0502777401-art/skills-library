# 📦 `arize-skills` — مراقبة وتقييم أداء نماذج الذكاء الاصطناعي Arize

- **القسم:** 📈 [المراقبة وتتبع الأخطاء وإدارة الحوادث](../README.md) (`Observability, Monitoring & Incidents`)
- **عدد المهارات:** 18 | **الحالة:** 📦 كتالوج
- **فتح في الداش بورد:** [عرض مهارات `arize-skills` في لوحة التحكم](https://manal0502777401-art.github.io/skills-library/#plugin=arize-skills)

[← العودة للقسم](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات وشرح وظيفة كل مهارة قبل الاستعمال

| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | الوصف الأصلي |
| :--- | :--- | :--- | :--- |
| **`arize-admin`** | تشغيل وإدارة واجهات البرمجة API عبر arize (admin). | عند الحاجة إلى تشغيل وإدارة واجهات البرمجة API | Manages Arize users, organizations, spaces, projects, roles, role bindings, resource restrictions, and API keys via the ax CLI. Use for ente... |
| **`arize-ai-provider-integration`** | إنشاء وبناء الذكاء الاصطناعي والنماذج اللغوية عبر arize (ai provider integration). | عند الحاجة إلى إنشاء وبناء الذكاء الاصطناعي والنماذج اللغوية | Creates, reads, updates, and deletes Arize AI integrations that store LLM provider credentials used by evaluators and other Arize features. ... |
| **`arize-annotation`** | إرشاد ومراجعة قوائم الانتظار Queues عبر arize (annotation). | عند الحاجة إلى إرشاد ومراجعة قوائم الانتظار Queues | Creates and manages annotation configs (categorical, continuous, freeform label schemas) and annotation queues (human review workflows) on A... |
| **`arize-compliance-audit`** | فحص وتدقيق الذكاء الاصطناعي والنماذج اللغوية عبر arize (compliance audit). | عند الحاجة إلى فحص وتدقيق الذكاء الاصطناعي والنماذج اللغوية | INVOKE THIS SKILL when auditing an AI agent or LLM app for regulatory compliance. Covers EU AI Act, GPAI Code of Practice, GDPR, NIST AI RMF... |
| **`arize-dataset`** | إنشاء وبناء الاستعلامات وSQL عبر arize (dataset). | عند الحاجة إلى إنشاء وبناء الاستعلامات وSQL | Creates, manages, and queries Arize datasets and examples. Covers dataset CRUD, appending examples, exporting data, and file-based dataset c... |
| **`arize-evaluator`** | إنشاء وبناء الذكاء الاصطناعي والنماذج اللغوية عبر arize (evaluator). | عند الحاجة إلى إنشاء وبناء الذكاء الاصطناعي والنماذج اللغوية | Handles LLM-as-judge and code evaluator workflows on Arize including creating/updating evaluators, running evaluations on spans or experimen... |
| **`arize-experiment`** | إنشاء وبناء تحسين الأداء والسرعة عبر arize (experiment). | عند الحاجة إلى إنشاء وبناء تحسين الأداء والسرعة | Creates, runs, and analyzes Arize experiments for evaluating and comparing model performance. Covers experiment CRUD, exporting runs, compar... |
| **`arize-instrumentation`** | إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية عبر arize (instrumentation). | عند الحاجة إلى إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية | Adds Arize AX tracing to an LLM application for the first time. Detects the stack, routes to the single matching integration doc, wires auto... |
| **`arize-instrumentation-health`** | فحص وتدقيق التتبع والأداء Tracing عبر arize (instrumentation health). | عند الحاجة إلى فحص وتدقيق التتبع والأداء Tracing | Audits instrumentation health of existing Arize traces. Runs deterministic checks over a bounded span sample (orphaned/uncategorized/duplica... |
| **`arize-link`** | تحليل ومراقبة قوائم الانتظار Queues عبر arize (link). | عند الحاجة إلى تحليل ومراقبة قوائم الانتظار Queues | Generates deep links to the Arize UI for projects, traces, spans, sessions, datasets, experiments, labeling queues, evaluators, and annotati... |
| **`arize-migrate-braintrust`** | إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية عبر arize (migrate braintrust). | عند الحاجة إلى إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية | Migrates LLM observability from Braintrust into Arize AX — historical trace import via OTLP (BT output→output.value, span_parents, one AX tr... |
| **`arize-migrate-langfuse`** | إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية عبر arize (migrate langfuse). | عند الحاجة إلى إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية | Migrates LLM observability from Langfuse into Arize AX — historical trace import via OTLP (LF output→output.value, sessionId→session.id), da... |
| **`arize-migrate-langsmith`** | إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية عبر arize (migrate langsmith). | عند الحاجة إلى إعداد وتخصيص الذكاء الاصطناعي والنماذج اللغوية | Migrates LLM observability from LangSmith into Arize AX — historical trace import via OTLP (LS outputs→output.value, session/thread→session.... |
| **`arize-phoenix-migration`** | فحص وتدقيق التتبع والأداء Tracing عبر arize (phoenix migration). | عند الحاجة إلى فحص وتدقيق التتبع والأداء Tracing | Migrate existing Phoenix (PX) traces, datasets, experiments, and stored evaluation results into Arize AX and verify the imported records. Us... |
| **`arize-prompt-optimization`** | تحليل ومراقبة تحسين الأداء والسرعة عبر arize (prompt optimization). | عند الحاجة إلى تحليل ومراقبة تحسين الأداء والسرعة | Optimizes, improves, and debugs LLM prompts using production trace data, evaluations, and annotations. Extracts prompts from spans, gathers ... |
| **`arize-prompts`** | إنشاء وبناء خطوط المعالجة وسير العمل عبر arize (prompts). | عند الحاجة إلى إنشاء وبناء خطوط المعالجة وسير العمل | INVOKE THIS SKILL for Arize Prompt Hub and `ax prompts` workflows: author or import templates and save (Workflows A–B), label/promote (C), o... |
| **`arize-span-routing`** | تشغيل وإدارة التتبع والأداء Tracing والتنقل وتوجيه المسارات عبر arize (span routing). | عند الحاجة إلى تشغيل وإدارة التتبع والأداء Tracing والتنقل وتوجيه المسارات | Use when one Python service must send each agent's, tenant's, team's, or request's spans to its correct Arize space and project using applic... |
| **`arize-trace`** | تحليل ومراقبة التتبع والأداء Tracing عبر arize (trace). | عند الحاجة إلى تحليل ومراقبة التتبع والأداء Tracing | Downloads, exports, and inspects existing Arize traces and spans to understand what an LLM app is doing or debug runtime issues. Covers expo... |

## أمر جاهز للاستعانة بهذه الإضافة

```text
أريد الاستعانة بمهارات إضافة arize-skills (مراقبة وتقييم أداء نماذج الذكاء الاصطناعي Arize) ضمن قسم المراقبة وتتبع الأخطاء وإدارة الحوادث لمساعدتي في: [اكتب وصف مهمتك هنا]
```
