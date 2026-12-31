---
id: BIO-00-10
title: "Artefaktspeicher und unveränderliche Pipeline"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-09]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-10 Artefaktspeicher und unveränderliche Pipeline

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Zwischenprodukte sind unveränderlich und werden gezielt neu berechnet.

## Umfang

- ArtifactStore mit stage, verify, publish und resolve
- Pipeline mit unveränderlichen Zwischenprodukten

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Bei Fehlern wird nichts veröffentlicht
- [ ] Nach einem Parserwechsel werden nur abhängige Ergebnisse neu berechnet
- [ ] Vertraulichkeit vererbt sich auf abgeleitete Artefakte

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `failed_publish_leaves_no_artifact`
- `only_dependents_are_recomputed`

## Erwartete Artefakte

- `adapters/local/`

## Abhängig von

[BIO-00-09](BIO-00-09-stabile-ports-und-entwicklungsvertraege.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
