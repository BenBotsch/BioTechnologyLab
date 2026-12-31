---
id: BIO-09-01
title: "Geprüfte Metadatenausschnitte und Feldzustände"
epic: BIO-09
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-08-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-09-01 Geprüfte Metadatenausschnitte und Feldzustände

Epic [BIO-09](../epics/BIO-09-studienmetadaten-und-replikationsaudit.md) Studienmetadaten und Replikationsaudit

## Ziel

Eine überschaubare manuell geprüfte Sammlung bildet die Referenz.

## Umfang

- Zustände `reported`, `not_reported`, `not_applicable` und `unclear` je Feld

## Nicht enthalten

Biologische Zielsequenzen und experimentelle Herstellungsanleitungen.

## Abnahme

- [ ] Die vier Zustände sind getrennt
- [ ] Eine fehlende Angabe gilt nicht als Beleg, dass ein Verfahren unterblieb

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `field_states_are_distinct`

## Erwartete Artefakte

- `data/manifests/`

## Abhängig von

[BIO-08-01](BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md)

## Quelle

[Fachkapitel](../../research/bioevidence.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
