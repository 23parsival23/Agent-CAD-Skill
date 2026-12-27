# Optional Simulation & B-Rep Profile (`Dockerfile.sim`)

The core `Agent-CAD-Skill` suite runs with **zero mandatory dependencies** (pure Python stdlib).  
When you need full OpenCascade (`OCP`) STEP B-Rep verification, `Gmsh` quadratic meshing, `CalculiX` (`ccx`) FEM, `CoolProp`, or `Bosch pyLife`, build this optional container:

```bash
docker build -f docker/Dockerfile.sim -t agent-cad-sim:0.2 .
docker run --rm -it -v "$PWD:/workspace" agent-cad-sim:0.2 bash
```

Inside the container, verify availability:

```bash
python3 core/scripts/verify/verify_brep_ocp.py --probe
python3 core/scripts/sim/gmsh_mesh.py --probe
python3 core/scripts/sim/run_calculix.py --probe
```
