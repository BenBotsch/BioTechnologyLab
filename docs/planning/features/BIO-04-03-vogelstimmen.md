---
id: BIO-04-03
title: "Vogelstimmen"
epic: BIO-04
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-04-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-04-03 Vogelstimmen

Epic [BIO-04](../epics/BIO-04-wildlife-und-bioakustik.md) Wildlife und Bioakustik

## Ziel

Akustische Klassifikation wird ohne Überschneidung der Aufnahmen bewertet.

## Umfang

- Baseline MFCC mit logistischer Regression
- Kandidaten Log-Mel-CNN und Audio Transformer
- BirdSet als Benchmarkgrundlage

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Aufnahme-IDs und Standorte werden vor der Fensterbildung aufgeteilt
- [ ] Bei mehreren Arten je Clip gelten Multi-Label-Metriken je Art
- [ ] Hintergrund- und Stillekontrollen sind vorhanden

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `windows_split_by_recording`
- `silence_control`

## Erwartete Artefakte

- `protocols/audio/`

## Abhängig von

[BIO-04-01](BIO-04-01-schutz-sensibler-standorte-im-export.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
