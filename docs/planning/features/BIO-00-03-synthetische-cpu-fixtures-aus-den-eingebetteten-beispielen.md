---
id: BIO-00-03
title: "Synthetische CPU-Fixtures aus den eingebetteten Beispielen"
epic: BIO-00
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-03 Synthetische CPU-Fixtures aus den eingebetteten Beispielen

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Die beiden Beispiele des Leitfadens laufen als eigenständige Tests.

## Umfang

- Demo A mit Masken, IoU, Zählfehler und Projektionsfläche
- Demo B mit der Lebenszyklusrechnung
- Fachlicher Kern ohne Netzwerk

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Demo A liefert IoU 1, Zählfehler -1 und 0,2 mm²
- [ ] Demo B liefert 50, 40 und 85
- [ ] Es sind keine Fremddaten erforderlich

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `demo_a_reference_values`
- `demo_b_reference_values`

## Erwartete Artefakte

- `data/synthetic_fixtures/`
- `tests/unit/`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
