---
id: BIO-12
title: "Benchmarking und Aktualisierung"
status: planned
priority: p1
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-12 Benchmarking und Aktualisierung

## Ziel

Vergleiche sind fair, statistisch belastbar und bleiben bei neuen Daten und Verfahren nachvollziehbar.

## Abnahme

Baseline und Kandidat verwenden dieselben zulässigen Informationen. Negative Ergebnisse sind dokumentiert.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-12-01](../features/BIO-12-01-suiten-smoke-regression-und-development.md) | Suiten smoke, regression und development | [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) |
| [BIO-12-02](../features/BIO-12-02-release-holdout-und-externer-test.md) | Release-Holdout und externer Test | [BIO-12-01](../features/BIO-12-01-suiten-smoke-regression-und-development.md) |
| [BIO-12-03](../features/BIO-12-03-protokoll-einfrieren-und-budget-festlegen.md) | Protokoll einfrieren und Budget festlegen | [BIO-00-08](../features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) |
| [BIO-12-04](../features/BIO-12-04-gepaarte-statistik-und-fehlerquoten.md) | Gepaarte Statistik und Fehlerquoten | [BIO-00-08](../features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) |
| [BIO-12-05](../features/BIO-12-05-kalibrierung-und-unsicherheit.md) | Kalibrierung und Unsicherheit | [BIO-12-04](../features/BIO-12-04-gepaarte-statistik-und-fehlerquoten.md) |
| [BIO-12-06](../features/BIO-12-06-leistungs-und-ressourcenmessung.md) | Leistungs- und Ressourcenmessung | [BIO-00-09](../features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) |
| [BIO-12-07](../features/BIO-12-07-ablauf-fuer-neue-verfahren.md) | Ablauf für neue Verfahren | [BIO-12-01](../features/BIO-12-01-suiten-smoke-regression-und-development.md), [BIO-12-03](../features/BIO-12-03-protokoll-einfrieren-und-budget-festlegen.md) |
| [BIO-12-08](../features/BIO-12-08-literaturregister-und-monatliche-sichtung.md) | Literaturregister und monatliche Sichtung | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) |

## Quelle

[Fachkapitel](../../research/benchmarking.md) und die [Zuordnungstabelle](../traceability.md). Das Epic ist kein Arbeitspaket des [Leitfadens](../../BLUEPRINT.md).
