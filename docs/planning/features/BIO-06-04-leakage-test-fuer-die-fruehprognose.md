---
id: BIO-06-04
title: "Leakage-Test für die Frühprognose"
epic: BIO-06
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-06-03]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-06-04 Leakage-Test für die Frühprognose

Epic [BIO-06](../epics/BIO-06-werkstoffserien-und-uebertragbarkeit.md) Werkstoffserien und Übertragbarkeit

## Ziel

Die Prognose der Maximalkraft nutzt nur ein frühes Kurvenfenster.

## Umfang

- Vorab festgelegtes Kurvenfenster
- Wiederholung mit Dummy-Eingabe und mit Metadaten allein

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Gesamtdauer, finale Punktzahl und Dateiname gelangen nicht in die Eingabe

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `early_window_only`
- `metadata_only_control`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-06-03](BIO-06-03-transfermodelle-und-lernkurven.md)

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
