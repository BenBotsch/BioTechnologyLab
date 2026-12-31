---
id: BIO-03-01
title: "Import der Forest Species Database"
epic: BIO-03
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-03-01 Import der Forest Species Database

Epic [BIO-03](../epics/BIO-03-holztexturen-und-mikroskopie.md) Holztexturen und Mikroskopie

## Ziel

Die 2.240 Mikroskopiebilder aus 112 Holzarten werden unter ihren Nutzungsbedingungen verwendet.

## Umfang

- Importbeschreibung und Prüfsummen
- Gruppierung nach Objektträger, Probe und Ausschnitt
- OME-Zarr für mehrskalige Bilddaten, Fiji/ImageJ und napari zur Kontrolle

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Im öffentlichen Repo liegen nur synthetische Beispiele, Importbeschreibungen, Prüfsummen und erlaubte Aggregate
- [ ] Ohne identifizierbare Quellproben wird nur Generalisierung auf Bilder beansprucht

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `raw_images_are_not_tracked`
- `tiles_of_one_sample_stay_together`

## Erwartete Artefakte

- `data/manifests/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Die Quelle nennt nichtkommerzielle Forschung und Zitierpflicht. Eine kommerzielle Nutzung ist separat zu klären.
