---
id: BIO-00-04
title: "Kommandozeile und Modultests"
epic: BIO-00
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-03]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-04 Kommandozeile und Modultests

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Die Demos und Messungen sind lokal über eine CLI aufrufbar.

## Umfang

- `apps/cli`
- Composition Root in `bootstrap/`, nur dort entstehen konkrete Clients
- Unit-, Property- und Vertragstests

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Jede Demo läuft ohne privaten Schlüssel und ohne externe Dienste
- [ ] Derselbe Vertragstest läuft mit Fake und echtem Adapter

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `cli_runs_offline`
- `adapter_contract_fake_and_real`

## Erwartete Artefakte

- `apps/cli/`
- `tests/`

## Abhängig von

[BIO-00-03](BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
