---
id: BIO-00-17
title: "Wiederverwendung aus dem Portfolio prüfen"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-17 Wiederverwendung aus dem Portfolio prüfen

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Vorhandene Bausteine werden genutzt, bevor neue entstehen.

## Umfang

- ResearchKit, DynamicsKit, FigureKit, GraphRAGLab, ReviewGate
- SurfaceDefectInspection, RemoteSensingVQA, SyntheticDataLab, MediaForensicsLab
- ClinicalReasoningLab, LexReason, DigitalTwinRL, ControlSystemsLab, DefenceLab, CyberSecurityLab
- MLOpsTemplate, UniversalProjectTemplate, AgenticEngineeringTemplate

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Je Baustein ist festgehalten, was wiederverwendet wird und was im Projekt bleibt
- [ ] Es entsteht kein Hilfsrepo allein für wenige Funktionen
- [ ] Es gibt keine Abhängigkeit von einem benachbarten Checkout

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `no_local_path_dependency`

## Erwartete Artefakte

- `docs/adr/`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
