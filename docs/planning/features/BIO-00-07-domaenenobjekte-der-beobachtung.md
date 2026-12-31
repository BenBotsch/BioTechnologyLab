---
id: BIO-00-07
title: "Domänenobjekte der Beobachtung"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-07 Domänenobjekte der Beobachtung

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Beobachtungen, Bilder, Masken, Merkmale und Audioabschnitte sind typisiert und prüfbar.

## Umfang

- ObservationUnit, ImageAsset, Calibration, InstanceMask, TraitObservation und AudioSegment
- Austauschformat `bio.trait@1`
- Referenzlabel in einem eigenen Prüfobjekt

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine Pflanze oder Probe bleibt über alle Aufnahmen eine Einheit
- [ ] Fehlende Werte sind ein eigener Status
- [ ] Weder Dateiname noch Eingabefeld verraten die erwartete Blattzahl
- [ ] Ein Export entfernt nicht freigegebene Personen-, Standort- und Eigentümerdaten

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `missing_value_is_not_zero`
- `label_is_not_in_model_input`
- `export_strips_restricted_fields`

## Erwartete Artefakte

- `domain/`
- `schemas/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
