---
id: BIO-10
title: "Gemeinsame Vision-Funktionen"
status: planned
priority: p2
depends_on: [BIO-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-10 Gemeinsame Vision-Funktionen

## Ziel

Generische Maskenfunktionen werden freigegeben, sobald ein zweiter Consumer sie mit identischer Semantik verwendet.

## Abnahme

Beide Repos verwenden dieselbe Metrikrevision und der Rollback ist demonstriert.

## Abhängig von

[BIO-01](BIO-01-blattsegmentierung-und-zaehlung.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-10-01](../features/BIO-10-01-szenario-b01-als-vorschlag-an-researchkit.md) | Szenario B01 als Vorschlag an ResearchKit | [BIO-01-01](../features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md) |
| [BIO-10-02](../features/BIO-10-02-funktion-measure-in-bb-research-vision-veroeffentlichen.md) | Funktion measure in bb-research-vision veröffentlichen | [BIO-10-01](../features/BIO-10-01-szenario-b01-als-vorschlag-an-researchkit.md) |
| [BIO-10-03](../features/BIO-10-03-rollback-demonstrieren.md) | Rollback demonstrieren | [BIO-10-02](../features/BIO-10-02-funktion-measure-in-bb-research-vision-veroeffentlichen.md) |

## Quelle

[Fachkapitel](../../architecture/reuse-and-packaging.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
