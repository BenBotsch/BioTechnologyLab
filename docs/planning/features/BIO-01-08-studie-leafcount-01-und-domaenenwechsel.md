---
id: BIO-01-08
title: "Studie LeafCount-01 und Domänenwechsel"
epic: BIO-01
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-01-03, BIO-01-04, BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01-08 Studie LeafCount-01 und Domänenwechsel

Epic [BIO-01](../epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

## Ziel

Die Entwicklungsstudie `bio-leaf-001` vergleicht Strategien auf unabhängigen Pflanzen.

## Umfang

- Protokoll `plant.visible_instances@1` mit Primärmetrik `plant_macro_count_mae@1`
- Strategien `exg_components`, `watershed`, `unet_watershed` mit den Seeds 17, 29 und 43
- Tests mit bekannter Kamera, neuer Kamera und neuer Art
- Paarweiser Vergleich mit Gruppen-Bootstrap, zuerst `bb-research-bench` prüfen
- Gegenproben aus ReLeaf und LeafInst gesondert kennzeichnen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Hypothese, Ausschlüsse, Mindestverbesserung und maximal akzeptabler Schaden sind vor dem ersten Ergebnis festgelegt
- [ ] Technische Ausfälle sind getrennt erfasst
- [ ] Ohne Pflanzen-ID wird der Vergleich abgebrochen oder die Fragestellung gewechselt

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `paired_bootstrap_uses_same_groups`
- `failed_cases_stay_in_denominator`

## Erwartete Artefakte

- `reports/`
- `research/negative_results/`

## Abhängig von

[BIO-01-03](BIO-01-03-klassische-baselines-p0-bis-p2.md), [BIO-01-04](BIO-01-04-instanz-matching-und-zaehlmetriken.md), [BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../research/plantvision.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Die Strategie `unet_watershed` setzt BIO-01-06 voraus. Die klassischen Strategien können vorher verglichen werden.
