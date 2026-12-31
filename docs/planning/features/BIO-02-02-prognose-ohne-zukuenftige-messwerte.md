---
id: BIO-02-02
title: "Prognose ohne zukünftige Messwerte"
epic: BIO-02
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-02-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-02-02 Prognose ohne zukünftige Messwerte

Epic [BIO-02](../epics/BIO-02-zeitverlaeufe-und-3d-punktwolken.md) Zeitverläufe und 3D-Punktwolken

## Ziel

Prognoseverfahren verwenden ausschließlich frühere Beobachtungen.

## Umfang

- Persistenz und lineare Extrapolation gegen Splines, robuste Zustandsmodelle und Gaußprozesse

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Kein zukünftiger Messwert gelangt in den Prognosepfad
- [ ] Glättung mit späteren Werten ist als retrospektive Analyse gekennzeichnet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `forecast_uses_past_only`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-02-01](BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
