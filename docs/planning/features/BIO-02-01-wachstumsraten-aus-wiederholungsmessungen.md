---
id: BIO-02-01
title: "Wachstumsraten aus Wiederholungsmessungen"
epic: BIO-02
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-01-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-02-01 Wachstumsraten aus Wiederholungsmessungen

Epic [BIO-02](../epics/BIO-02-zeitverlaeufe-und-3d-punktwolken.md) Zeitverläufe und 3D-Punktwolken

## Ziel

Die mittlere logarithmische Änderungsrate ist nachvollziehbar berechnet.

## Umfang

- Rate aus zwei positiven Projektionsflächen
- Zeitbasis und numerische Filter aus dem geplanten DynamicsKit

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] 40 und 50 cm² im Abstand von zwei Tagen ergeben rund 0,1116 pro Tag
- [ ] Bei fehlendem oder nicht positivem Wert entsteht keine Rate
- [ ] Blattstellung und Kamerabewegung sind als alternative Erklärung sichtbar

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `growth_rate_reference_value`
- `non_positive_area_has_no_rate`

## Erwartete Artefakte

- `protocols/growth/`

## Abhängig von

[BIO-01-05](BIO-01-05-kalibrierung-und-projektionsflaeche.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
