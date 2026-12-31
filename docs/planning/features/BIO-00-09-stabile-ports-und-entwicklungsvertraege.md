---
id: BIO-00-09
title: "Stabile Ports und Entwicklungsverträge"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-04]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-09 Stabile Ports und Entwicklungsverträge

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Fachlogik hängt an Ports und nicht an Anbietern.

## Umfang

- ImageSource, Segmenter, Metric, EvidenceProvider und Publisher
- ArtifactStore, DatasetAdapter, Strategy, Evaluator, ProposalStore und Clock

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Der Modellprozess hat keinen Zugriff auf Testlabels
- [ ] `Segmenter.predict` erhält keine Goldmasken
- [ ] Replay und reale Zeit sind getrennt
- [ ] Fehlende Fälle sind sichtbar

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `adapter_contract_fake_and_real`
- `segmenter_receives_no_gold_masks`

## Erwartete Artefakte

- `ports/`
- `tests/contracts/`

## Abhängig von

[BIO-00-04](BIO-00-04-kommandozeile-und-modultests.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
