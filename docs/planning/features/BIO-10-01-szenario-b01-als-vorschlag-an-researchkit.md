---
id: BIO-10-01
title: "Szenario B01 als Vorschlag an ResearchKit"
epic: BIO-10
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-01-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-10-01 Szenario B01 als Vorschlag an ResearchKit

Epic [BIO-10](../epics/BIO-10-gemeinsame-vision-funktionen.md) Gemeinsame Vision-Funktionen

## Ziel

Ein Zählfehler wird zum gemeinsamen Regressionstest.

## Umfang

- Vorschlag `B01` für `bb-research-vision` mit Fixture `two-visible-components-merged`
- Consumer sind BioTechnologyLab und SyntheticDataLab
- Erlaubt für `development` und `regression`, gesperrt für `sealed_evaluation`

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Erwartet sind `foreground_iou` 1,0 und `signed_count_error` -1
- [ ] Die Herkunft des Testartefakts ist geprüft

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `two_visible_components_merged`

## Erwartete Artefakte

- `data/synthetic_fixtures/`

## Abhängig von

[BIO-01-01](BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md)

## Quelle

[Fachkapitel](../../architecture/reuse-and-packaging.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
