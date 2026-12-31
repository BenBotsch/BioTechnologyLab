---
id: BIO-01-03
title: "Klassische Baselines P0 bis P2"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-01, BIO-01-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-03 Klassische Baselines P0 bis P2

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Negativkontrollen und klassische Bildverarbeitung bilden die Referenz.

## Umfang

- P0 Median der Trainingszählungen und immer leerer Maskenprädiktor
- P1 Farbindex ExG, Otsu, Morphologie, verbundene Komponenten
- P2 Distanztransformation, lokale Maxima, markerbasiertes Watershed

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Schwellen werden nur auf Development-Daten festgelegt
- [ ] Farbkarte, Weißabgleich und Hintergrund sind dokumentiert
- [ ] Jede Variante ist eine registrierte Strategie mit gleichen Eingaben

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `threshold_fitted_on_development_only`
- `empty_mask_control`

## Erwartete Artefakte

- `protocols/leaf_count/`

## Abhängig von

[BIO-01-01](BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md), [BIO-01-02](BIO-01-02-datenzulassung-und-gruppierte-splits.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
