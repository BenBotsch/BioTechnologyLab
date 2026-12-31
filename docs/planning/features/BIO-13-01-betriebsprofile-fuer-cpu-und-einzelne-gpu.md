---
id: BIO-13-01
title: "Betriebsprofile für CPU und einzelne GPU"
epic: BIO-13
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-01 Betriebsprofile für CPU und einzelne GPU

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Jede Demo läuft lokal und die Grenzen der 8-GB-Karte sind gemessen.

## Umfang

- CPU-Profil mit Python 3.12, uv und JSONL oder SQLite
- GPU-Profil für Quadro RTX 4000 und RTX 3050 einzeln
- pathlib, UTF-8 und UTC

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] CPU-Vertragstests laufen unter Windows und Ubuntu
- [ ] Ein OOM bleibt als Ressourcenfehler sichtbar
- [ ] GPU-Leistung wird nur innerhalb einer Rechnerklasse verglichen

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `paths_work_on_windows_and_linux`

## Erwartete Artefakte

- `docs/architecture/`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
