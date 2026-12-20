# 📦 `sentry`

- **التصنيف:** 📈 [المراقبة وتتبع الأخطاء وإدارة الحوادث](../README.md) (`Observability, Monitoring & Incidents`)
- **عدد المهارات:** 8
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`sentry-create-alert`** | 📦 إضافة | Create Sentry alerts using the workflow engine API. Use when asked to create alerts, set up notifications, configure issue priority alerts, or build workflow automations. Supports email, Slack, PagerDuty, Discord, and other notification actions. |
| **`sentry-debug-issue`** | 📦 إضافة | Debug and fix a Sentry issue — find it (by link, ID, or search), pull full context (stack trace, breadcrumbs, trace, logs), optionally run Seer root-cause / autofix, apply the code fix, and resolve it via a `Fixes PROJECT-NAME-12A` commit/PR. Use when working a known error or hunting one down to fix. |
| **`sentry-fix-stack-traces`** | 📦 إضافة | Make Sentry stack traces readable — upload source maps for JavaScript/TypeScript, or debug files for native and mobile (dSYM, ProGuard/R8, NDK symbols, Dart obfuscation maps, .NET PDBs). Use when frames in Sentry show minified names, bundled paths, hex addresses, "unknown", or method names with no file/line, instead of your original source. |
| **`sentry-get-started`** | 📦 إضافة | Guided entry point for using Sentry through your agent. Orients you to your current setup and, for a new project, sets up Sentry end to end with sane defaults — provision a project, install the SDK (errors, tracing, and whatever it enables by default), and confirm real telemetry reaches Sentry. Routes other intents (adding more signals, fixing issues) to the right skill. |
| **`sentry-instrument`** | 📦 إضافة | Instrument an application with Sentry — detect the platform, install and initialize the SDK if needed, and wire up any signal — error monitoring, tracing/performance, logging, metrics, profiling, session replay, user feedback, cron check-ins, uptime monitors for the deployed app, and AI/LLM monitoring (agent runs, token cost, and conversations for OpenAI, Anthropic, Vercel AI, LangChain, Google GenAI, Pydantic AI, Laravel AI, Mastra, Eve, Flue, Pi Durable, the Cloudflare Agents SDK, and Workers AI). Use to add Sentry to a project or to capture more than errors. |
| **`sentry-otel-exporter-setup`** | 📦 إضافة | Configure the OpenTelemetry Collector with Sentry Exporter for multi-project routing and automatic project creation. Use when setting up OTel with Sentry, configuring collector pipelines for traces and logs, or routing telemetry from multiple services to Sentry projects. |
| **`sentry-setup-releases`** | 📦 إضافة | Set up Sentry releases and deploy tracking — tag events with a version and environment, create the release in CI with its commits, and wire up suspect commits and code mappings, so Sentry can show which release introduced an issue, which commit is responsible, and release health. Use when asked to set up releases, track deploys, see what changed, or when issues show an unknown release or no suspect commit. |
| **`sentry-snapshots-cocoa`** | 📦 إضافة | Full Sentry Snapshots setup for Apple/Cocoa projects. Use when asked to "setup SnapshotPreviews", "setup Apple snapshot testing", "upload Apple snapshots to Sentry", "setup Apple snapshot GitHub Actions", or "setup Apple selective snapshot testing". |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة sentry ضمن تصنيف المراقبة وتتبع الأخطاء وإدارة الحوادث لمساعدتي في: [اكتب وصف مهمتك هنا]
```
