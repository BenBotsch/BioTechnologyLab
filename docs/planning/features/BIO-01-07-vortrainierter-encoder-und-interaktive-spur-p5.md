---
id: BIO-01-07
title: "Vortrainierter Encoder und interaktive Spur P5"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-06]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-07 Vortrainierter Encoder und interaktive Spur P5

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Geprüft wird, wie viel annotierte Fläche oder menschliche Hilfe benötigt wird.

## Umfang

- Eingefrorener visueller Encoder mit kleinem Decoder
- Optional SAM-basierte Interaktion
- Getrennte Spuren für vollautomatisch, festes Klickbudget und interaktive Korrektur
- Vergleich mit zufälliger Initialisierung, allgemeinem und biologisch spezialisiertem Vortraining

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Kein Referenzrechteck gilt als automatische Eingabe
- [ ] Negative Transfergewinne werden veröffentlicht
- [ ] Unbekannte Überschneidungen des Vortrainings mit Testbildern sind gekennzeichnet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `click_budget_is_enforced`

## Erwartete Artefakte

- `research/ablations/`

## Abhängig von

[BIO-01-06](BIO-01-06-gelernte-modelle-p3-und-p4.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
