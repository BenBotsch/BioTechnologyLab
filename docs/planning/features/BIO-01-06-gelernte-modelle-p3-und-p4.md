---
id: BIO-01-06
title: "Gelernte Modelle P3 und P4"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-03, BIO-01-04]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-06 Gelernte Modelle P3 und P4

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Geprüft wird, ob räumlicher Kontext und direkte Instanzvorhersage den Aufwand lohnen.

## Umfang

- P3 U-Net oder DeepLabV3+ mit festem Instanz-Nachschritt
- P4 Mask R-CNN oder Mask2Former
- Auf 8 GB zuerst ein kleines U-Net mit 256er oder 512er Ausschnitten

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] GPU-Speicher ist gemessen
- [ ] Ein OOM bleibt als Ressourcenfehler sichtbar
- [ ] Die Machbarkeit wird nicht aus einem kleinen Batch abgeleitet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `model_has_no_access_to_test_labels`
- `out_of_memory_is_recorded`

## Erwartete Artefakte

- `MODEL_CARD.md`

## Abhängig von

[BIO-01-03](BIO-01-03-klassische-baselines-p0-bis-p2.md), [BIO-01-04](BIO-01-04-instanz-matching-und-zaehlmetriken.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
