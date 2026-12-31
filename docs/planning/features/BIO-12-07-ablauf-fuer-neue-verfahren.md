---
id: BIO-12-07
title: "Ablauf für neue Verfahren"
epic: BIO-12
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-12-01, BIO-12-03]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-07 Ablauf für neue Verfahren

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Ein neues Verfahren wird nachvollziehbar aufgenommen.

## Umfang

- Erfassung in `research/papers/`, eigener Adapter, Fehlerfälle, getrennte Modi für gleiche Ressourcen und gleiches Tuningbudget
- Mehrere Seeds und bei RL zusätzlich Interquartilsmittel und Leistungsprofile
- 2×2-Experiment bei gleichzeitigem Wechsel von Daten und Modell

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Übernahme in die Referenzkonfiguration erst nach fachlichem Review
- [ ] Alte Gewichte und Konfigurationen bleiben referenzierbar, soweit die Lizenz es zulässt

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `new_adapter_passes_failure_cases`

## Erwartete Artefakte

- `research/papers/`

## Abhängig von

[BIO-12-01](BIO-12-01-suiten-smoke-regression-und-development.md), [BIO-12-03](BIO-12-03-protokoll-einfrieren-und-budget-festlegen.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
