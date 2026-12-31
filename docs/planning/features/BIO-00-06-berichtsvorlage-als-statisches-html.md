---
id: BIO-00-06
title: "Berichtsvorlage als statisches HTML"
epic: BIO-00
status: planned
priority: p0
owner: unassigned
depends_on: [BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-06 Berichtsvorlage als statisches HTML

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Der erste Release zeigt Ergebnisse in einem statischen Bericht mit lokalen Abbildungen.

## Umfang

- Berichtsvorlage nach dem [Releasebericht](../../research/report-template.md)
- `Publisher.stage` erzeugt eine redigierte Vorschau
- Abbildungen mit FigureKit

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Ungemessene Werte erscheinen als ungemessen
- [ ] Die Veröffentlichung ist eine menschlich freizugebende Aktion
- [ ] Eine Änderung am Artefakt hebt die Freigabe auf

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `report_marks_unmeasured`
- `changed_digest_revokes_review`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
