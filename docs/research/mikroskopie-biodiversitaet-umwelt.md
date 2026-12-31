# Mikroskopie, Biodiversität und Umwelt

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 181 bis 222. Stand der Quelle: 31. Dezember 2026.

## BIO-03 · WoodMicroscopy

Die [Forest Species Database](https://zenodo.org/records/10214312) enthält 2.240 Mikroskopiebilder aus 112 Holzarten. Die Quelle nennt nichtkommerzielle Forschung und Zitierpflicht. Daher liegen im öffentlichen Git-Repo nur synthetische Texturbeispiele, Importbeschreibungen, Prüfsummen und erlaubte aggregierte Ergebnisse. Eine spätere kommerzielle Nutzung separat klären.

- **Klassisch.** Grauwert-Kookkurrenzmatrix, Local Binary Patterns, Gabor-Filter, HOG und lineare SVM. Eine Variante ausschließlich mit Farbe und Hintergrund dient der Kontrolle auf Aufnahmeeffekte.
- **Modern.** ResNet18, ConvNeXt-Tiny und eingefrorene DINO-Merkmale mit linearem Klassifikator. Eine zusätzliche Few-Shot-Studie trennt bekannte und unbekannte Arten. Ein niedriger maximaler Klassenscore allein ist kein verlässlicher Neuheitsnachweis.
- **Datenkontrolle.** Objektträger, Probe und alle Ausschnitte gruppieren. Sind Quellproben nicht identifizierbar, nur Generalisierung auf Bilder beanspruchen. Gleiche Scanränder dürfen kein trivialer Klassenschlüssel sein.
- **Bewertung.** Macro-F1, ausgewogene Genauigkeit, Recall nach Klasse und Konfusionsmatrix auf Arten- und Gattungsebene. Bei abgewiesenen Beispielen zusätzlich Abdeckung und Fehlerquote der akzeptierten Fälle ausweisen.
- **Werkzeuge.** Fiji/ImageJ für manuelle Kontrolle, napari für Ebenenansicht, scikit-image für klassische Baselines. [OME-Zarr](https://ngff.openmicroscopy.org/about/index.html) für mehrskalige Bilddaten. Ein kleines PNG benötigt keinen verteilten Speicher.

## BIO-04 · Wildlife und Bioakustik

[BioCLIP 2](https://arxiv.org/abs/2505.23883) motiviert den Vergleich biologisch spezialisierter und allgemeiner Bildrepräsentationen. [Kamerafallen im Zeitverlauf, 2026](https://arxiv.org/abs/2603.20509) untersucht die Verschiebung der Daten am gleichen Ort. [BirdSet](https://arxiv.org/abs/2403.10380) liefert eine Benchmarkgrundlage für Vogelstimmen.

| Aufgabe | Baseline | Kandidat | Typischer Fehler |
|---|---|---|---|
| Wildtierbilder | eingefrorener allgemeiner Bildencoder | BioCLIP 2 mit identischem linearem Kopf | Standort statt Tier erkannt |
| Vogelstimmen | MFCC plus logistische Regression | Log-Mel-CNN und Audio Transformer | Ausschnitte derselben Aufnahme im Test |
| Verteilungswechsel | unveränderte Referenz | Kalibrierung mit freigegebenen früheren Daten | spätere Jahreszeit versehentlich zur Modellwahl genutzt |
| Beobachtungsabdeckung | Beobachtungen pro Zeitfenster | hierarchisches Modell mit Erfassungsaufwand | fehlende Sichtung mit Abwesenheit verwechselt |

Bei mehreren Arten im selben Clip Multi-Label-Metriken je Art verwenden. Aufnahme-IDs und Standorte vor der Fensterbildung aufteilen. Hintergrund- und Stillekontrollen ergänzen. Bild- und Audioscores nur fusionieren, wenn die Daten zeitlich und sachlich gekoppelt sind. Nicht verknüpfte Sammlungen als getrennte Aufgaben behandeln.

**Schutz sensibler Arten.** Öffentliche Berichte enthalten keine präzisen Fundorte oder verräterischen EXIF-Angaben. [GBIF-Empfehlungen](https://docs.gbif.org/sensitive-species-best-practices/en/) zur räumlichen Vergröberung und [Datennutzungsprinzipien](https://training.gbif.org/en/data-use/gbif-mediated-data-principles) berücksichtigen. Medienrechte separat vom Beobachtungsdatensatz prüfen. Seltene Kombinationen zusätzlich unterdrücken, wenn sich Orte trotz Aggregation erschließen lassen.

## BIO-05 · WaterObservation

Der [Sentinel-2-Datenwürfel für den Yliki-See](https://zenodo.org/records/15024717) ist ein Eingangsdatensatz für Chlorophyll-a-Schätzungen. Ein Eingangsdatensatz allein liefert keinen unabhängigen Referenzwert. Ohne zeitlich und räumlich zugeordnete geprüfte Messungen bleibt die Demo bei Datenabdeckung, Wolkenmasken und Visualisierung.

Mit freigegebenen Referenzen robuste lineare Regression, Random Forest, CatBoost und Quantilregression vergleichen. Zuordnungstoleranzen vor der Auswertung fixieren. Nie benachbarte Pixel desselben Referenzmesspunkts als unabhängige Stichproben zählen. Ganze Messtage für zeitlichen Transfer, ganze Gewässer für räumlichen Transfer zurückhalten. Mit nur einem See ist keine Aussage über andere Gewässer zulässig. Keine Gesundheits- oder Trinkwasserfreigaben aus dem Modell ableiten.

Für Zielwert $y_i$, Vorhersage $\hat y_i$ und Intervall $[l_i,u_i]$:

$$
RMSE=\sqrt{\frac{1}{n}\sum_i(y_i-\hat y_i)^2},\qquad
Coverage=\frac{1}{n}\sum_i\mathbf{1}\{l_i\le y_i\le u_i\}.
$$

Intervallbreite immer mitberichten. Auf Gruppen mit geringer Abdeckung nur beschreibende Ergebnisse zeigen. Bei gleichbleibendem RMSE kann ein systematischer Fehler in einzelnen Jahreszeiten verborgen sein.
