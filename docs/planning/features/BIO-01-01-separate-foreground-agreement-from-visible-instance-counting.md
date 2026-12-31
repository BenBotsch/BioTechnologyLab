---
id: BIO-01-01
title: "Separate foreground agreement from visible instance counting"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-03]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-01 Separate foreground agreement from visible instance counting

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Vordergrundübereinstimmung und Zählung sichtbarer Instanzen werden getrennt gemessen.

## Umfang

- Eingaben sind synthetische Masken und Pixelkalibrierung
- Ausgaben sind `foreground_iou`, `signed_count_error` und `projected_area_mm2`
- Labels `scope:vision`, `type:feature`, `priority:high`

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] B01 zeigt perfekte Flächen-IoU bei falscher Anzahl
- [ ] Fehlende Kalibrierung bleibt eine Pixelmessung ohne physikalischen Wert

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `merged_instances_perfect_foreground`
- `empty_reference_and_prediction`
- `invalid_pixel_scale`
- `duplicate_instance_pixels`
- `missing_calibration_no_physical_area`

## Erwartete Artefakte

- `predictions.jsonl`
- `metrics.json`
- `limitations.md`

## Abhängig von

[BIO-00-03](BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Die Vorlage des Leitfadens nennt `depends_on: [BIO-00]`. Hier ist das auf das Feature mit den Fixtures konkretisiert.
