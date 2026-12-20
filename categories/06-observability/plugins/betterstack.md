# 📦 `betterstack` — مراقبة التوافر والسجلات والإنذارات Better Stack

- **القسم:** 📈 [المراقبة وتتبع الأخطاء وإدارة الحوادث](../README.md) (`Observability, Monitoring & Incidents`)
- **عدد المهارات:** 16 | **الحالة:** 📦 كتالوج
- **فتح في الداش بورد:** [عرض مهارات `betterstack` في لوحة التحكم](https://manal0502777401-art.github.io/skills-library/#plugin=betterstack)

[← العودة للقسم](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات وشرح وظيفة كل مهارة قبل الاستعمال

| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | الوصف الأصلي |
| :--- | :--- | :--- | :--- |
| **`chart-alerts`** | إنشاء وبناء المقاييس واللوحات والتحليلات والتنبيهات والمراقبة عبر betterstack (chart alerts). | عند الحاجة إلى إنشاء وبناء المقاييس واللوحات والتحليلات والتنبيهات والمراقبة | Guide for creating and managing Better Stack chart alerts. Load when asked to set up alerting, create alerts on charts, or configure monitor... |
| **`chart-generation`** | بحث واستخراج المقاييس واللوحات والتحليلات عبر betterstack (chart generation). | عند الحاجة إلى بحث واستخراج المقاييس واللوحات والتحليلات | Complete reference for chart types, units, and settings on Better Stack dashboards. Load right before creating charts - after the queries ar... |
| **`chart-styling`** | تشغيل وإدارة المقاييس واللوحات والتحليلات عبر betterstack (chart styling). | عند الحاجة إلى تشغيل وإدارة المقاييس واللوحات والتحليلات | Better Stack chart styling and advanced settings reference - series colors and order, number chart coloring thresholds, heatmap color catego... |
| **`collector-queries`** | نشر وإطلاق الاستعلامات وSQL عبر betterstack (collector queries). | عند الحاجة إلى نشر وإطلاق الاستعلامات وSQL | Proven metrics queries for Better Stack Collector sources (the source tool's Platform "Collector") - per-host node_* metrics, per-container ... |
| **`connect-betterstack`** | أتمتة وربط وكلاء الذكاء الاصطناعي عبر betterstack (connect betterstack). | عند الحاجة إلى أتمتة وربط وكلاء الذكاء الاصطناعي | Connect the Better Stack MCP server and check that it works. Use when the user installs the Better Stack plugin or asks to set it up, when a... |
| **`dashboard-builder`** | إنشاء وبناء المقاييس واللوحات والتحليلات عبر betterstack (dashboard builder). | عند الحاجة إلى إنشاء وبناء المقاييس واللوحات والتحليلات | Guide for building Better Stack dashboards. Load when asked to create a dashboard or add multiple charts in Better Stack. |
| **`dashboard-layout`** | إرشاد ومراجعة المقاييس واللوحات والتحليلات وتخطيط الصفحات والتنسيق عبر betterstack (dashboard layout). | عند الحاجة إلى إرشاد ومراجعة المقاييس واللوحات والتحليلات وتخطيط الصفحات والتنسيق | Definitive guide for Better Stack dashboard layout — grid system, layout rules, row templates, planning process, coordinate math, section ma... |
| **`errors-query`** | بحث واستخراج الاستعلامات وSQL عبر betterstack (errors query). | عند الحاجة إلى بحث واستخراج الاستعلامات وSQL | Load BEFORE querying Better Stack exception or error-pattern data with SQL - exception counts, trends, first/last occurrence, affected users... |
| **`grafana-import`** | تحويل ومعالجة المقاييس واللوحات والتحليلات عبر betterstack (grafana import). | عند الحاجة إلى تحويل ومعالجة المقاييس واللوحات والتحليلات | Import Grafana dashboards from grafana.com templates. Translates PromQL to ClickHouse. Load when user asks to import, convert, or recreate a... |
| **`health-check`** | فحص وتدقيق قواعد البيانات عبر betterstack (health check). | عند الحاجة إلى فحص وتدقيق قواعد البيانات | Quick health assessment of servers or services (databases, webservers) from their Better Stack telemetry. Checks metrics, logs, dependencies... |
| **`investigate-incident`** | تشخيص وحل مشكلات الحوادث والاستجابة للأعطال عبر betterstack (investigate incident). | عند الحاجة إلى تشخيص وحل مشكلات الحوادث والاستجابة للأعطال | Investigate a Better Stack incident, alert or outage report end to end. Find the incident, check who is on call, drill into the metrics, log... |
| **`logs-query`** | بحث واستخراج الاستعلامات وSQL والسجلات Logs عبر betterstack (logs query). | عند الحاجة إلى بحث واستخراج الاستعلامات وSQL والسجلات Logs | MUST load BEFORE writing any Better Stack logs or web-events SQL query. Contains required syntax for raw-event queries - without this, queri... |
| **`map-hierarchy-charts`** | نشر وإطلاق المقاييس واللوحات والتحليلات والخرائط والمواقع عبر betterstack (map hierarchy charts). | عند الحاجة إلى نشر وإطلاق المقاييس واللوحات والتحليلات والخرائط والمواقع | Query shapes and settings for Better Stack map_chart (geographic map) and hierarchy_chart (host map hexagons). MUST load before creating eit... |
| **`metrics-query`** | بحث واستخراج الاستعلامات وSQL والمقاييس واللوحات والتحليلات عبر betterstack (metrics query). | عند الحاجة إلى بحث واستخراج الاستعلامات وSQL والمقاييس واللوحات والتحليلات | MUST load BEFORE writing any Better Stack metrics SQL query. Better Stack's pre-aggregated metrics dialect (Merge functions, template variab... |
| **`spans-query`** | بحث واستخراج الاستعلامات وSQL والتتبع والأداء Tracing عبر betterstack (spans query). | عند الحاجة إلى بحث واستخراج الاستعلامات وSQL والتتبع والأداء Tracing | MUST load BEFORE writing any Better Stack spans/traces SQL query. Contains required syntax for span queries - without this, queries will fai... |
| **`uptime-monitors`** | تحليل ومراقبة التنبيهات والمراقبة عبر betterstack (uptime monitors). | عند الحاجة إلى تحليل ومراقبة التنبيهات والمراقبة | Reference for Better Stack Uptime monitors and escalation policies — monitor types, valid configuration values, how escalation policies work... |

## أمر جاهز للاستعانة بهذه الإضافة

```text
أريد الاستعانة بمهارات إضافة betterstack (مراقبة التوافر والسجلات والإنذارات Better Stack) ضمن قسم المراقبة وتتبع الأخطاء وإدارة الحوادث لمساعدتي في: [اكتب وصف مهمتك هنا]
```
