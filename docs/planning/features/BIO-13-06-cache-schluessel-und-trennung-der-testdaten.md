---
id: BIO-13-06
title: "Cache-Schlüssel und Trennung der Testdaten"
epic: BIO-13
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-10]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-06 Cache-Schlüssel und Trennung der Testdaten

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Weder Cache noch Training vermischen getrennte Bestände.

## Umfang

- Cache-Schlüssel mit Schema, Daten, Rechtebereich, Modell, Code und Parametern
- Isoliertes Testvolume, Hash- und Gruppenprüfung, Zugriff nur im Scorer

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ein Rollenwechsel oder neues Modell erzeugt einen getrennten Eintrag
- [ ] Eine überlappende ID blockiert den Lauf

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `new_model_misses_cache`
- `overlapping_test_id_blocks_run`

## Erwartete Artefakte

- `adapters/local/`

## Abhängig von

[BIO-00-10](BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
