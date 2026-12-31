---
id: BIO-00-12
title: "Import fremder Ergebnisse mit Quarantäne"
epic: BIO-00
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-10]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00-12 Import fremder Ergebnisse mit Quarantäne

Epic [BIO-00](../epics/BIO-00-projektgrundlage.md) Projektgrundlage

## Ziel

Ergebnisse anderer Repos werden erst nach Prüfung übernommen.

## Umfang

- Versionsmanifest mit Ursprungsrepo, Commit, Release, Medientyp, Schema, Hash, Rechteklasse und Elternobjekten
- Quarantäne und lokale Zielverzeichnisse

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Größe, Prüfsumme, Herausgeber, Format, Nutzungsrecht, Zeit und Split sind vor dem Import geprüft
- [ ] Ein Hash allein gilt nicht als Herkunftsnachweis

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `corrupt_artifact_is_rejected`
- `unknown_publisher_is_rejected`

## Erwartete Artefakte

- `data/manifests/`

## Abhängig von

[BIO-00-10](BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md)

## Quelle

[Fachkapitel](../../architecture/overview.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
