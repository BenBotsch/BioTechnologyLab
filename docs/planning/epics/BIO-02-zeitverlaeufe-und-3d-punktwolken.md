---
id: BIO-02
title: "Zeitverläufe und 3D-Punktwolken"
status: planned
priority: p2
depends_on: [BIO-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-02 Zeitverläufe und 3D-Punktwolken

## Ziel

Wiederholte Aufnahmen derselben Pflanze werden als Längsschnitt und als 3D-Punktwolke ausgewertet.

## Abnahme

Die zurückgehaltene Pflanze ist getrennt. Kein zukünftiger Messwert gelangt in den Prognosepfad.

## Abhängig von

[BIO-01](BIO-01-blattsegmentierung-und-zaehlung.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-02-01](../features/BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md) | Wachstumsraten aus Wiederholungsmessungen | [BIO-01-05](../features/BIO-01-05-kalibrierung-und-projektionsflaeche.md) |
| [BIO-02-02](../features/BIO-02-02-prognose-ohne-zukuenftige-messwerte.md) | Prognose ohne zukünftige Messwerte | [BIO-02-01](../features/BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md) |
| [BIO-02-03](../features/BIO-02-03-3d-punktwolken-von-arabidopsis.md) | 3D-Punktwolken von Arabidopsis | [BIO-02-01](../features/BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md) |
| [BIO-02-04](../features/BIO-02-04-ansicht-growth-explorer.md) | Ansicht Growth Explorer | [BIO-02-02](../features/BIO-02-02-prognose-ohne-zukuenftige-messwerte.md), [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) |

## Quelle

[Fachkapitel](../../research/plantvision.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
