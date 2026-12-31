---
id: BIO-11
title: "Plattform und Oberfläche"
status: planned
priority: p2
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-11 Plattform und Oberfläche

## Ziel

Dieselben Anwendungsfälle sind über HTTP-API, MCP und Web-Oberfläche erreichbar.

## Abnahme

CLI, API und MCP rufen dieselben Use Cases auf. Inkompatible Vergleiche werden abgelehnt.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) | HTTP-API für Läufe und Vergleiche | [BIO-00-08](../features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) |
| [BIO-11-02](../features/BIO-11-02-mcp-werkzeuge-zum-lesen-und-vergleichen.md) | MCP-Werkzeuge zum Lesen und Vergleichen | [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) |
| [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) | Web-Oberfläche als Grundgerüst | [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) |
| [BIO-11-04](../features/BIO-11-04-ansicht-benchmark.md) | Ansicht Benchmark | [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md), [BIO-12-04](../features/BIO-12-04-gepaarte-statistik-und-fehlerquoten.md) |
| [BIO-11-05](../features/BIO-11-05-teamprofil-und-skalierung.md) | Teamprofil und Skalierung | [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) |
| [BIO-11-06](../features/BIO-11-06-importoberflaeche-fuer-weitere-datenquellen.md) | Importoberfläche für weitere Datenquellen | [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) |

## Quelle

[Fachkapitel](../../architecture/ui.md) und die [Zuordnungstabelle](../traceability.md). Das Epic ist kein Arbeitspaket des [Leitfadens](../../BLUEPRINT.md).
