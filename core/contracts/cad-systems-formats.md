# CAD Systems & Interchange Format Matrix

Consult **only** when importing, exporting, or switching between CAD systems. Never assume parametric history or PMI survives neutral conversion.

## Native CAD Systems

| System | Native Formats | Notable Imports | Key Exports | Automation / MCP Status |
| :--- | :--- | :--- | :--- | :--- |
| **SolidCraft** *(primary reference)* | `.sc` (versioned design file) | `.sc`, `STEP AP242`, `IGES 5.3`, FreeCAD `.FCStd`, Rhino `.3dm`, KiCad PCB, `STL`, `3MF`, `OBJ`, `glTF` | `.sc`, `STEP AP242`, `IGES`, `3MF` (color, `lay_on_print_faces`), `STL`, `OBJ`, `glTF`, `DXF`, `PDF`/`SVG`/`PNG` (drawings), `URDF`/`OpenUSD`, SprutCAM `OSD` | Built-in `solidcraft-cli mcp` (stdio/bridged/headless/HTTP) |
| **FreeCAD** *(v1.0/1.1+)* | `.FCStd`, `.FCBak`, `.FCMacro`/Python, `.FCMat` | `STEP`, `IGES`, `BREP`, `DXF`, `SVG`, `STL`, `3MF`, `OBJ`, `PLY`, `glTF` | `STEP`, `IGES`, `BREP`, `DXF`, `SVG`, `PDF` (TechDraw), `STL`, `3MF`, `OBJ`, `PLY`, `glTF` | `neka-nat/freecad-mcp` + headless Python/CalculiX FEM |
| **Siemens NX** | `.prt` (Parasolid-based) | `STEP`, `IGES`, `Parasolid .x_t/.x_b`, `JT`, `ACIS .sat`, `DXF`/`DWG` | `STEP AP242`, `Parasolid .x_t/.x_b`, `JT`, `IGES`, `3MF`, `STL`, `DXF`/`DWG`, `PDF` | NX Open API / Teamcenter context (no universal OSS MCP) |
| **SolidWorks** | `.sldprt`, `.sldasm`, `.slddrw` | `STEP`, `IGES`, `Parasolid .x_t/.x_b`, `ACIS .sat`, `DXF`/`DWG`, `3MF`/`STL` | `STEP AP242`, `Parasolid .x_t/.x_b`, `IGES`, `eDrawings`, `3MF`, `STL`, `DXF`/`DWG`, `PDF` | COM/API add-ins (Windows); prefer `STEP AP242` interchange |
| **PTC Creo** | `.prt.<rev>`, `.asm.<rev>`, `.drw.<rev>`, `.neu` | `STEP`, `IGES`, `Parasolid`, `ACIS`, `DXF` | `STEP AP242`, `IGES`, `Parasolid`, `3MF`, `STL`, `DXF`, `PDF` | Creo Parametric API / J-Link |
| **CATIA V5 / 3DEXPERIENCE** | `.CATPart`, `.CATProduct`, `.CATDrawing`, `.3dxml` | `STEP`, `IGES`, `3dxml`, `DXF` | `STEP AP242`, `IGES`, `3dxml`, `STL`, `3MF`, `PDF` | Automation API / CAA |
| **Autodesk Fusion 360** | `.f3d` (single), `.f3z` (assembly archive) | `STEP`, `IGES`, `ACIS .sat`, `Parasolid`, `DXF`, `SVG`, `STL`, `3MF`, `OBJ` | `STEP`, `IGES`, `ACIS .sat`, `STL`, `3MF`, `OBJ`, `DXF`, `PDF` | Official local MCP (`127.0.0.1:27182/mcp`; build ≥ `2703.1.20`!) |
| **Autodesk Inventor** | `.ipt`, `.iam`, `.idw`, `.dwg` | `STEP`, `IGES`, `ACIS .sat`, `Parasolid`, `DWG`/`DXF` | `STEP AP242`, `IGES`, `ACIS`, `STL`, `3MF`, `DXF`/`DWG`, `PDF` | COM/iLogic API (Windows) |
| **PTC Onshape** | Cloud workspace (REST/FeatureScript) | `STEP`, `Parasolid`, `ACIS`, `IGES`, `SolidWorks`, `CATIA`, `Creo`, `DXF`, `3MF`, `STL` | `STEP AP242`, `Parasolid`, `ACIS`, `IGES`, `glTF`, `3MF`, `STL`, `DXF`, `PDF` | REST / Early-Access MCP (mind API rate quotas) |
| **Code-CAD (`build123d` / `CadQuery`)** | `.py` source (OpenCascade/OCP) | `STEP`, `BREP`, `IGES`, `STL` | `STEP`, `BREP`, `IGES`, `STL`, `3MF`, `SVG`/`DXF` | Direct Python execution + CI regression oracle |

## Interchange Format Loss Matrix

| Format | Exact B-Rep | Feature Tree / History | Parametric Vars | PMI / GD&T | Assembly Structure | Colors / Materials | Primary Use |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Native (`.sc`, `.FCStd`, `.prt`, …)** | Yes | Yes | Yes | System-dep. | Yes | Yes | Authoring & editing source |
| **STEP AP242** | Yes | No | No | Yes *(if exported & supported)* | Yes | Colors (partial mats) | **Primary neutral interchange, CNC, CAE** |
| **STEP AP214** | Yes | No | No | No | Yes | Colors | Legacy B-Rep interchange |
| **STEP AP203** | Yes | No | No | No | Basic | No | Legacy geometry-only |
| **Parasolid (`.x_t`/`.x_b`)** | Yes | No | No | No | Partial | Partial | NX / SolidWorks / Onshape kernel exchange |
| **ACIS (`.sat`)** | Yes | No | No | No | No | No | Legacy Autodesk / kernel exchange |
| **IGES (`.igs`)** | Surfaces/solids | No | No | No | Limited | No | Legacy surface fallback only |
| **JT (`.jt`)** | Optional XT | No | No | Yes | Yes | Yes | Lightweight automotive/enterprise review |
| **3MF (`.3mf`)** | Mesh only | No | No | No | Multi-body | Yes (multi-mat/color) | **Primary 3D-printing format** (preserves units!) |
| **STL (`.stl`)** | Mesh only | No | No | No | Flat | No | Universal mesh fallback (**unitless! Always verify mm!**) |
| **OBJ / glTF / GLB** | Mesh only | No | No | No | Scene tree (glTF) | Textures / PBR | Visualization, web review |
| **DXF / DWG** | 2D only | No | No | Text only | Layers | Layer colors | Laser/waterjet/plasma, sheet metal flat pattern |
| **PDF / SVG / PNG** | 2D view | No | No | Visual only | View only | Visual only | Manufacturing drawing / release review |
| **URDF / OpenUSD** | Mesh/refs | No | No | No | Kinematics/joints | Visual | Robotics simulation |

## Mandatory Import/Export Sanity Check

After **every** import or export, verify:
1. Bounding box (`mm` vs `m` vs `inch` — watch 1000× and 25.4× errors!).
2. Orientation (`Z-up` vs `Y-up`).
3. Body count & closed-solid status (no unintended surface shells).
4. Record chordal/angular deflection used when tessellating `3MF`/`STL`.
