# VDI 2221 / VDI-VDE 2206 Gate-Ablauf
Prozesstiefe nach Kontextfaktoren (`VDI 2221:2019 Bl. 2`) und V-Modell (`VDI/VDE 2206:2021`). SGE-Arten: Übernahmevariation (ÜV), Ausprägungsvariation (AV), Prinzipvariation (PV).
- **Gate 0:** `design-brief.yaml`, `cad-profile.yaml`, `CAD_STATE.md`.
- **Gate 1:** Funktionsstruktur, 2–3 Konzepte (`VDI 2225`), Kurz-DFMEA (`AP Hoch` bei `B = 9–10` sperrt).
- **Gate 2:** Werkstoffkarte, deterministische Rechnung, `parameters.json` (Sperre bei Auslastung `> 1,0`).
- **Gate 3:** RMS-Modell, B-Rep-/Mesh-Check, `±10-%`-Rebuild, DFM-Ampel, Multi-View-Renders.
- **Gate 4 (Pflicht):** `verification-report.md`, Soll/Ist-Tabelle, GPS-Check, `release-review-package.md`, SHA-256-Manifest.
`CAD_STATE.md` bleibt kompakt (`≤ 60 Zeilen`).
