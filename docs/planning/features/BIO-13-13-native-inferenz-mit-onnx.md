---
id: BIO-13-13
title: "Native Inferenz mit ONNX"
epic: BIO-13
status: idea
priority: p3
owner: unassigned
depends_on: [BIO-12-06]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-13 Native Inferenz mit ONNX

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Inferenz wird nur bei nachgewiesenem Bedarf nativ portiert.

## Umfang

- C++20, CMake, Conan und ONNX

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Der Bedarf ist gemessen
- [ ] Vorverarbeitung und Tensoren stimmen innerhalb dokumentierter Toleranz überein

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `onnx_parity_within_tolerance`

## Erwartete Artefakte

- `adapters/`

## Abhängig von

[BIO-12-06](BIO-12-06-leistungs-und-ressourcenmessung.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
