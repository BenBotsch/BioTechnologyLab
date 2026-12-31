---
id: BIO-00-02
title: "Rechtekatalog und Manifeste"
epic: BIO-00
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-02 Rechtekatalog und Manifeste

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Herkunft und erlaubte Nutzung jedes Datenbestands sind geklärt, bevor er verwendet wird.

## Umfang

- DatasetManifest und SplitManifest nach den [Datenverträgen](../../architecture/data-contracts.md)
- Datenklassen `public`, `synthetic-reviewed`, `restricted` und `sensitive`
- `DATA_CARD.md` und Rechtekatalog

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Unbekannte Herkunft bleibt gesperrt
- [ ] Keine Gruppe liegt in verschiedenen Partitionen
- [ ] Unbekannte Pflichtfelder und inkompatible Einheiten blockieren den Import

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `unknown_origin_is_blocked`
- `overlapping_group_blocks_split`
- `unknown_required_field_is_rejected`

## Erwartete Artefakte

- `data/manifests/`
- `DATA_CARD.md`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
