---
id: BIO-11-03
title: "Web-Oberfläche als Grundgerüst"
epic: BIO-11
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-11-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-11-03 Web-Oberfläche als Grundgerüst

Epic [BIO-11](../epics/BIO-11-plattform-und-oberflaeche.md) Plattform und Oberfläche

## Ziel

Die Forschungsansichten haben eine gemeinsame technische Basis.

## Umfang

- React mit TypeScript und generiertem OpenAPI-Client
- ECharts für Zeitreihen, React Flow für Evidenzbeziehungen, optional Three.js für kleine Punktwolken

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Der Client ist aus dem OpenAPI-Schema erzeugt
- [ ] Der statische Bericht funktioniert weiterhin ohne Server

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `client_matches_openapi_schema`

## Erwartete Artefakte

- `apps/web/`

## Abhängig von

[BIO-11-01](BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md)

## Quelle

[Fachkapitel](../../architecture/ui.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
