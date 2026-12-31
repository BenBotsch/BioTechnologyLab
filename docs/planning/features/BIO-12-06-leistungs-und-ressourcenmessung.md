---
id: BIO-12-06
title: "Leistungs- und Ressourcenmessung"
epic: BIO-12
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-09]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-06 Leistungs- und Ressourcenmessung

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Zeit und Speicher sind vergleichbar gemessen.

## Umfang

- Messung als Decorator ohne Änderung am Modellcode
- Kaltstart, p50 und p95, Durchsatz, Peak RAM und VRAM, Token, Modellgröße, Kosten pro erfolgreichem Fall

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Warm-up, Parallelität und Batchgröße sind fest
- [ ] Die GPU ist vor der Zeitmessung synchronisiert

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `timing_decorator_keeps_output`

## Erwartete Artefakte

- `application/measure.py`

## Abhängig von

[BIO-00-09](BIO-00-09-stabile-ports-und-entwicklungsvertraege.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
