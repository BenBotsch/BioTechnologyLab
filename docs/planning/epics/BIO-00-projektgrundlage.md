---
id: BIO-00
title: "Projektgrundlage"
status: ready
priority: p0
depends_on: []
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00 Projektgrundlage

## Ziel

Projekt, Rechtekatalog, CPU-Fixture, Kommandozeile und Modultests bilden die Grundlage aller weiteren Arbeitspakete.

## Abnahme

Keine Fremddaten sind für den ersten Test erforderlich.

## Abhängig von

keine

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) | Projektgerüst mit uv und CPU-CI | keine |
| [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) | Rechtekatalog und Manifeste | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) | Synthetische CPU-Fixtures aus den eingebetteten Beispielen | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) | Kommandozeile und Modultests | [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) |
| [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) | Messwerte, Predictions und Laufzustände speichern | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md), [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) |
| [BIO-00-06](../features/BIO-00-06-berichtsvorlage-als-statisches-html.md) | Berichtsvorlage als statisches HTML | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |

## Quelle

[Fachkapitel](../../architecture/overview.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
