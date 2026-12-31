---
id: BIO-00-05
title: "Messwerte, Predictions und Laufzustände speichern"
epic: BIO-00
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-02, BIO-00-04]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-05 Messwerte, Predictions und Laufzustände speichern

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Ergebnisse sind versioniert, prüfbar und unterscheiden fehlende Werte von Nullwerten.

## Umfang

- Metrikschema mit den Zuständen `ok`, `undefined` und `failed`
- Tabellen `runs` und `predictions` in SQLite oder JSONL
- Zustandsautomat von Entwurf bis Veröffentlichung
- Zuerst prüfen, welche Verträge aus `bb-research-contracts` wiederverwendet werden

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ein fehlender Wert hat einen Grund und wird nie als Null gespeichert
- [ ] Ein ungültiger Zustandsübergang schlägt fehl
- [ ] Doppelte Ausführung hinterlässt genau ein finales Ergebnis

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `metric_schema_valid_and_invalid`
- `invalid_state_transition_fails`
- `duplicate_delivery_is_idempotent`

## Erwartete Artefakte

- `schemas/`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md), [BIO-00-04](BIO-00-04-kommandozeile-und-modultests.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
