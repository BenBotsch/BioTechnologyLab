---
id: BIO-01-02
title: "Datenzulassung und gruppierte Splits"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-02 Datenzulassung und gruppierte Splits

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Nur Daten mit geklärten Rechten werden verwendet und nach Pflanze aufgeteilt.

## Umfang

- PlantCV als Referenz, MIAPPE für Versuchsmetadaten, CVPPP als Segmentierungsdatensatz
- Splits nach Pflanze, Kamera und Art
- Anti-Corruption Layer für MIAPPE

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Datenzugang und Weitergabe sind vor jeder Aufnahme in ein Release dokumentiert
- [ ] Alle Zeitpunkte, Ausschnitte und Augmentierungen einer Pflanze liegen in derselben Partition
- [ ] Kein stiller Download vom historischen Link in der CI
- [ ] Gekoppelte Kamera- und Artenwechsel werden nur als kombinierter Wechsel behauptet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `plant_variants_stay_in_one_partition`

## Erwartete Artefakte

- `data/manifests/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
