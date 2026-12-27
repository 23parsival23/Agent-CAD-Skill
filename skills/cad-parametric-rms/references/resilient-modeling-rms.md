# Resilient Modeling Strategy (RMS) & Top-Down CAD

Follow `VDI 2209:2009-03` and Gebhard's 6-group **Resilient Modeling Strategy** so parameter changes rebuild cleanly without breaking downstream features.

## Top-Down Skeleton (Master Model)

For multi-part assemblies, define a **master skeleton** first: main axes, datum planes, mounting hole patterns, envelope bounds, and motion limits. Restrict bottom-up authoring to standard/bought-in parts.

## Mandatory 6-Group Feature Order

1. **`Ref`:** Origin, datum planes, coordinate systems, master sketches, named parameters *(no solids)*.
2. **`Construction`:** 3D guide curves and helper surfaces *(no solids)*.
3. **`Core`:** Primary material-adding shapes (`extrude`, `revolve`, `sweep`, `loft`, `shell`) setting overall envelope and orientation.
4. **`Detail`:** Functional cutouts, holes, pockets, grooves, bosses, threads — **attach to `Ref` or `Core` only**, never chained between sibling `Detail` features.
5. **`Modify`:** Drafts, patterns, mirrors.
6. **`Quarantine`:** Fillets, chamfers, blends — always **last** in the timeline; **never** act as parents for later sketches or holes.

## Reverse Engineering (STL / STEP → Parametric)

1. Verify scale/units (`mm` sanity check!) and align to principal axes.
2. Measure functional interfaces (hole centers, diameters, wall thickness, mating planes).
3. Rebuild cleanly as an RMS parametric model with named parameters — avoid leaving raw mesh bodies in production designs unless intentionally hybrid.
4. Compare reconstructed solid volume & bounding box against the original scan/mesh and log deviations.
