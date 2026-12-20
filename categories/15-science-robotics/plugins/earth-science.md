# 📦 `earth-science`

- **التصنيف:** 🔬 [العلوم والأبحاث الحيوية والروبوتات والتعليم](../README.md) (`Science, Biotech, Robotics & EdTech`)
- **عدد المهارات:** 9
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`aef-embedding-projector`** | 📦 إضافة | Projects 64-dimensional AlphaEarth Foundations satellite embeddings into 2D and 3D spaces for visualization and separability analysis. Use when analyzing tabular embeddings extracted from aef-vector-sampler or evaluating class or target separability via linear probes and PCA/UMAP/t-SNE. Don't use for extracting embeddings from Earth Engine or rendering spatial false-color RGB web maps. |
| **`aef-false-color-visualizer`** | 📦 إضافة | Renders AlphaEarth Foundations satellite embeddings as interactive false-color RGB map layers and Earth Engine layer manifests (.json) for the visualization sidecar. Use when the user wants to visually explore or map embeddings over an area of interest (AOI) or coordinates, track change over time (such as deforestation or vegetation shifts), or generate a layer manifest (.json). Don't use for extracting tabular embedding values to CSV, plotting 3D scatter manifolds or training probes, or searching for similar locations. |
| **`aef-supervised-inference`** | 📦 إضافة | Use when the user wants to train a supervised classifier or regressor (Random Forest, Gradient Tree Boost, kNN, or centroid) on labeled AlphaEarth Foundations (AEF) satellite embeddings in Earth Engine, evaluate validation accuracy, and map continuous or categorical predictions and confidence (e.g. land cover, crop type, species, biomass, tree cover, or evapotranspiration). Don't use for unsupervised false-color RGB maps or 2D/3D embedding scatter plots. |
| **`aef-vector-sampler`** | 📦 إضافة | Extracts 64-dimensional AlphaEarth Foundations (AEF) satellite embedding vectors for point and polygon locations using Google Earth Engine. Use when sampling points, inline coordinates, or computing L2-normalized mean embeddings over polygons from local GIS/tabular files or inline geometries. Don't use for interactive false-color RGB maps, 2D/3D PCA/UMAP scatter manifolds or linear probes, or raw optical imagery (Sentinel-2, Landsat). |
| **`alphaearth-viewer`** | 📦 إضافة | Displays geospatial data, Earth Engine tile layers, supervised inference maps, and 2D/3D AlphaEarth Foundations (AEF) embedding projections in an interactive Leaflet + Google Maps and scatter sidecar. Use when the user wants to visualize satellite imagery, AEF false-color or temporal-change manifests, supervised classification or regression rasters, or 2D/3D embedding scatter projections. Don't use for computing tile or projection manifests (use aef-false-color-visualizer, aef-supervised-inference, or aef-embedding-projector) or extracting embedding vectors (use aef-vector-sampler). |
| **`credentials`** | 📦 إضافة | Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol. |
| **`ee-install-and-authenticate`** | 📦 إضافة | Guides Google Earth Engine (EE) authentication, Cloud Project configuration, and ee.Initialize() setup. Use when setting up Earth Engine credentials, configuring a quota project, or diagnosing and resolving credential and project errors such as DefaultCredentialsError, RefreshError, missing quota project, expired tokens, disabled APIs, or unregistered accounts. Don't use for authenticating non-Earth-Engine Google Cloud Storage datasets such as WeatherNext, or as the standalone skill for embedding extraction, map rendering, or supervised modeling (use the corresponding AEF skill, which delegates EE auth setup here). |
| **`uv`** | 📦 إضافة | Checks whether the uv Python package manager is installed and installs it if missing. Ensures uv is on PATH. Use when another skill requires uv as a prerequisite. |
| **`workflow-skill-creator`** | 📦 إضافة | Distills a completed user workflow or interaction into a reusable agent skill. Use when the user asks to turn their workflow, interaction, or multi-step process into a skill, or when they say "make this a skill", "create a skill from what we just did", "package this workflow" or similar. Do not use for creating skills from scratch without an existing workflow (use a generic skill-creator for that). |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة earth-science ضمن تصنيف العلوم والأبحاث الحيوية والروبوتات والتعليم لمساعدتي في: [اكتب وصف مهمتك هنا]
```
