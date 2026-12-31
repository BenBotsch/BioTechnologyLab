---
id: BIO-06-01
title: "Parser für Prüfserien von Buchenfurnier"
epic: BIO-06
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-06-01 Parser für Prüfserien von Buchenfurnier

Epic [BIO-06](../epics/BIO-06-werkstoffserien-und-uebertragbarkeit.md) Werkstoffserien und Übertragbarkeit

## Ziel

Die 402 Dateien in 20 Prüfserien werden mit eindeutigen Einheiten gelesen.

## Umfang

- Einheitliche Kanalnamen, SI-Konvertierung und dokumentierte Vorzeichen
- Zuordnung von Serie, Proben-ID, Geometrie, Belastungsart, Feuchte und Messkanälen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine unbekannte Einheit blockiert die Berechnung
- [ ] Eine Datei gilt nicht automatisch als unabhängige Probe
- [ ] Aus Furnierwerten wird keine Verbundeigenschaft behauptet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `unknown_unit_blocks_calculation`
- `missing_geometry_limits_to_force_and_travel`

## Erwartete Artefakte

- `adapters/local/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
