---
id: BIO-00-14
title: "Paketbezug, Versionsregeln und Offline-Installation"
epic: BIO-00
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-14 Paketbezug, Versionsregeln und Offline-Installation

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Gemeinsame Komponenten kommen aus veröffentlichten und eingefrorenen Paketen.

## Umfang

- Explizite Paketquelle und Lockfile
- Workspace-Override nur während lokaler Entwicklung
- Geprüfter lokaler Wheelbestand für Offline-Installation
- C++ nur über versioniertes Conan-Paket und CMake-Target
- Downloadlink, DOI falls vorhanden, Lizenz und Rückverweis

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Abhängigkeiten vor 1.0 sind auf unterstützte Minor-Versionen begrenzt
- [ ] Ein neues Major-Schema wird nur über einen geprüften Migrationsadapter gelesen
- [ ] Die Installation gelingt in einer frischen Umgebung unter Windows und Linux

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `install_in_fresh_environment`
- `unknown_major_schema_is_blocked`

## Erwartete Artefakte

- `uv.lock`

## Abhängig von

[BIO-00-01](BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
