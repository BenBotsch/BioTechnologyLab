---
id: BIO-08-05
title: "Zusammenfassung vergleichbarer Schätzer"
epic: BIO-08
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-08-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-08-05 Zusammenfassung vergleichbarer Schätzer

Epic [BIO-08](../epics/BIO-08-kontroversen-und-evidenzgraph.md) Kontroversen und Evidenzgraph

## Ziel

Effekte werden nur bei begründeter Vergleichbarkeit zusammengefasst.

## Umfang

- Modell gemeinsamer Effekte mit inverser Varianzgewichtung
- Stratifizierung nach Population, Endpunkt und Design
- Random-Effects-Modelle erst nach fachlicher Prüfung

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Keine Aggregation abhängiger Schätzungen ohne Abhängigkeitsmodell
- [ ] Nicht vergleichbare Befunde bleiben mit Begründung getrennt

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `non_positive_standard_error_is_rejected`
- `dependent_estimates_are_not_pooled`

## Erwartete Artefakte

- `domain/evidence/`

## Abhängig von

[BIO-08-01](BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md)

## Quelle

[Fachkapitel](../../research/bioevidence.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
