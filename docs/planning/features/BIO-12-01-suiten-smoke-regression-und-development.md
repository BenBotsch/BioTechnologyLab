---
id: BIO-12-01
title: "Suiten smoke, regression und development"
epic: BIO-12
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-04]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-01 Suiten smoke, regression und development

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Jede Änderung wird mit der passenden Suite geprüft.

## Umfang

- smoke mit kleinen künstlichen Grenzfällen auf CPU und offline
- regression mit öffentlichen versionierten Fixtures
- development für Modellwahl und Ablationen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] smoke läuft bei jedem PR
- [ ] Testzugriffe der development-Suite sind protokolliert
- [ ] Öffentliche Tests mit veröffentlichten Labels gelten als Regressionssuite

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `smoke_runs_offline`

## Erwartete Artefakte

- `tests/regression/`
- `.github/workflows/benchmark.yml`

## Abhängig von

[BIO-00-04](BIO-00-04-kommandozeile-und-modultests.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
