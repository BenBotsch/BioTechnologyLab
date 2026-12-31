---
id: BIO-01-09
title: "Vergleichsansicht PlantVision"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-04, BIO-00-06]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-09 Vergleichsansicht PlantVision

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Ein Besucher erkennt in zwei Minuten, ob Fehler aus Segmentierung, Zählung oder fehlender Kalibrierung stammen.

## Umfang

- Referenz, Baseline und Kandidat überblenden
- Schalter zwischen bekannter und neuer Aufnahmeumgebung
- Datensatzstand, Referenzmaske und Messunsicherheit per Klick

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Fehlsegmente sind durch Farbe und Muster getrennt
- [ ] Zählfehler, Größe und Kalibrierung sind sichtbar

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `errors_distinguishable_without_color`

## Erwartete Artefakte

- `reports/figures/`

## Abhängig von

[BIO-01-04](BIO-01-04-instanz-matching-und-zaehlmetriken.md), [BIO-00-06](BIO-00-06-berichtsvorlage-als-statisches-html.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
