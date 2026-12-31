---
id: BIO-00-01
title: "Projektgerüst mit uv und CPU-CI"
epic: BIO-00
status: done
priority: p0
owner: unassigned
depends_on: []
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-01 Projektgerüst mit uv und CPU-CI

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Ein frischer Clone baut und testet das Paket unter Windows und Linux ohne externe Dienste.

## Umfang

- `pyproject.toml` und `uv.lock` für Python 3.12 bis unter 3.14
- Paket `src/biotechnologylab/` als modularer Monolith, Module entstehen erst bei Umsetzung
- CI mit Formatierung, Lint, Typen, Importgrenzen und Tests, Actions auf vollständige Commit-SHAs fixiert und `contents: read` als Standard
- `README.md` auf Englisch, `AGENTS.md`, `SECURITY.md`, `CITATION.cff`

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [x] `uv sync --locked` und die Tests laufen in einem frischen Clone
- [x] Die Domäne importiert keine Anbieter-SDKs
- [x] Die CI prüft Windows und Ubuntu

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `wheel_install_smoke`
- `import_boundaries`

## Erwartete Artefakte

- `pyproject.toml`
- `uv.lock`
- `.github/workflows/ci.yml`

## Abhängig von

keine

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Die Wahl der Lizenz trifft der Maintainer.
- 2026-12-31: Gerüst umgesetzt und die MIT-Lizenz nach Wahl des Maintainers ergänzt.
- 2026-12-31: Unter Windows liefen `uv sync --locked`, `ruff check .`, `ruff format --check .` und `mypy` ohne Befund. `pytest` bestand 14 Tests mit Python 3.12 und 3.13, mit 3.12 auch in einem frischen Clone. `pip-audit` meldete keine bekannte Schwachstelle und `actionlint` keinen Fehler.
- 2026-12-31: Offen ist der Lauf der CI unter Ubuntu und Windows. Er beginnt erst mit einem Push.
- 2026-12-31: Die Importprüfung wertet nur `import`-Anweisungen aus und erkennt kein dynamisches Laden. Eine Schicht `domain` gibt es noch nicht, die Regel ist mit künstlichen Verstößen getestet.
- 2026-12-31: Aus der Definition of done treffen CPU-Demo, Daten, Modelle, Ergebnisse, Datenkarte und Modellkarte noch nicht zu, weil das Paket keine Funktion hat. ResearchKit ist noch keine Abhängigkeit, weil es kein Release gibt.
- 2026-12-31: Der [CI-Lauf 53023389969](https://github.com/BenBotsch/BioTechnologyLab/actions/runs/53023389969) zu Commit `0e74127` war unter `ubuntu-24.04` und `windows-2025` erfolgreich. Damit sind die Abnahmekriterien erfüllt.
