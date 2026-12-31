---
id: BIO-12-02
title: "Release-Holdout und externer Test"
epic: BIO-12
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-12-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12-02 Release-Holdout und externer Test

Epic [BIO-12](../epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

## Ziel

Neue wissenschaftliche Aussagen stützen sich auf unberührte Fälle.

## Umfang

- Versiegelter Holdout im kontrollierten Releasejob
- Externe Suite mit anderer Quelle, Zeit, Einrichtung, anderem Generator oder Klima

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Fehlerhafte gesichtete Testfälle wandern ins Entwicklungsset der nächsten Generation
- [ ] Die historische Auswertung bleibt erhalten

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `sealed_cases_not_used_in_development`

## Erwartete Artefakte

- `protocols/`

## Abhängig von

[BIO-12-01](BIO-12-01-suiten-smoke-regression-und-development.md)

## Quelle

[Fachkapitel](../../research/benchmarking.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
