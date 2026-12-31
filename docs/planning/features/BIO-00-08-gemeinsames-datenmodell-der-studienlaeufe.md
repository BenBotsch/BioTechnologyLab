---
id: BIO-00-08
title: "Gemeinsames Datenmodell der Studienläufe"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-08 Gemeinsames Datenmodell der Studienläufe

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Protokolle, Komponenten, Läufe, Scores, Artefakte und Reviews sind zusammenhängend beschrieben.

## Umfang

- ComponentSpec, Protocol, RunSpec, Evidence, MetricSpec, Score, Artifact und Review
- Zuordnung `run_components` und Katalog gemeinsam genutzter Belege
- Zuerst prüfen, welche Verträge aus ResearchKit wiederverwendet werden

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Zeitstempel sind UTC nach RFC 3339 und physikalische Größen haben Einheiten
- [ ] Fehlende Werte haben einen Grund
- [ ] Eine Konfidenz gilt nur bei definierter Kalibrierung als Wahrscheinlichkeit

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `protocol_change_is_detected`
- `score_without_value_has_reason`

## Erwartete Artefakte

- `schemas/`

## Abhängig von

[BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
