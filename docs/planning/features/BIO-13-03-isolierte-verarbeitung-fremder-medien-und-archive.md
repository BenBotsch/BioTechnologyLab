---
id: BIO-13-03
title: "Isolierte Verarbeitung fremder Medien und Archive"
epic: BIO-13
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-09]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-03 Isolierte Verarbeitung fremder Medien und Archive

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Fremde Dateien können das System nicht übernehmen.

## Umfang

- Isolierter Decoder ohne Netzrechte
- Limits für Größe, Pfade, Auflösung und Rechenzeit
- Getrennte Worker bei Bedarf

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine defekte Datei führt zu einem kontrollierten Fehler

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `broken_media_fails_safely`
- `archive_path_traversal_is_rejected`

## Erwartete Artefakte

- `adapters/`

## Abhängig von

[BIO-00-09](BIO-00-09-stabile-ports-und-entwicklungsvertraege.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
