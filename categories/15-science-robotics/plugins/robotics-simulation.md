# 📦 `robotics-simulation` — محاكاة الروبوتات وبيئات التشغيل الافتراضية

- **القسم:** 🔬 [العلوم والأبحاث الحيوية والروبوتات والتعليم](../README.md) (`Science, Biotech, Robotics & EdTech`)
- **عدد المهارات:** 17 | **الحالة:** 📦 كتالوج
- **فتح في الداش بورد:** [عرض مهارات `robotics-simulation` في لوحة التحكم](https://manal0502777401-art.github.io/skills-library/#plugin=robotics-simulation)

[← العودة للقسم](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات وشرح وظيفة كل مهارة قبل الاستعمال

| المهارة | الوظيفة المختصرة بالعربية | متى تستعملها؟ | الوصف الأصلي |
| :--- | :--- | :--- | :--- |
| **`blender-creation`** | إنشاء وبناء النماذج ثلاثية الأبعاد عبر robotics-simulation (blender creation). | عند الحاجة إلى إنشاء وبناء النماذج ثلاثية الأبعاد | Creates physically calibrated, articulated, PBR-textured 3D MuJoCo assets (MJCF model.xml, .mjz, mjSpec) from scratch using headless Blender... |
| **`mujoco-accelerated`** | فحص وتدقيق المحاكاة والنمذجة عبر robotics-simulation (mujoco accelerated). | عند الحاجة إلى فحص وتدقيق المحاكاة والنمذجة | MuJoCo GPU and TPU batch simulation with MJX (mujoco.mjx in JAX) and MJWarp (mujoco_warp in CUDA): parallel rollouts (jax.vmap), trajectory ... |
| **`mujoco-audit`** | فحص وتدقيق النماذج ثلاثية الأبعاد عبر robotics-simulation (mujoco audit). | عند الحاجة إلى فحص وتدقيق النماذج ثلاثية الأبعاد | Audits, validates, and remediates MuJoCo 3D assets (MJCF model.xml, .mjz archives, or mjSpec models) using the 7-point static/PBR/mesh hygie... |
| **`mujoco-gui`** | إنشاء وبناء التصميم وأنظمة الواجهات عبر robotics-simulation (mujoco gui). | عند الحاجة إلى إنشاء وبناء التصميم وأنظمة الواجهات | Dear ImGui and ImPlot user interface design for MuJoCo Studio and MuJoCo viewer plugins (C++ ux/ components and Python ViewerPlugin build_gu... |
| **`mujoco-parity`** | إعداد وتخصيص المحاكاة والنمذجة عبر robotics-simulation (mujoco parity). | عند الحاجة إلى إعداد وتخصيص المحاكاة والنمذجة | Cross-engine physics parity comparison between MuJoCo (CPU, float64) and accelerated backends (MJWarp CUDA, MJX JAX, float32): stage-by-stag... |
| **`mujoco-playground`** | تشغيل وإدارة الروبوتات والتحكم عبر robotics-simulation (mujoco playground). | عند الحاجة إلى تشغيل وإدارة الروبوتات والتحكم | Runs and zero-shot transfers robot controllers across MuJoCo Playground sim and physical SO-101 or I2RT YAM DeviceLayers (plus sim G1 and Tr... |
| **`mujoco-playground-rl`** | تشغيل وإدارة المهام وقوائم العمل عبر robotics-simulation (mujoco playground rl). | عند الحاجة إلى تشغيل وإدارة المهام وقوائم العمل | Authors, inspects in Studio, audits, trains, monitors in TensorBoard, and deploys GPU-accelerated locomotion, dexterous, and vision RL tasks... |
| **`mujoco-python`** | تحويل ومعالجة المحاكاة والنمذجة عبر robotics-simulation (mujoco python). | عند الحاجة إلى تحويل ومعالجة المحاكاة والنمذجة | MuJoCo Python (`import mujoco`) simulation lifecycle (MjSpec, MjModel, MjData), stepping (mj_step, mj_step1, mj_step2, mj_forward), named ac... |
| **`mujoco-rendering`** | أتمتة وربط الصور والرسوميات عبر robotics-simulation (mujoco rendering). | عند الحاجة إلى أتمتة وربط الصور والرسوميات | MuJoCo offscreen image rendering using mujoco.Renderer in Python and the MuJoCo C/C++ rendering pipeline (mjrContext, mjvScene, mjr_render, ... |
| **`mujoco-showcase-shot`** | تشغيل وإدارة الفيديو عبر robotics-simulation (mujoco showcase shot). | عند الحاجة إلى تشغيل وإدارة الفيديو | Renders a studio-lit 360-degree turntable showcase video (.mp4) and keyframe sheet for a MuJoCo asset (MJCF model.xml, .mjz, or mjSpec/MjMod... |
| **`mujoco-spec-editing`** | تشغيل وإدارة «mujoco spec editing» ضمن محاكاة الروبوتات وبيئات التشغيل الافتراضية. | عند العمل على mujoco spec editing في robotics-simulation | MuJoCo procedural model authoring, editing, and tuning with MjSpec (`mujoco.MjSpec` in Python and `mjSpec` in C++): bodies, geoms, joints, s... |
| **`mujoco-studio`** | أتمتة وربط «mujoco studio» ضمن محاكاة الروبوتات وبيئات التشغيل الافتراضية. | عند العمل على mujoco studio في robotics-simulation | Builds and launches interactive MuJoCo Studio viewers and plugins in Python and C++, covering decoupled sim/viewer threads, Snapshot and Eve... |
| **`mujoco-studio-sidecar`** | فحص وتدقيق المحاكاة والنمذجة عبر robotics-simulation (mujoco studio sidecar). | عند الحاجة إلى فحص وتدقيق المحاكاة والنمذجة | Runs the MuJoCo Studio Web sidecar (studiod daemon) to stream a live, hot-reloading MuJoCo simulation into the Antigravity aux pane. Use onl... |
| **`sim2real-gauntlet`** | تشغيل وإدارة الروبوتات والتحكم عبر robotics-simulation (sim2real gauntlet). | عند الحاجة إلى تشغيل وإدارة الروبوتات والتحكم | Verifies a robot manipulation controller in MuJoCo simulation (robosim_gauntlet) across perturbation tiers T0-T4 with .mcap logging, physica... |
| **`sim2real-iteration`** | تشغيل وإدارة الروبوتات والتحكم عبر robotics-simulation (sim2real iteration). | عند الحاجة إلى تشغيل وإدارة الروبوتات والتحكم | Guides disciplined MuJoCo robotics sim-to-real controller iteration using robosim_gauntlet verification, preflight scene/goal audits, determ... |
| **`sysid-excitation`** | تشغيل وإدارة واجهات البرمجة API عبر robotics-simulation (sysid excitation). | عند الحاجة إلى تشغيل وإدارة واجهات البرمجة API | Generates safe rest-to-rest SysID excitation, records telemetry, and fits MuJoCo dynamics with mujoco.sysid (FR3 Duo, Trossen WXAI, YAM / YA... |
| **`task-studio`** | فحص وتدقيق المهام وقوائم العمل عبر robotics-simulation (task studio). | عند الحاجة إلى فحص وتدقيق المهام وقوائم العمل | Author, verify, and inspect declarative MuJoCo tasks in MuJoCo Studio using composable plugins (TaskStudioSimPlugin, TaskStudioViewerPlugin)... |

## أمر جاهز للاستعانة بهذه الإضافة

```text
أريد الاستعانة بمهارات إضافة robotics-simulation (محاكاة الروبوتات وبيئات التشغيل الافتراضية) ضمن قسم العلوم والأبحاث الحيوية والروبوتات والتعليم لمساعدتي في: [اكتب وصف مهمتك هنا]
```
