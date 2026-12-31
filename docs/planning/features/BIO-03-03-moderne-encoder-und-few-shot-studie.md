---
id: BIO-03-03
title: "Moderne Encoder und Few-Shot-Studie"
epic: BIO-03
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-03-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-03-03 Moderne Encoder und Few-Shot-Studie

Epic [BIO-03](../epics/BIO-03-holztexturen-und-mikroskopie.md) Holztexturen und Mikroskopie

## Ziel

Vortrainierte Modelle werden fair gegen die klassischen Merkmale verglichen.

## Umfang

- ResNet18, ConvNeXt-Tiny und eingefrorene DINO-Merkmale mit linearem Klassifikator
- Few-Shot-Studie mit bekannten und unbekannten Arten

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Bekannte und unbekannte Arten sind getrennt
- [ ] Ein niedriger maximaler Klassenscore gilt nicht als Neuheitsnachweis

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `unknown_species_split_is_disjoint`

## Erwartete Artefakte

- `research/ablations/`

## Abhängig von

[BIO-03-02](BIO-03-02-klassische-texturbaselines-mit-kontrollvariante.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
