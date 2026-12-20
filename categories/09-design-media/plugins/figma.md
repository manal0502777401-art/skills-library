# 📦 `figma` — تصميم الواجهات وتحويل التصاميم للكود Figma

- **القسم:** 🎨 [التصميم والوسائط والفيديو والـ 3D](../README.md) (`Design, UI/UX, Video & 3D/CAD`)
- **عدد المهارات:** 18 | **الحالة:** 📦 كتالوج
- **فتح في الداش بورد:** [عرض مهارات `figma` في لوحة التحكم](https://manal0502777401-art.github.io/skills-library/#plugin=figma)

[← العودة للقسم](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات وشرح وظيفة كل مهارة قبل الاستعمال

| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | الوصف الأصلي |
| :--- | :--- | :--- | :--- |
| **`figma-3d-transforms`** | إعداد وتخصيص النماذج ثلاثية الأبعاد والتصميم وأنظمة الواجهات عبر figma (3d transforms). | عند الحاجة إلى إعداد وتخصيص النماذج ثلاثية الأبعاد والتصميم وأنظمة الواجهات | Add or edit 3D transforms — depth, perspective, z-axis rotation, tilt, isometric, and parallax looks that flat 2D rotation cannot express. U... |
| **`figma-code-connect`** | أتمتة وربط التصميم وأنظمة الواجهات عبر figma (code connect). | عند الحاجة إلى أتمتة وربط التصميم وأنظمة الواجهات | Creates and maintains Figma Code Connect template files that map Figma components to code snippets. Use when the user mentions Code Connect,... |
| **`figma-code-workflows`** | نشر وإطلاق خطوط المعالجة وسير العمل والتصميم وأنظمة الواجهات عبر figma (code workflows). | عند الحاجة إلى نشر وإطلاق خطوط المعالجة وسير العمل والتصميم وأنظمة الواجهات | Use this skill to bring an existing local project, HTML file, or GitHub repo into Figma as code, or to pull GitHub updates into linked Figma... |
| **`figma-create-new-file`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (create new file). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | Always use this skill when the user wants to create a new Figma Design, FigJam, or Slides file. You MUST invoke this skill BEFORE every `cre... |
| **`figma-design-to-code`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (design to code). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE calling the `get_design_context` Figma MCP tool. You MUST trigger this skill ... |
| **`figma-generate-design`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (generate design). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | Use this skill alongside figma-use when the task involves translating an application page, view, or multi-section layout into Figma. Trigger... |
| **`figma-generate-diagram`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (generate diagram). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | MANDATORY prerequisite — load this skill BEFORE every `generate_diagram` tool call. NEVER call `generate_diagram` directly without loading t... |
| **`figma-generate-library`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (generate library). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | Build or update a professional-grade design system in Figma from a codebase. Use when the user wants to create variables/tokens, build compo... |
| **`figma-generative-plugins`** | تشخيص وحل مشكلات التصميم وأنظمة الواجهات عبر figma (generative plugins). | عند الحاجة إلى تشخيص وحل مشكلات التصميم وأنظمة الواجهات | **MANDATORY prerequisite** — load this skill before calling `create_generative_plugin` or `update_generative_plugin`. Use when the user asks... |
| **`figma-implement-motion`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (implement motion). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | Translates Figma motion and animations into production-ready application code. Use when implementing animation/motion from a Figma design — ... |
| **`figma-shaders`** | تشخيص وحل مشكلات التصميم وأنظمة الواجهات عبر figma (shaders). | عند الحاجة إلى تشخيص وحل مشكلات التصميم وأنظمة الواجهات | **MANDATORY prerequisite** — load this skill before calling `create_shader` or `update_shader`. Use when the user asks to create, author, ch... |
| **`figma-spec`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (spec). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | This skill is required to create, read, edit, review, or comment on Figma specs. You must read it when working on a PRD, brief, RFC or any k... |
| **`figma-swiftui`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر figma (swiftui). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | SwiftUI ↔ Figma translation. Use whenever the user mentions Swift, SwiftUI, iOS, iPhone, or iPad — in EITHER direction — translating a Figma... |
| **`figma-use`** | فحص وتدقيق التصميم وأنظمة الواجهات عبر figma (use). | عند الحاجة إلى فحص وتدقيق التصميم وأنظمة الواجهات | **MANDATORY prerequisite** — you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call `use_figma` directly without loading ... |
| **`figma-use-figjam`** | تشغيل وإدارة التصميم وأنظمة الواجهات عبر figma (use figjam). | عند الحاجة إلى تشغيل وإدارة التصميم وأنظمة الواجهات | This skill helps agents use Figma's use_figma MCP tool in the FigJam context. Can be used alongside figma-use which has foundational context... |
| **`figma-use-motion`** | تشغيل وإدارة التصميم وأنظمة الواجهات عبر figma (use motion). | عند الحاجة إلى تشغيل وإدارة التصميم وأنظمة الواجهات | Motion / animation context for the `use_figma` MCP tool — animating Figma nodes via manual keyframes, animation styles, easing, and timeline... |
| **`figma-use-slides`** | تشغيل وإدارة التصميم وأنظمة الواجهات والعروض التقديمية عبر figma (use slides). | عند الحاجة إلى تشغيل وإدارة التصميم وأنظمة الواجهات والعروض التقديمية | This skill helps agents use Figma's use_figma MCP tool in the Slides context. Can be used alongside figma-use which has foundational context... |
| **`figma-weave-workflows`** | أتمتة وربط خطوط المعالجة وسير العمل والتصميم وأنظمة الواجهات عبر figma (weave workflows). | عند الحاجة إلى أتمتة وربط خطوط المعالجة وسير العمل والتصميم وأنظمة الواجهات | Use BEFORE building, editing or wiring up a Figma Weave workflow graph or AI pipeline with the weave_* MCP tools. Carries the DAG, handle-ty... |

## أمر جاهز للاستعانة بهذه الإضافة

```text
أريد الاستعانة بمهارات إضافة figma (تصميم الواجهات وتحويل التصاميم للكود Figma) ضمن قسم التصميم والوسائط والفيديو والـ 3D لمساعدتي في: [اكتب وصف مهمتك هنا]
```
