# Resilient Modeling Strategy (RMS) & Top-Down-CAD
Nach `VDI 2209` und Gebhard-RMS: Master-Skelett für Baugruppen, Feature-Baum strikt in 6 Gruppen:
`Ref` → `Construction` → `Core` → `Detail` *(nur an Ref/Core!)* → `Modify` → `Quarantine` *(Fasen/Fillets zuletzt, nie Eltern-Feature!)*.
Reverse Engineering (STL/STEP): Einheiten prüfen, Schnittstellen messen, parametrisch neu aufbauen und Volumen/BBox abgleichen.
