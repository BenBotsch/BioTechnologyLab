---
id: BIO-00-16
title: "Transactional Outbox für asynchronen Betrieb"
epic: BIO-00
status: idea
priority: p3
owner: unassigned
depends_on: [BIO-11-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-16 Transactional Outbox für asynchronen Betrieb

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Status und Ereignis bleiben auch bei asynchroner Verarbeitung konsistent.

## Umfang

- Status und Ereignis in derselben Transaktion
- Deduplizierender Consumer

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine doppelte Zustellung erzeugt genau eine gültige Publikation

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `outbox_delivery_is_deduplicated`

## Erwartete Artefakte

- `adapters/local/`

## Abhängig von

[BIO-11-01](BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Nur bei asynchronem Betrieb erforderlich.
