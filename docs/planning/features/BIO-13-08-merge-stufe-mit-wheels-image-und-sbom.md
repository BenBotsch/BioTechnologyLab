---
id: BIO-13-08
title: "Merge-Stufe mit Wheels, Image und SBOM"
epic: BIO-13
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-13-07]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-08 Merge-Stufe mit Wheels, Image und SBOM

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Gebaute Artefakte sind installierbar und geprüft.

## Umfang

- Wheels, frische Installation, CLI- und API-Test
- Docker-Image falls relevant, SBOM und Abhängigkeitsprüfung

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Kein lokaler Workspace-Import verdeckt ein fehlendes Wheel

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `missing_wheel_is_detected`

## Erwartete Artefakte

- `.github/workflows/ci.yml`

## Abhängig von

[BIO-13-07](BIO-13-07-ci-stufen-fuer-pull-requests.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
