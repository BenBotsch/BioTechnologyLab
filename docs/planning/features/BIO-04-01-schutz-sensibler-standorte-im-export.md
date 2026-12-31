---
id: BIO-04-01
title: "Schutz sensibler Standorte im Export"
epic: BIO-04
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-04-01 Schutz sensibler Standorte im Export

Epic [BIO-04](../epics/BIO-04-wildlife-und-bioakustik.md) Wildlife und Bioakustik

## Ziel

Öffentliche Berichte verraten keine Fundorte geschützter Arten.

## Umfang

- Räumliche Vergröberung nach den GBIF-Empfehlungen
- Entfernen verräterischer EXIF-Angaben
- Medienrechte getrennt vom Beobachtungsdatensatz prüfen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Der öffentliche Export enthält keinen präzisen geschützten Standort
- [ ] Seltene Kombinationen werden unterdrückt, wenn sich Orte erschließen lassen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `export_contains_no_precise_location`
- `exif_is_stripped`
- `rare_combination_is_suppressed`

## Erwartete Artefakte

- `adapters/gbif/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
