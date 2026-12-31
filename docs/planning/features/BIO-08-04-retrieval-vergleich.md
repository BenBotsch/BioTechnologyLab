---
id: BIO-08-04
title: "Retrieval-Vergleich"
epic: BIO-08
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-08-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-08-04 Retrieval-Vergleich

Epic [BIO-08](../epics/BIO-08-kontroversen-und-evidenzgraph.md) Kontroversen und Evidenzgraph

## Ziel

Suchverfahren werden gegen eine lexikalische Referenz verglichen.

## Umfang

- BM25, Dense Retrieval mit multilingual-e5 oder BGE-M3, Reciprocal Rank Fusion, Cross-Encoder
- Experimenteller Evidenzgraph mit GraphRAGLab als Ausgangspunkt

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Alle Verfahren erhalten dieselben Eingaben
- [ ] Die Versuche und Negativbefunde sind dokumentiert

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `same_inputs_for_all_strategies`

## Erwartete Artefakte

- `research/ablations/`

## Abhängig von

[BIO-08-02](BIO-08-02-quellenadapter-fuer-studienmetadaten.md)

## Quelle

[Fachkapitel](../../research/bioevidence.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
