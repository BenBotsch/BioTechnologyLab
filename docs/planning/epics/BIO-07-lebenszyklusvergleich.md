---
id: BIO-07
title: "Lebenszyklusvergleich"
status: planned
priority: p1
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-07 Lebenszyklusvergleich

## Ziel

Geprüft wird, welches Material dieselbe Funktion mit geringerer Belastung erfüllt.

## Abnahme

Die Werte 50, 40 und 85 aus dem Referenzbeispiel sind reproduziert.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-07-01](../features/BIO-07-01-szenariomodell-mit-referenzbeispiel.md) | Szenariomodell mit Referenzbeispiel | [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) |
| [BIO-07-02](../features/BIO-07-02-sensitivitaet-und-monte-carlo.md) | Sensitivität und Monte-Carlo | [BIO-07-01](../features/BIO-07-01-szenariomodell-mit-referenzbeispiel.md) |
| [BIO-07-03](../features/BIO-07-03-openlca-modellierung-und-biooekonomie-kontext.md) | openLCA-Modellierung und Bioökonomie-Kontext | [BIO-07-01](../features/BIO-07-01-szenariomodell-mit-referenzbeispiel.md) |
| [BIO-07-04](../features/BIO-07-04-ansicht-materials.md) | Ansicht Materials | [BIO-07-02](../features/BIO-07-02-sensitivitaet-und-monte-carlo.md), [BIO-06-02](../features/BIO-06-02-merkmale-und-referenzregression.md), [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) |

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
