---
id: BIO-12-04
title: "Gepaarte Statistik und Fehlerquoten"
epic: BIO-12
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-08]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-04 Gepaarte Statistik und Fehlerquoten

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Unterschiede sind mit Unsicherheit und Fallzahl ausgewiesen.

## Umfang

- Gepaarte Differenz mit Gruppen-Bootstrap und Block-Bootstrap
- McNemar und Holm-Korrektur
- Zuerst `bb-research-bench` prüfen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Geplante Fälle bleiben im Nenner
- [ ] Abbrüche, Enthaltung und falsche Antworten sind getrennt
- [ ] Bedingte Qualität steht neben Coverage

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `failed_cases_stay_in_denominator`
- `paired_bootstrap_uses_same_groups`

## Erwartete Artefakte

- `application/compare.py`

## Abhängig von

[BIO-00-08](BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
