---
id: BIO-00-13
title: "Plugins über Entry Points und freigegebenen Katalog"
epic: BIO-00
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-09]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-13 Plugins über Entry Points und freigegebenen Katalog

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Erweiterungen werden entdeckt, aber nur freigegeben geladen.

## Umfang

- PyPA Entry Points
- Abgleich mit freigegebenem Katalog
- ONNX, FMUs und native Pakete als potenziell ausführbar behandeln

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Aus einem Datenmanifest wird kein Python-Modul importiert
- [ ] Ein nicht freigegebenes Plugin wird nicht geladen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `unlisted_plugin_is_not_loaded`
- `manifest_cannot_import_module`

## Erwartete Artefakte

- `bootstrap/`

## Abhängig von

[BIO-00-09](BIO-00-09-stabile-ports-und-entwicklungsvertraege.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
