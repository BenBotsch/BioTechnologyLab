---
id: BIO-13-07
title: "CI-Stufen für Pull Requests"
epic: BIO-13
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-07 CI-Stufen für Pull Requests

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Die CI prüft gezielt und verbraucht wenige Minuten.

## Umfang

- Nur betroffene Pakete und abhängige Consumer-Suites
- Format, Lint, Typen, Schema- und Importgrenzen, danach Unit- und Property-Tests
- Wiederverwendbare Workflows mit fester Commit-SHA ohne pauschale Secret-Vererbung

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Keine GPU, keine echten Fälle und keine externen Modellabfragen
- [ ] Verträge laufen gegen die Mini-Suiten aller registrierten Consumer

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `affected_packages_are_selected`

## Erwartete Artefakte

- `.github/workflows/ci.yml`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
