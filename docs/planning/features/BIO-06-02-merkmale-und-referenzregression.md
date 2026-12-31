---
id: BIO-06-02
title: "Merkmale und Referenzregression"
epic: BIO-06
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-06-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-06-02 Merkmale und Referenzregression

Epic [BIO-06](../epics/BIO-06-werkstoffserien-und-uebertragbarkeit.md) Werkstoffserien und Übertragbarkeit

## Ziel

Mechanische Kennwerte sind fachlich korrekt begrenzt.

## Umfang

- Robuste lineare Regression auf vorab definiertem Bereich
- Steigung, Maximum und Flächenintegral mit Trapezregel
- Technische Spannung und Dehnung beim Zugversuch

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ein Elastizitätsmodul wird nur im elastischen Bereich mit belastbarer Dehnungsmessung ausgewiesen
- [ ] Belastungsarten bleiben getrennt
- [ ] Achsenmaßstab und Residuen sind geprüft

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `stress_requires_geometry`
- `loading_modes_are_separated`

## Erwartete Artefakte

- `protocols/`

## Abhängig von

[BIO-06-01](BIO-06-01-parser-fuer-pruefserien-von-buchenfurnier.md)

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
