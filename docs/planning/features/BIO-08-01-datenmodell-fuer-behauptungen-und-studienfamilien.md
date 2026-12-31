---
id: BIO-08-01
title: "Datenmodell für Behauptungen und Studienfamilien"
epic: BIO-08
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-08-01 Datenmodell für Behauptungen und Studienfamilien

Epic [BIO-08](../epics/BIO-08-kontroversen-und-evidenzgraph.md) Kontroversen und Evidenzgraph

## Ziel

Aussagen, Belege und Gegenbelege sind getrennt und prüfbar erfasst.

## Umfang

- EvidenceClaim und StudyFamily
- Eigene Felder für empirische Behauptung, normative Position, Rechtsraum und Unsicherheit
- Kanten `berichtet über`, `verwendet dieselbe Kohorte`, `korrigiert`, `widerspricht` und `bestätigt unter Bedingung`

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Keine bestätigte Aussage ohne prüfbare Quelle
- [ ] Preprint und Journalartikel zählen einmal
- [ ] Die Existenz einer Fundstelle und ihre Tragfähigkeit werden getrennt bewertet

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `claim_without_source_stays_open`
- `preprint_and_article_count_once`

## Erwartete Artefakte

- `domain/evidence/`

## Abhängig von

[BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../research/bioevidence.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
