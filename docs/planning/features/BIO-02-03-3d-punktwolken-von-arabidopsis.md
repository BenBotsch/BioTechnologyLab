---
id: BIO-02-03
title: "3D-Punktwolken von Arabidopsis"
epic: BIO-02
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-02-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-02-03 3D-Punktwolken von Arabidopsis

Epic [BIO-02](../epics/BIO-02-zeitverlaeufe-und-3d-punktwolken.md) Zeitverläufe und 3D-Punktwolken

## Ziel

Eine Machbarkeitsstudie prüft Messungen an wiederholten Punktwolken.

## Umfang

- Datensatz Arabidopsis 3D+T mit fünf Pflanzen
- Anzeige mit Open3D oder PCL im dokumentierten Koordinatensystem
- Bounding Box, Projektion und zusammenhängende Komponenten pro Zeitpunkt
- Messstabilität bei veränderter Punktdichte

## Nicht enthalten

Belastbare Aussagen über ganze Arten.

## Abnahme

- [ ] Je Durchlauf ist eine Pflanze zurückgehalten
- [ ] Einheit und Skalierung sind vor metrischen Größen geprüft
- [ ] 2D-Vergleiche verwenden nur tatsächlich gekoppelte Aufnahmen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `held_out_plant_is_isolated`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-02-01](BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
