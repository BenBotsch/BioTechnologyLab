---
id: BIO-00-11
title: "Review und menschliche Freigabe"
epic: BIO-00
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-11 Review und menschliche Freigabe

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Keine Veröffentlichung geschieht ohne Prüfung des konkreten Artefakts.

## Umfang

- ProposalStore mit submit, review und supersede
- Zustandsautomat für Entwurf, Prüfung und Veröffentlichung
- ReviewGate für Freigabestatus, Diff und Prüfergebnis prüfen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Eine Änderung des Digests hebt die Freigabe auf
- [ ] Ein Audit-Ereignis enthält keine identifizierenden Werte
- [ ] Das Release ist unveränderlich

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `changed_digest_revokes_review`
- `draft_cannot_be_published`

## Erwartete Artefakte

- `application/review.py`

## Abhängig von

[BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
