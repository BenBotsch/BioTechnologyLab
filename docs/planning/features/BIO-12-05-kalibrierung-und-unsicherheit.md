---
id: BIO-12-05
title: "Kalibrierung und Unsicherheit"
epic: BIO-12
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-12-04]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-05 Kalibrierung und Unsicherheit

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Wahrscheinlichkeiten und Intervalle sind geprüft.

## Umfang

- Brier Score, Reliability Diagram und ECE
- Temperature Scaling, Platt Scaling und Isotonic Regression
- Ensembles, MC Dropout und konforme Vorhersagemengen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Der Kalibrator wird auf separater Validierungsmenge angepasst
- [ ] Bei Verteilungswechsel wird die Abdeckung neu gemessen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `calibrator_fit_excludes_test_data`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-12-04](BIO-12-04-gepaarte-statistik-und-fehlerquoten.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
