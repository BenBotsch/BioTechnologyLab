---
id: BIO-13
title: "Betrieb und Sicherheit"
status: planned
priority: p1
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13 Betrieb und Sicherheit

## Ziel

Betriebsprofile, Bedrohungsmodell, CI/CD und Wiederherstellung sind umgesetzt und nachgewiesen.

## Abnahme

Jedes Risiko des Bedrohungsmodells hat eine Kontrolle mit ausgeführtem Nachweis.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-13-01](../features/BIO-13-01-betriebsprofile-fuer-cpu-und-einzelne-gpu.md) | Betriebsprofile für CPU und einzelne GPU | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-13-02](../features/BIO-13-02-datenklassen-datenschutz-und-telemetrie.md) | Datenklassen, Datenschutz und Telemetrie | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) |
| [BIO-13-03](../features/BIO-13-03-isolierte-verarbeitung-fremder-medien-und-archive.md) | Isolierte Verarbeitung fremder Medien und Archive | [BIO-00-09](../features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) |
| [BIO-13-04](../features/BIO-13-04-integritaet-von-modellartefakten-und-paketen.md) | Integrität von Modellartefakten und Paketen | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-13-05](../features/BIO-13-05-objektbezogene-autorisierung.md) | Objektbezogene Autorisierung | [BIO-11-01](../features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) |
| [BIO-13-06](../features/BIO-13-06-cache-schluessel-und-trennung-der-testdaten.md) | Cache-Schlüssel und Trennung der Testdaten | [BIO-00-10](../features/BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md) |
| [BIO-13-07](../features/BIO-13-07-ci-stufen-fuer-pull-requests.md) | CI-Stufen für Pull Requests | [BIO-00-01](../features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) |
| [BIO-13-08](../features/BIO-13-08-merge-stufe-mit-wheels-image-und-sbom.md) | Merge-Stufe mit Wheels, Image und SBOM | [BIO-13-07](../features/BIO-13-07-ci-stufen-fuer-pull-requests.md) |
| [BIO-13-09](../features/BIO-13-09-geplanter-dev-benchmarklauf.md) | Geplanter Dev-Benchmarklauf | [BIO-13-07](../features/BIO-13-07-ci-stufen-fuer-pull-requests.md), [BIO-12-01](../features/BIO-12-01-suiten-smoke-regression-und-development.md) |
| [BIO-13-10](../features/BIO-13-10-release-und-nachlauf.md) | Release und Nachlauf | [BIO-13-08](../features/BIO-13-08-merge-stufe-mit-wheels-image-und-sbom.md), [BIO-00-11](../features/BIO-00-11-review-und-menschliche-freigabe.md) |
| [BIO-13-11](../features/BIO-13-11-beobachtbarkeit.md) | Beobachtbarkeit | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-13-12](../features/BIO-13-12-wiederholungsregeln-und-wiederherstellung.md) | Wiederholungsregeln und Wiederherstellung | [BIO-00-10](../features/BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md) |
| [BIO-13-13](../features/BIO-13-13-native-inferenz-mit-onnx.md) | Native Inferenz mit ONNX | [BIO-12-06](../features/BIO-12-06-leistungs-und-ressourcenmessung.md) |

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md) und die [Zuordnungstabelle](../traceability.md). Das Epic ist kein Arbeitspaket des [Leitfadens](../../BLUEPRINT.md).
