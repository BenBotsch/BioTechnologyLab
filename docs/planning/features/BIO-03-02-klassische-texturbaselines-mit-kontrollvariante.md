---
id: BIO-03-02
title: "Klassische Texturbaselines mit Kontrollvariante"
epic: BIO-03
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-03-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-03-02 Klassische Texturbaselines mit Kontrollvariante

Epic [BIO-03](../epics/BIO-03-holztexturen-und-mikroskopie.md) Holztexturen und Mikroskopie

## Ziel

Klassische Merkmale bilden die Referenz und decken Aufnahmeeffekte auf.

## Umfang

- GLCM, Local Binary Patterns, Gabor-Filter, HOG und lineare SVM mit scikit-image
- Kontrollvariante nur mit Farbe und Hintergrund

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Scanränder sind kein trivialer Klassenschlüssel

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `scan_border_control`

## Erwartete Artefakte

- `protocols/microtexture/`

## Abhängig von

[BIO-03-01](BIO-03-01-import-der-forest-species-database.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
