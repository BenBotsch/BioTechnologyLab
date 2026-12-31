---
id: BIO-00
title: "Projektgrundlage"
status: in_progress
priority: p0
depends_on: []
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-00 Projektgrundlage

## Ziel

Projekt, Rechtekatalog, CPU-Fixture, Kommandozeile und Modultests bilden die Grundlage aller weiteren Arbeitspakete.

## Abnahme

Keine Fremddaten sind für den ersten Test erforderlich.

## Abhängig von

keine

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) | Projektgerüst mit uv und CPU-CI | keine |
| [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) | Rechtekatalog und Manifeste | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) | Synthetische CPU-Fixtures aus den eingebetteten Beispielen | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) | Kommandozeile und Modultests | [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) |
| [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) | Messwerte, Predictions und Laufzustände speichern | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md), [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) |
| [BIO-00-06](../features/BIO-00-06-berichtsvorlage-als-statisches-html.md) | Berichtsvorlage als statisches HTML | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-00-07](../features/BIO-00-07-domaenenobjekte-der-beobachtung.md) | Domänenobjekte der Beobachtung | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) |
| [BIO-00-08](../features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) | Gemeinsames Datenmodell der Studienläufe | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-00-09](../features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) | Stabile Ports und Entwicklungsverträge | [BIO-00-04](../features/BIO-00-04-kommandozeile-und-modultests.md) |
| [BIO-00-10](../features/BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md) | Artefaktspeicher und unveränderliche Pipeline | [BIO-00-09](../features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) |
| [BIO-00-11](../features/BIO-00-11-review-und-menschliche-freigabe.md) | Review und menschliche Freigabe | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-00-12](../features/BIO-00-12-import-fremder-ergebnisse-mit-quarantaene.md) | Import fremder Ergebnisse mit Quarantäne | [BIO-00-10](../features/BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md) |
| [BIO-00-13](../features/BIO-00-13-plugins-ueber-entry-points-und-freigegebenen-katalog.md) | Plugins über Entry Points und freigegebenen Katalog | [BIO-00-09](../features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) |
| [BIO-00-14](../features/BIO-00-14-paketbezug-versionsregeln-und-offline-installation.md) | Paketbezug, Versionsregeln und Offline-Installation | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-00-15](../features/BIO-00-15-shadow-mode-und-feature-flag.md) | Shadow Mode und Feature Flag | [BIO-00-08](../features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) |
| [BIO-00-16](../features/BIO-00-16-transactional-outbox-fuer-asynchronen-betrieb.md) | Transactional Outbox für asynchronen Betrieb | [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) |
| [BIO-00-17](../features/BIO-00-17-wiederverwendung-aus-dem-portfolio-pruefen.md) | Wiederverwendung aus dem Portfolio prüfen | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |

## Quelle

[Fachkapitel](../../architecture/overview.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
