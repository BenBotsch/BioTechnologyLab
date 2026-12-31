---
id: BIO-11-01
title: "HTTP-API für Läufe und Vergleiche"
epic: BIO-11
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-08]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-11-01 HTTP-API für Läufe und Vergleiche

Epic [BIO-11](../epics/BIO-11-plattform-und-oberflaeche.md) Plattform und Oberfläche

## Ziel

Die Anwendungsfälle sind über FastAPI erreichbar.

## Umfang

- `POST /v1/runs` mit Idempotenzschlüssel und `GET /v1/runs/{id}`
- `POST /v1/comparisons`
- Dieselben Use Cases wie die CLI

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Inkompatible Protokolle werden mit 409 abgelehnt
- [ ] Ein wiederholter Idempotenzschlüssel erzeugt keinen zweiten Job

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `incompatible_protocols_return_409`
- `repeated_key_creates_one_job`

## Erwartete Artefakte

- `apps/api/`

## Abhängig von

[BIO-00-08](BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md)

## Quelle

[Fachkapitel](../../architecture/ui.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
