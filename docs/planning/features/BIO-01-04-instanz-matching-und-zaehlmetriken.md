---
id: BIO-01-04
title: "Instanz-Matching und Zählmetriken"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-04 Instanz-Matching und Zählmetriken

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Fehlerarten von Segmentierung und Zählung sind einzeln sichtbar.

## Umfang

- IoU und Dice pro Bild, danach Mittel pro Pflanze
- Eindeutige Paarung mit vorab fixierter IoU-Schwelle, Hungarian Matching mit Dummy-Zuordnungen
- Zähl-MAE und Bias, Zählung von Splits, Verschmelzungen, Auslassungen und falschen Instanzen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Zwei leere Masken zählen separat als korrekt leer und gehen nicht in das IoU-Mittel ein
- [ ] Bei genau einer leeren Maske ist IoU null
- [ ] Primär erscheint der Zähl-MAE pro Pflanze

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `both_masks_empty`
- `one_mask_empty`
- `splits_and_merges_counted`
- `plant_weighted_mae`

## Erwartete Artefakte

- `metrics.json`

## Abhängig von

[BIO-01-01](BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
