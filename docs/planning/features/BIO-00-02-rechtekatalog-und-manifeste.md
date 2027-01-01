---
id: BIO-00-02
title: "Rechtekatalog und Manifeste"
epic: BIO-00
status: review
priority: p0
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2027-01-01
---

# BIO-00-02 Rechtekatalog und Manifeste

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Herkunft und erlaubte Nutzung jedes Datenbestands sind geklärt, bevor er verwendet wird.

## Umfang

- DatasetManifest und SplitManifest nach den [Datenverträgen](../../architecture/data-contracts.md)
- Datenklassen `public`, `synthetic-reviewed`, `restricted` und `sensitive`
- `DATA_CARD.md` und Rechtekatalog

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [x] Unbekannte Herkunft bleibt gesperrt
- [x] Keine Gruppe liegt in verschiedenen Partitionen
- [x] Unbekannte Pflichtfelder und inkompatible Einheiten blockieren den Import

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `unknown_origin_is_blocked`
- `overlapping_group_blocks_split`
- `unknown_required_field_is_rejected`

## Erwartete Artefakte

- `data/manifests/`
- `DATA_CARD.md`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2027-01-01: Umgesetzt sind Rechtekatalog `data/manifests/rights.json`, DatasetManifest und SplitManifest in `domain/manifests.py`, das Lesen der JSON-Dateien in `adapters/local/manifests.py` und `DATA_CARD.md`.
- 2027-01-01: Der Maintainer entschied, das Manifest um das Feld `units` zu ergänzen ([ADR-005](../../adr/ADR-005-units-in-dataset-manifest.md)).
- 2027-01-01: Lokal unter Windows liefen `uv sync --locked`, `ruff check .`, `ruff format --check .` und `mypy` ohne Befund, `pytest` bestand 71 Tests und die Planungsprüfung meldete 0 Probleme. Die CI unter Ubuntu und Windows steht aus, weil noch nicht gepusht wurde.
- 2027-01-01: Das Repository enthält noch keinen Datensatz. In `data/manifests/` liegt deshalb nur der Rechtekatalog mit dem Eintrag `synthetic-demo`.
- 2027-01-01: Grenzen sind, dass `sha256` nicht mit Dateien verglichen und die Quelle nicht abgerufen wird, dass die Zuordnung von Proben zu Gruppen nicht geprüft wird und dass für `restricted` und `sensitive` noch keine Verarbeitungsregeln gelten (BIO-13-02).
- 2027-01-01: Aus der Definition of done treffen CPU-Demo, Modelle, Ergebnisse und Modellkarte noch nicht zu, weil es keine Messung und kein Modell gibt. Eine Migration entfällt, weil es keine frühere Schemaversion gibt.
