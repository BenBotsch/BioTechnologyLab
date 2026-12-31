---
id: BIO-11-05
title: "Teamprofil und Skalierung"
epic: BIO-11
status: idea
priority: p3
owner: unassigned
depends_on: [BIO-11-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-11-05 Teamprofil und Skalierung

Epic [BIO-11](../epics/BIO-11-plattform-und-oberflaeche.md) Plattform und Oberfläche

## Ziel

Parallele Studien mit Rollen sind möglich, wenn der Bedarf besteht.

## Umfang

- PostgreSQL, Artefaktspeicher, MLflow, OpenTelemetry
- Isolierte Worker, Queue, Object Storage, Prometheus und Grafana, später Kubernetes

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Skalierung entsteht erst bei unabhängigen Rechen- oder Vertrauensgrenzen
- [ ] Kanonische Manifeste bleiben portabel

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `manifest_is_portable_without_tracking_server`

## Erwartete Artefakte

- `apps/api/`

## Abhängig von

[BIO-11-01](BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md)

## Quelle

[Fachkapitel](../../architecture/ui.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
