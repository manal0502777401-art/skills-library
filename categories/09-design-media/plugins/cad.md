# 📦 `cad`

- **التصنيف:** 🎨 [التصميم والوسائط والفيديو والـ 3D](../README.md) (`Design, UI/UX, Video & 3D/CAD`)
- **عدد المهارات:** 8
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`cad-ecad`** | 📦 إضافة | Commercial desktop PCB layout, schematics, ECAD-MCAD co-design, DRC/DFM, fabrication exports (STEP, Gerber, ODB++, IPC-2581, BOM), and desktop analog SPICE. Don't use when open-source PCB or SPICE tools are explicitly requested. |
| **`cad-mcad`** | 📦 إضافة | Commercial desktop and cloud mechanical 3D CAD: parametric parts, assemblies, drawings, sheet metal, CAM, FEA, and PDM workflows. Use for native MCAD files, live desktop sessions, or cloud CAD documents; don't use when open-source CAD is explicitly requested. |
| **`cad-simulation`** | 📦 إضافة | Enterprise CAE (FEA, CFD, thermal, multiphysics), EM/SI/PI/RF simulation, Touchstone S-parameter/TDR analysis (.s1p/.s2p/.s4p/.s8p), datacenter BIM, and industrial design. Don't use when open-source FEA/SPICE is requested. |
| **`gemcad-cots`** | 📦 إضافة | Sources COTS 3D STEP/STL models, KiCad footprints, mating specs, and datasheets from built-in maker_cots (servos, motors, bearings, sensors), ISO/DIN/JEDEC fasteners, local KiCad/FreeCAD libraries, official distributor APIs/links, and local STEP/PDF ingest. Don't use for custom CAD modeling. |
| **`gemcad-integrations`** | 📦 إضافة | Configures and queries external CAD, PLM, BOM, distributor, and SCM REST/GraphQL connectors (`gemcad_service_connectors`) and manages API keys/tokens in the local OS keychain (`gemcad_manage_secrets`). Don't use for local desktop CAD sessions or zero-key COTS lookups (use `gemcad-cots`). |
| **`gemcad-opensource`** | 📦 إضافة | Open-source CAD, 3D printing, PCB, FEA, SPICE, physics, and 3D rendering (Build123d, CadQuery, FreeCAD, OpenSCAD, KiCad, CalculiX/Gmsh, Ngspice, MuJoCo, Blender Cycles/EEVEE/bpy/blender-mcp, maker_cots; .FCStd, .scad, .kicad_pcb, .cir, .inp, .blend, .fbx, .usd). Use when open-source tools are requested or no Pro suite is available; don't silently replace Pro CAD/ECAD. |
| **`gemcad-plm`** | 📦 إضافة | Read-only, vault-safe enterprise PLM queries: part/CAD document search, multi-level BOM, where-used, AML/AVL sourcing, ECO status, and neutral STEP/PDF/PVZ downloads. Don't use for vault writes or local CAD edits. |
| **`gemcad-spice-power`** | 📦 إضافة | Analog SPICE verification (`ngspice_run_simulation`), Buck/Boost/Buck-Boost/LDO power-stage sizing (`gemcad_power_and_spice_calc`), schematic-to-SPICE transcription, and KiCad electrical review (rails, decoupling, ESD/TVS, I2C, ERC/DRC). Don't use for commercial desktop PCB layout. |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة cad ضمن تصنيف التصميم والوسائط والفيديو والـ 3D لمساعدتي في: [اكتب وصف مهمتك هنا]
```
