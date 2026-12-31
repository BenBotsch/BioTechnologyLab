---
id: BIO-13-04
title: "Integrität von Modellartefakten und Paketen"
epic: BIO-13
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-04 Integrität von Modellartefakten und Paketen

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Nur geprüfte Modelle und Pakete werden verwendet.

## Umfang

- Versionierte erlaubte Quellen, Hash und Herkunft
- Safetensors bevorzugt
- Eindeutige Paketquelle, Lockfile und freigegebene Wheels

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ein beschädigter Download beendet den Import vor dem Modellstart
- [ ] Ein unbekannter Paketlieferant wird abgelehnt

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `corrupt_download_stops_import`
- `unknown_index_is_rejected`

## Erwartete Artefakte

- `data/manifests/`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
