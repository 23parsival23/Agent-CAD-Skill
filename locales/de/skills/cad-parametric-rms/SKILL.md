---
name: cad-parametric-rms
description: >-
  Erstellt robuste parametrische 3D-CAD-Modelle und Baugruppen per MCP/API nach
  der Resilient Modeling Strategy (RMS), TNP-Schutz, SolidCraft-Best-Practices
  sowie Mechatronik-Unterbaugruppen (Motoren, Kabelschlepp, Schläuche, Sensorik,
  Schutzverkleidungen, Gestelle).
---

# Parametrisches CAD (RMS) & Mechatronik-Baugruppen *(Deutsche Spiegelung — SSOT ist Englisch)*

*Suite: v0.4.2 · Zuletzt aktualisiert: 2026-12-27*

Token-Regel: **Öffne NUR die einzelne Referenzdatei für die aktuelle Aufgabe.** MCP-Befehle einmalig beim Start ermitteln.

## Ablauf

1. **Capability Discovery & Sicherheit:** `--allow-path` und `--param-check strict` (SolidCraft); Fusion-360-Build `≥ 2703.1.20` prüfen.
2. **Parameter & Soll-Checks zuerst:** Treibende Maße aus `parameters.json` anlegen und erwartete Prüfwerte (`bbox`, Volumen, Schlüsselmaße) *vor* dem Bauen festhalten.
3. **6-Gruppen-RMS-Baum:** `Ref` → `Construction` → `Core` → `Detail` *(nur an Ref/Core!)* → `Modify` → `Quarantine` *(Fasen/Verrundungen zuletzt, nie Eltern-Feature!)*.
4. **Atomares Batching & Rollback:** Riskante Booleans/Fillets in `batch`-Transaktionen kapseln.
5. **Pflicht-Endprüfung:** B-Rep-/Mesh-Check, `±10-%`-Rebuild-Test, Einheiten-/BBox-Check und Multi-View- + Schnittprüfung.

## On-Demand-Lookup

| Auslöser | Datei |
| :--- | :--- |
| RMS-6-Gruppen, VDI 2209, Master-Model, Reverse Engineering | [resilient-modeling-rms.md](./references/resilient-modeling-rms.md) |
| TNP-Prävention, Datum-Ebenen, DOF=0, chirurgische Edits | [tnp-prevention-hygiene.md](./references/tnp-prevention-hygiene.md) |
| SolidCraft MCP, `batch`-Rollback, `view.pick`, Pre-1.0-Grenzen | [solidcraft-patterns.md](./references/solidcraft-patterns.md) |
| Baugruppen, Gelenke, Kollisionsprüfung, Kinematik, BOM | [assemblies-kinematics.md](./references/assemblies-kinematics.md) |
| Motoren (IEC/NEMA/Servo/Stepper), Getriebe, Kupplungen, Zylinder | [design-motors-actuators.md](./references/design-motors-actuators.md) |
| Kabelschlepp (E-Kette), Leitungen, Schläuche & Biegeradien | [design-routing-dragchains-hoses.md](./references/design-routing-dragchains-hoses.md) |
| Sensorik, Schaltfahnen, Schutzhauben, Gasdruckfedern, Gestelle | [design-sensors-guards-frames.md](./references/design-sensors-guards-frames.md) |
