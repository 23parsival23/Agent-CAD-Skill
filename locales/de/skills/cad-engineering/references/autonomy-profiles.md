# Autonomie- & Tiefenprofile sowie Circuit Breaker
- **`autonomous`:** Lücken konservativ als `ASSUMPTION` dokumentieren, durchgängig in `work/` arbeiten; Pflicht-Endprüfung (Gate 4) läuft immer! Vor Löschen oder Überschreiben von `release/` fragen.
- **`balanced` *(Default)*:** Kurze Rückfrage nur bei kritischen Lücken, dann autonom bis zum Review-Paket; Freigabe vor `work/` → `release/`.
- **`strict`:** Explizite Freigabe an jedem Gate und vor Schreib-/Exportaktionen.
- **`depth_profile: standard` *(Default)* vs. `extended`:** FEM/CFD, `ISO 21920`/`2553`, CTQ/SPC, Familienteile, Korrosionsklassen, CE/FMEA/`EN 10204`.
- **Circuit Breaker:** Stopp nach 2–3 identischen Fehlern oder bei physikalischem Widerspruch.
