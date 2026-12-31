---
id: BIO-00-01
title: "Projektgerüst mit uv und CPU-CI"
epic: BIO-00
status: ready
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

- [ ] `uv sync --locked` und die Tests laufen in einem frischen Clone
- [ ] Die Domäne importiert keine Anbieter-SDKs
- [ ] Die CI prüft Windows und Ubuntu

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
