---
id: BIO-13-05
title: "Objektbezogene Autorisierung"
epic: BIO-13
status: idea
priority: p3
owner: unassigned
depends_on: [BIO-11-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-05 Objektbezogene Autorisierung

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Fälle und Artefakte sind nur berechtigten Identitäten zugänglich.

## Umfang

- Autorisierung je Abruf, getrennte Stores, minimale Rechte

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine zweite Testidentität kann Fall und Artefakt nicht lesen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `second_identity_is_denied`

## Erwartete Artefakte

- `apps/api/`

## Abhängig von

[BIO-11-01](BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Erst mit mehreren Identitäten im Teamprofil erforderlich.
