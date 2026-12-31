---
id: BIO-13-10
title: "Release und Nachlauf"
epic: BIO-13
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-13-08, BIO-00-11]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-10 Release und Nachlauf

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Ein Release wird manuell gestartet und lässt sich zurücknehmen.

## Umfang

- Manueller Start, Ergebnisreview, Artefakt-Attestierung, Changelog und reproduzierbarer Bericht
- Rollback-Test und überprüfbarer Änderungsvorschlag bei Aktualisierungen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Keine vertraulichen Dateien werden automatisch veröffentlicht
- [ ] Kosten- und Laufzeitlimit sind gesetzt
- [ ] Es gibt keine lang lebenden Veröffentlichungstoken

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `rollback_to_previous_artifact`

## Erwartete Artefakte

- `.github/workflows/release.yml`

## Abhängig von

[BIO-13-08](BIO-13-08-merge-stufe-mit-wheels-image-und-sbom.md), [BIO-00-11](BIO-00-11-review-und-menschliche-freigabe.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
