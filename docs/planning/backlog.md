# Backlog

Diese Datei listet alle Epics und Features. `BIO-NN` ist ein Arbeitspaket aus Kapitel 10 des [Leitfadens](../BLUEPRINT.md) und bildet hier ein Epic. BIO-11 bis BIO-13 sind zusätzliche Epics für Themen der Kapitel 6 bis 10 ohne eigenes Arbeitspaket. Die [Zuordnungstabelle](traceability.md) zeigt, welches Feature welche Zeile des Leitfadens abdeckt. Die Features `BIO-NN-NN` sind aus den Arbeitspaketen und Fachkapiteln abgeleitet. Nur `BIO-01-01` steht mit dieser ID bereits im Leitfaden. Abhängigkeiten zwischen Features und die Testnamen außerhalb von `BIO-01-01` sind Vorschläge.

`ready` heißt, dass alle Abhängigkeiten erledigt sind. `idea` heißt, dass vor der Planung eine eigene Entscheidung nötig ist. Gültige Status sind `idea`, `planned`, `ready`, `in_progress`, `blocked`, `review`, `done` und `cancelled`.

## [BIO-00](epics/BIO-00-projektgrundlage.md) Projektgrundlage

Projekt, Rechtekatalog, CPU-Fixture, Kommandozeile und Modultests bilden die Grundlage aller weiteren Arbeitspakete.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-00-01](features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md) | Projektgerüst mit uv und CPU-CI | review | p0 | keine |
| [BIO-00-02](features/BIO-00-02-rechtekatalog-und-manifeste.md) | Rechtekatalog und Manifeste | planned | p0 | BIO-00-01 |
| [BIO-00-03](features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) | Synthetische CPU-Fixtures aus den eingebetteten Beispielen | planned | p0 | BIO-00-01 |
| [BIO-00-04](features/BIO-00-04-kommandozeile-und-modultests.md) | Kommandozeile und Modultests | planned | p0 | BIO-00-03 |
| [BIO-00-05](features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) | Messwerte, Predictions und Laufzustände speichern | planned | p0 | BIO-00-02, BIO-00-04 |
| [BIO-00-06](features/BIO-00-06-berichtsvorlage-als-statisches-html.md) | Berichtsvorlage als statisches HTML | planned | p0 | BIO-00-05 |
| [BIO-00-07](features/BIO-00-07-domaenenobjekte-der-beobachtung.md) | Domänenobjekte der Beobachtung | planned | p1 | BIO-00-02 |
| [BIO-00-08](features/BIO-00-08-gemeinsames-datenmodell-der-studienlaeufe.md) | Gemeinsames Datenmodell der Studienläufe | planned | p1 | BIO-00-05 |
| [BIO-00-09](features/BIO-00-09-stabile-ports-und-entwicklungsvertraege.md) | Stabile Ports und Entwicklungsverträge | planned | p1 | BIO-00-04 |
| [BIO-00-10](features/BIO-00-10-artefaktspeicher-und-unveraenderliche-pipeline.md) | Artefaktspeicher und unveränderliche Pipeline | planned | p1 | BIO-00-09 |
| [BIO-00-11](features/BIO-00-11-review-und-menschliche-freigabe.md) | Review und menschliche Freigabe | planned | p1 | BIO-00-05 |
| [BIO-00-12](features/BIO-00-12-import-fremder-ergebnisse-mit-quarantaene.md) | Import fremder Ergebnisse mit Quarantäne | planned | p2 | BIO-00-10 |
| [BIO-00-13](features/BIO-00-13-plugins-ueber-entry-points-und-freigegebenen-katalog.md) | Plugins über Entry Points und freigegebenen Katalog | planned | p2 | BIO-00-09 |
| [BIO-00-14](features/BIO-00-14-paketbezug-versionsregeln-und-offline-installation.md) | Paketbezug, Versionsregeln und Offline-Installation | planned | p2 | BIO-00-01 |
| [BIO-00-15](features/BIO-00-15-shadow-mode-und-feature-flag.md) | Shadow Mode und Feature Flag | planned | p2 | BIO-00-08 |
| [BIO-00-16](features/BIO-00-16-transactional-outbox-fuer-asynchronen-betrieb.md) | Transactional Outbox für asynchronen Betrieb | idea | p3 | BIO-11-01 |
| [BIO-00-17](features/BIO-00-17-wiederverwendung-aus-dem-portfolio-pruefen.md) | Wiederverwendung aus dem Portfolio prüfen | planned | p1 | BIO-00-01 |

## [BIO-01](epics/BIO-01-blattsegmentierung-und-zaehlung.md) Blattsegmentierung und Zählung

Von Einzelbildern zu belastbaren Messungen. Kleine nachvollziehbare Verfahren werden bei einem Wechsel der Aufnahmebedingungen mit größeren vortrainierten Modellen verglichen.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-01-01](features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md) | Separate foreground agreement from visible instance counting | planned | p0 | BIO-00-03 |
| [BIO-01-02](features/BIO-01-02-datenzulassung-und-gruppierte-splits.md) | Datenzulassung und gruppierte Splits | planned | p0 | BIO-00-02 |
| [BIO-01-03](features/BIO-01-03-klassische-baselines-p0-bis-p2.md) | Klassische Baselines P0 bis P2 | planned | p0 | BIO-01-01, BIO-01-02 |
| [BIO-01-04](features/BIO-01-04-instanz-matching-und-zaehlmetriken.md) | Instanz-Matching und Zählmetriken | planned | p0 | BIO-01-01 |
| [BIO-01-05](features/BIO-01-05-kalibrierung-und-projektionsflaeche.md) | Kalibrierung und Projektionsfläche | planned | p0 | BIO-01-01 |
| [BIO-01-06](features/BIO-01-06-gelernte-modelle-p3-und-p4.md) | Gelernte Modelle P3 und P4 | planned | p0 | BIO-01-03, BIO-01-04 |
| [BIO-01-07](features/BIO-01-07-vortrainierter-encoder-und-interaktive-spur-p5.md) | Vortrainierter Encoder und interaktive Spur P5 | planned | p0 | BIO-01-06 |
| [BIO-01-08](features/BIO-01-08-studie-leafcount-01-und-domaenenwechsel.md) | Studie LeafCount-01 und Domänenwechsel | planned | p0 | BIO-01-03, BIO-01-04, BIO-00-05 |
| [BIO-01-09](features/BIO-01-09-vergleichsansicht-plantvision.md) | Vergleichsansicht PlantVision | planned | p0 | BIO-01-04, BIO-00-06 |
| [BIO-01-10](features/BIO-01-10-annotationen-und-inter-annotator-abweichung.md) | Annotationen und Inter-Annotator-Abweichung | planned | p2 | BIO-01-02 |

## [BIO-02](epics/BIO-02-zeitverlaeufe-und-3d-punktwolken.md) Zeitverläufe und 3D-Punktwolken

Wiederholte Aufnahmen derselben Pflanze werden als Längsschnitt und als 3D-Punktwolke ausgewertet.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-02-01](features/BIO-02-01-wachstumsraten-aus-wiederholungsmessungen.md) | Wachstumsraten aus Wiederholungsmessungen | planned | p2 | BIO-01-05 |
| [BIO-02-02](features/BIO-02-02-prognose-ohne-zukuenftige-messwerte.md) | Prognose ohne zukünftige Messwerte | planned | p2 | BIO-02-01 |
| [BIO-02-03](features/BIO-02-03-3d-punktwolken-von-arabidopsis.md) | 3D-Punktwolken von Arabidopsis | planned | p2 | BIO-02-01 |
| [BIO-02-04](features/BIO-02-04-ansicht-growth-explorer.md) | Ansicht Growth Explorer | planned | p2 | BIO-02-02, BIO-11-03 |

## [BIO-03](epics/BIO-03-holztexturen-und-mikroskopie.md) Holztexturen und Mikroskopie

Geprüft wird, wie stark Gerät und Präparation die Bildklassifikation von Holzgewebe beeinflussen.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-03-01](features/BIO-03-01-import-der-forest-species-database.md) | Import der Forest Species Database | planned | p2 | BIO-00-02 |
| [BIO-03-02](features/BIO-03-02-klassische-texturbaselines-mit-kontrollvariante.md) | Klassische Texturbaselines mit Kontrollvariante | planned | p2 | BIO-03-01 |
| [BIO-03-03](features/BIO-03-03-moderne-encoder-und-few-shot-studie.md) | Moderne Encoder und Few-Shot-Studie | planned | p2 | BIO-03-02 |
| [BIO-03-04](features/BIO-03-04-auswertung-nach-art-und-gattung-mit-abweisung.md) | Auswertung nach Art und Gattung mit Abweisung | planned | p2 | BIO-03-02 |

## [BIO-04](epics/BIO-04-wildlife-und-bioakustik.md) Wildlife und Bioakustik

Bild- und Audiodaten zur Biodiversität werden unter Verteilungswechsel ausgewertet und sensible Arten geschützt.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-04-01](features/BIO-04-01-schutz-sensibler-standorte-im-export.md) | Schutz sensibler Standorte im Export | planned | p2 | BIO-00-02 |
| [BIO-04-02](features/BIO-04-02-wildtierbilder-mit-bioclip-2.md) | Wildtierbilder mit BioCLIP 2 | planned | p2 | BIO-04-01 |
| [BIO-04-03](features/BIO-04-03-vogelstimmen.md) | Vogelstimmen | planned | p2 | BIO-04-01 |
| [BIO-04-04](features/BIO-04-04-verteilungswechsel-und-beobachtungsabdeckung.md) | Verteilungswechsel und Beobachtungsabdeckung | planned | p2 | BIO-04-02, BIO-04-03 |
| [BIO-04-05](features/BIO-04-05-ansicht-biodiversity.md) | Ansicht Biodiversity | planned | p2 | BIO-04-04, BIO-11-03 |

## [BIO-05](epics/BIO-05-gewaesserbeobachtung.md) Gewässerbeobachtung

Chlorophyll-a-Schätzungen aus Fernerkundung werden nur gegen unabhängige Referenzen bewertet.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-05-01](features/BIO-05-01-datenabdeckung-und-wolkenmasken-fuer-den-yliki-see.md) | Datenabdeckung und Wolkenmasken für den Yliki-See | planned | p2 | BIO-00-02 |
| [BIO-05-02](features/BIO-05-02-chlorophyll-a-regression-mit-zugeordneten-referenzen.md) | Chlorophyll-a-Regression mit zugeordneten Referenzen | idea | p2 | BIO-05-01 |
| [BIO-05-03](features/BIO-05-03-unsicherheit-und-transferbericht.md) | Unsicherheit und Transferbericht | idea | p2 | BIO-05-02 |

## [BIO-06](epics/BIO-06-werkstoffserien-und-uebertragbarkeit.md) Werkstoffserien und Übertragbarkeit

Geprüft wird, wie gut sich Struktur-Eigenschafts-Modelle auf andere Prüfserien übertragen.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-06-01](features/BIO-06-01-parser-fuer-pruefserien-von-buchenfurnier.md) | Parser für Prüfserien von Buchenfurnier | planned | p2 | BIO-00-02 |
| [BIO-06-02](features/BIO-06-02-merkmale-und-referenzregression.md) | Merkmale und Referenzregression | planned | p2 | BIO-06-01 |
| [BIO-06-03](features/BIO-06-03-transfermodelle-und-lernkurven.md) | Transfermodelle und Lernkurven | planned | p2 | BIO-06-02 |
| [BIO-06-04](features/BIO-06-04-leakage-test-fuer-die-fruehprognose.md) | Leakage-Test für die Frühprognose | planned | p2 | BIO-06-03 |

## [BIO-07](epics/BIO-07-lebenszyklusvergleich.md) Lebenszyklusvergleich

Geprüft wird, welches Material dieselbe Funktion mit geringerer Belastung erfüllt.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-07-01](features/BIO-07-01-szenariomodell-mit-referenzbeispiel.md) | Szenariomodell mit Referenzbeispiel | planned | p1 | BIO-00-03 |
| [BIO-07-02](features/BIO-07-02-sensitivitaet-und-monte-carlo.md) | Sensitivität und Monte-Carlo | planned | p1 | BIO-07-01 |
| [BIO-07-03](features/BIO-07-03-openlca-modellierung-und-biooekonomie-kontext.md) | openLCA-Modellierung und Bioökonomie-Kontext | planned | p1 | BIO-07-01 |
| [BIO-07-04](features/BIO-07-04-ansicht-materials.md) | Ansicht Materials | planned | p1 | BIO-07-02, BIO-06-02, BIO-11-03 |

## [BIO-08](epics/BIO-08-kontroversen-und-evidenzgraph.md) Kontroversen und Evidenzgraph

Geprüft wird, was belegt und was umstritten ist. Quellen, Methodenunterschiede, Gegenbelege und offene Fragen werden sichtbar.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-08-01](features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) | Datenmodell für Behauptungen und Studienfamilien | planned | p1 | BIO-00-05 |
| [BIO-08-02](features/BIO-08-02-quellenadapter-fuer-studienmetadaten.md) | Quellenadapter für Studienmetadaten | planned | p1 | BIO-08-01 |
| [BIO-08-03](features/BIO-08-03-erstes-dossier-zu-biobasierten-verpackungen.md) | Erstes Dossier zu biobasierten Verpackungen | planned | p1 | BIO-07-01, BIO-08-01 |
| [BIO-08-04](features/BIO-08-04-retrieval-vergleich.md) | Retrieval-Vergleich | planned | p1 | BIO-08-02 |
| [BIO-08-05](features/BIO-08-05-zusammenfassung-vergleichbarer-schaetzer.md) | Zusammenfassung vergleichbarer Schätzer | planned | p1 | BIO-08-01 |
| [BIO-08-06](features/BIO-08-06-weitere-dossiers-aus-dem-katalog.md) | Weitere Dossiers aus dem Katalog | idea | p1 | BIO-08-03 |
| [BIO-08-07](features/BIO-08-07-ansicht-evidence-explorer.md) | Ansicht Evidence Explorer | planned | p1 | BIO-08-03, BIO-11-03 |
| [BIO-08-08](features/BIO-08-08-historischer-zeitstrahl.md) | Historischer Zeitstrahl | planned | p2 | BIO-08-01 |
| [BIO-08-09](features/BIO-08-09-evidenzmatrix-und-studienueberblicke-aus-der-fachlandkarte.md) | Evidenzmatrix und Studienüberblicke aus der Fachlandkarte | idea | p3 | BIO-08-03 |

## [BIO-09](epics/BIO-09-studienmetadaten-und-replikationsaudit.md) Studienmetadaten und Replikationsaudit

Studiendesign und publizierte Aggregatmerkmale aus Omics und medizinischer Forschung werden auf Reproduzierbarkeit geprüft.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-09-01](features/BIO-09-01-gepruefte-metadatenausschnitte-und-feldzustaende.md) | Geprüfte Metadatenausschnitte und Feldzustände | planned | p2 | BIO-08-01 |
| [BIO-09-02](features/BIO-09-02-extraktionsverfahren-im-vergleich.md) | Extraktionsverfahren im Vergleich | planned | p2 | BIO-09-01 |
| [BIO-09-03](features/BIO-09-03-replikationsaudit.md) | Replikationsaudit | planned | p2 | BIO-09-02 |

## [BIO-10](epics/BIO-10-gemeinsame-vision-funktionen.md) Gemeinsame Vision-Funktionen

Generische Maskenfunktionen werden freigegeben, sobald ein zweiter Consumer sie mit identischer Semantik verwendet.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-10-01](features/BIO-10-01-szenario-b01-als-vorschlag-an-researchkit.md) | Szenario B01 als Vorschlag an ResearchKit | planned | p2 | BIO-01-01 |
| [BIO-10-02](features/BIO-10-02-funktion-measure-in-bb-research-vision-veroeffentlichen.md) | Funktion measure in bb-research-vision veröffentlichen | planned | p2 | BIO-10-01 |
| [BIO-10-03](features/BIO-10-03-rollback-demonstrieren.md) | Rollback demonstrieren | planned | p2 | BIO-10-02 |

## [BIO-11](epics/BIO-11-plattform-und-oberflaeche.md) Plattform und Oberfläche

Dieselben Anwendungsfälle sind über HTTP-API, MCP und Web-Oberfläche erreichbar.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-11-01](features/BIO-11-01-http-api-fuer-laeufe-und-vergleiche.md) | HTTP-API für Läufe und Vergleiche | planned | p2 | BIO-00-08 |
| [BIO-11-02](features/BIO-11-02-mcp-werkzeuge-zum-lesen-und-vergleichen.md) | MCP-Werkzeuge zum Lesen und Vergleichen | planned | p2 | BIO-11-01 |
| [BIO-11-03](features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) | Web-Oberfläche als Grundgerüst | planned | p2 | BIO-11-01 |
| [BIO-11-04](features/BIO-11-04-ansicht-benchmark.md) | Ansicht Benchmark | planned | p2 | BIO-11-03, BIO-12-04 |
| [BIO-11-05](features/BIO-11-05-teamprofil-und-skalierung.md) | Teamprofil und Skalierung | idea | p3 | BIO-11-01 |
| [BIO-11-06](features/BIO-11-06-importoberflaeche-fuer-weitere-datenquellen.md) | Importoberfläche für weitere Datenquellen | idea | p3 | BIO-11-03 |

## [BIO-12](epics/BIO-12-benchmarking-und-aktualisierung.md) Benchmarking und Aktualisierung

Vergleiche sind fair, statistisch belastbar und bleiben bei neuen Daten und Verfahren nachvollziehbar.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-12-01](features/BIO-12-01-suiten-smoke-regression-und-development.md) | Suiten smoke, regression und development | planned | p1 | BIO-00-04 |
| [BIO-12-02](features/BIO-12-02-release-holdout-und-externer-test.md) | Release-Holdout und externer Test | planned | p2 | BIO-12-01 |
| [BIO-12-03](features/BIO-12-03-protokoll-einfrieren-und-budget-festlegen.md) | Protokoll einfrieren und Budget festlegen | planned | p1 | BIO-00-08 |
| [BIO-12-04](features/BIO-12-04-gepaarte-statistik-und-fehlerquoten.md) | Gepaarte Statistik und Fehlerquoten | planned | p1 | BIO-00-08 |
| [BIO-12-05](features/BIO-12-05-kalibrierung-und-unsicherheit.md) | Kalibrierung und Unsicherheit | planned | p2 | BIO-12-04 |
| [BIO-12-06](features/BIO-12-06-leistungs-und-ressourcenmessung.md) | Leistungs- und Ressourcenmessung | planned | p1 | BIO-00-09 |
| [BIO-12-07](features/BIO-12-07-ablauf-fuer-neue-verfahren.md) | Ablauf für neue Verfahren | planned | p2 | BIO-12-01, BIO-12-03 |
| [BIO-12-08](features/BIO-12-08-literaturregister-und-monatliche-sichtung.md) | Literaturregister und monatliche Sichtung | planned | p2 | BIO-00-02 |

## [BIO-13](epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

Betriebsprofile, Bedrohungsmodell, CI/CD und Wiederherstellung sind umgesetzt und nachgewiesen.

| Feature | Titel | Status | Priorität | Abhängig von |
|---|---|---|---|---|
| [BIO-13-01](features/BIO-13-01-betriebsprofile-fuer-cpu-und-einzelne-gpu.md) | Betriebsprofile für CPU und einzelne GPU | planned | p1 | BIO-00-01 |
| [BIO-13-02](features/BIO-13-02-datenklassen-datenschutz-und-telemetrie.md) | Datenklassen, Datenschutz und Telemetrie | planned | p1 | BIO-00-02 |
| [BIO-13-03](features/BIO-13-03-isolierte-verarbeitung-fremder-medien-und-archive.md) | Isolierte Verarbeitung fremder Medien und Archive | planned | p2 | BIO-00-09 |
| [BIO-13-04](features/BIO-13-04-integritaet-von-modellartefakten-und-paketen.md) | Integrität von Modellartefakten und Paketen | planned | p1 | BIO-00-01 |
| [BIO-13-05](features/BIO-13-05-objektbezogene-autorisierung.md) | Objektbezogene Autorisierung | idea | p3 | BIO-11-01 |
| [BIO-13-06](features/BIO-13-06-cache-schluessel-und-trennung-der-testdaten.md) | Cache-Schlüssel und Trennung der Testdaten | planned | p1 | BIO-00-10 |
| [BIO-13-07](features/BIO-13-07-ci-stufen-fuer-pull-requests.md) | CI-Stufen für Pull Requests | planned | p1 | BIO-00-01 |
| [BIO-13-08](features/BIO-13-08-merge-stufe-mit-wheels-image-und-sbom.md) | Merge-Stufe mit Wheels, Image und SBOM | planned | p2 | BIO-13-07 |
| [BIO-13-09](features/BIO-13-09-geplanter-dev-benchmarklauf.md) | Geplanter Dev-Benchmarklauf | planned | p2 | BIO-13-07, BIO-12-01 |
| [BIO-13-10](features/BIO-13-10-release-und-nachlauf.md) | Release und Nachlauf | planned | p2 | BIO-13-08, BIO-00-11 |
| [BIO-13-11](features/BIO-13-11-beobachtbarkeit.md) | Beobachtbarkeit | planned | p2 | BIO-00-05 |
| [BIO-13-12](features/BIO-13-12-wiederholungsregeln-und-wiederherstellung.md) | Wiederholungsregeln und Wiederherstellung | planned | p2 | BIO-00-10 |
| [BIO-13-13](features/BIO-13-13-native-inferenz-mit-onnx.md) | Native Inferenz mit ONNX | idea | p3 | BIO-12-06 |
