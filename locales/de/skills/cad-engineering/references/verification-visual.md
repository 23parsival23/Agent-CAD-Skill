# Pflicht-Endprüfung & Visuelle Kontrolle (*Measure-then-Claim*)
1. **Numerik zuerst:** `verify_brep_ocp.py` (STEP) oder `check_mesh.py` (STL); Einheiten (`mm` vs `m`/`inch`) & Soll/Ist gegen `design-brief.yaml` prüfen.
2. **`±10-%`-Rebuild-Test:** Wo CLI vorhanden (`SolidCraft`/`build123d`), 1–3 Hauptparameter variieren.
3. **Multi-View & Schnitte:** Isometrie, Vorne, Oben, Rechts plus **Schnittansichten** durch Bohrungen, Sitze, Nuten, Kanäle; bei Bewegungen Endlagen prüfen.
4. **Übergabe:** `verification-report.md` und `release-review-package.md` (Annahmen/`UNVERIFIED` oben, DFM-Ampel, SHA-256-Manifest).
