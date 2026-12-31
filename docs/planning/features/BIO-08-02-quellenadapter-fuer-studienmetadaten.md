---
id: BIO-08-02
title: "Quellenadapter für Studienmetadaten"
epic: BIO-08
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-08-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-08-02 Quellenadapter für Studienmetadaten

Epic [BIO-08](../epics/BIO-08-kontroversen-und-evidenzgraph.md) Kontroversen und Evidenzgraph

## Ziel

Metadaten kommen versioniert aus öffentlichen Quellen.

## Umfang

- BioStudies, ClinicalTrials.gov und OpenAlex
- `EvidenceProvider.search(query, as_of)` liefert versionierte Fundstellen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Nur erforderliche Metadaten, zulässige Texte und Aggregate werden verarbeitet
- [ ] Eine Registrierung gilt nicht als Wirksamkeitsnachweis
- [ ] Ein fehlender Rückzugsvermerk gilt nicht als Fehlerfreiheit
- [ ] Anweisungen in Quellen ändern keine Berechtigung

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `adapter_contract_fake_and_real`
- `instruction_in_source_changes_nothing`

## Erwartete Artefakte

- `adapters/openalex/`

## Abhängig von

[BIO-08-01](BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md)

## Quelle

[Fachkapitel](../../research/bioevidence.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
