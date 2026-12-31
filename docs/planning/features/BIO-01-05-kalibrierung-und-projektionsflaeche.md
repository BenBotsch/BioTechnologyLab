---
id: BIO-01-05
title: "Kalibrierung und Projektionsfläche"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-05 Kalibrierung und Projektionsfläche

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Physikalische Größen erscheinen nur mit gültigem Maßstab.

## Umfang

- Fläche bei kalibrierter orthogonaler Projektion
- Ebenenkalibrierung oder Referenzobjekt bei Perspektive

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ohne Maßstab werden nur Pixelwerte ausgegeben
- [ ] Projektionsfläche wird weder als Blattoberfläche noch als Biomasse bezeichnet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `invalid_pixel_scale`
- `missing_calibration_no_physical_area`

## Erwartete Artefakte

- `limitations.md`

## Abhängig von

[BIO-01-01](BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
