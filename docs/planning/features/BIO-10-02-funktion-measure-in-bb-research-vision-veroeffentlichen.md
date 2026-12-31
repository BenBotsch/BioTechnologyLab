---
id: BIO-10-02
title: "Funktion measure in bb-research-vision veröffentlichen"
epic: BIO-10
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-10-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-10-02 Funktion measure in bb-research-vision veröffentlichen

Epic [BIO-10](../epics/BIO-10-gemeinsame-vision-funktionen.md) Gemeinsame Vision-Funktionen

## Ziel

Die generische Messfunktion liegt im ResearchKit-Repo und kennt nur Pixel, Gruppen und Einheiten.

## Umfang

- Vorab-Wheel in beiden Consumer-Suiten
- Changelog, Migration und getrennte Lockfile-PRs

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] SyntheticDataLab verwendet dieselbe Funktion mit identischer Semantik
- [ ] Beide Repos verwenden dieselbe Metrikrevision

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `both_consumers_pass_prerelease`

## Erwartete Artefakte

- Wheel `bb-research-vision`

## Abhängig von

[BIO-10-01](BIO-10-01-szenario-b01-als-vorschlag-an-researchkit.md)

## Quelle

[Fachkapitel](../../architecture/reuse-and-packaging.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Setzt den zweiten Consumer voraus. Das Paket existiert am 31. Dezember 2026 noch nicht.
