# OpenFOAM / `foamlib`-Automatisierung
Dependency-aware Aufbau: Netz → `checkMesh` (`non-orth < 70°`, `skew < 4`) → `0/`-Randbedingungen & `y+` (`30–300` oder `≈ 1`) → reale Stoffwerte → Konvergenz & Massenbilanz `< 0,1 %`. Optional `preCICE` für CHT/FSI.
