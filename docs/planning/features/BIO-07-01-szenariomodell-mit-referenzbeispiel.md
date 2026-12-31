---
id: BIO-07-01
title: "Szenariomodell mit Referenzbeispiel"
epic: BIO-07
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-03]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-07-01 Szenariomodell mit Referenzbeispiel

Epic [BIO-07](../epics/BIO-07-lebenszyklusvergleich.md) Lebenszyklusvergleich

## Ziel

Zwei fiktive Behälter werden für 1.000 gleichwertige Nutzungen verglichen.

## Umfang

- LifeCycleScenario mit Funktionseinheit, Systemgrenze, Region, Inventarstand und Wirkungskategorie
- Last, Haltbarkeit, Ausschuss, Strommix, Reinigung und Lebensende vorab festlegen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] 50, 40 und 85 sind reproduziert
- [ ] Inkompatible Wirkungskategorien werden nie summiert
- [ ] Biobasiert, abbaubar und kompostierbar sind getrennte Eigenschaften

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `reference_values`
- `invalid_count_is_rejected`
- `heterogeneous_units_are_not_summed`

## Erwartete Artefakte

- `protocols/lca/`

## Abhängig von

[BIO-00-03](BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md)

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
