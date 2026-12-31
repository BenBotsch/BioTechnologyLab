# BioTechnologyLab

**Wie verlässlich sind biologische Messungen, wenn sich Aufnahmebedingungen, Datengrundlage oder Bewertungsmaßstab ändern?**

Forschungs- und Implementierungsleitfaden für das öffentliche GitHub-Portfolio von Ben Botsch · Stand 31. Dezember 2026

**Schnellstart.** Kapitel 2 enthält ein ausführbares Python-Beispiel, bei dem eine perfekte Flächenmessung einen Zählfehler verdeckt. Kapitel 4 zeigt, wie die Lebensdauer eines Produkts das Ergebnis eines Umweltvergleichs umkehren kann. Beide Blöcke sind unabhängig unter Python 3.12 ohne Zusatzpakete ausführbar. Das Repo, die Pakete und die Benchmarks sind als Entwurf beschrieben. Beispielwerte sind konstruiert.

1. [Forschungsprofil und historische Entwicklung](#1-forschungsprofil-und-historische-entwicklung)
2. [PlantVision und digitale Morphometrie](#2-plantvision-und-digitale-morphometrie)
3. [Mikroskopie, Biodiversität und Umwelt](#3-mikroskopie-biodiversität-und-umwelt)
4. [Biobasierte Materialien und Kreislaufwirtschaft](#4-biobasierte-materialien-und-kreislaufwirtschaft)
5. [BioEvidence und kontroverse Themen](#5-bioevidence-und-kontroverse-themen)
6. [Architektur und gemeinsame Bibliotheken](#6-architektur-und-gemeinsame-bibliotheken)
7. [Datenobjekte und Schnittstellen](#7-datenobjekte-und-schnittstellen)
8. [Benchmark und Aktualisierung](#8-benchmark-und-aktualisierung)
9. [Betrieb und Sicherheit](#9-betrieb-und-sicherheit)
10. [Oberfläche und Implementierungsplan](#10-oberfläche-und-implementierungsplan)

## 1. Forschungsprofil und historische Entwicklung

### Was ein Besucher in zwei Minuten ausprobieren kann

Ein Pflanzenbild erscheint neben zwei Segmentierungen. Die klassische Methode trennt Vordergrund und Hintergrund, ein zweites Verfahren trennt einzelne Blätter. Ein Schalter wechselt von einer bekannten Aufnahmeumgebung zu einer neuen Kamera oder Pflanzenart. Der Nutzer sieht sofort, ob die Fehler aus der Segmentierung, der Zählung oder einer fehlenden Kalibrierung stammen. Ein Klick öffnet den Datensatzstand, die Referenzmaske und die Messunsicherheit.

**Die zentrale Forschungsfrage lautet, ob kleine, nachvollziehbare Verfahren bei einem Wechsel der Aufnahmebedingungen mit größeren vortrainierten Modellen mithalten können.** Der wichtigste öffentliche Beitrag ist ein fairer Vergleich mit vollständig dokumentierten Fehlschlägen. Die Anwendung beginnt mit Pflanzenbildern und erweitert dieselben Mess- und Qualitätstechniken auf Holz, Umweltbeobachtung und biobasierte Werkstoffe.

**Rahmen.** Das Labor arbeitet digital mit freigegebenen Beobachtungsdaten, synthetischen Testbildern, veröffentlichten Kennzahlen und Literatur. Molekularbiologie, Genomeditierung und andere sensible Gebiete werden wissenschaftshistorisch, gesellschaftlich und anhand der Qualität veröffentlichter Evidenz behandelt. Der Umfang umfasst keine experimentellen Laboranleitungen, Sequenzentwicklung oder klinischen Empfehlungen.

### Fachlandkarte von klassischen zu aktuellen Themen

| Bereich | Historische Grundlage | Heutige Forschungsfrage | Konkreter Output im Repo |
|---|---|---|---|
| Pflanzenphänotypisierung | manuelle Bonitur, Messskalen | Übertragen sich Bildmodelle zwischen Arten und Kameras? | Blattmasken, Zählfehler, Wachstumsverläufe |
| Biologische Mikroskopie | optische Vergrößerung und Morphometrie | Wie stark beeinflussen Gerät und Präparation die Bildklassifikation? | Holzgewebe-Atlas und Domänenvergleich |
| Umweltbiotechnologie | punktuelle Gewässerbeobachtung | Welche Unsicherheit erzeugt der Wechsel von Gewässer oder Jahreszeit? | Validierungsbericht für Fernerkundung |
| Biodiversität und Naturschutz | Feldinventare und Artenkataloge | Welche Arten werden systematisch übersehen? | räumlich vergröberte Karte und Audioauswertung |
| Industrielle Biotechnologie | historische Fermentation und Stoffbilanzen | Wie belastbar sind publizierte Nachhaltigkeitsvergleiche? | vergleichbare Funktionseinheiten und Lebenszyklus-Szenarien |
| Biomaterialien | klassische Werkstoffprüfung | Wie gut übertragen sich Struktur-Eigenschafts-Modelle auf andere Serien? | Kraft-Weg-Auswertung und Unsicherheitsband |
| Lebensmittel und Landwirtschaft | Haltbarmachung und Qualitätsprüfung | Sind Aussagen zu alternativen Proteinen unter denselben Annahmen vergleichbar? | quellengebundene Evidenzmatrix |
| Bioinformatik und Omics | Referenzkataloge und Statistik | Welche Metadaten fehlen für die Reproduzierbarkeit veröffentlichter Studien? | Audit von Studienmetadaten und Aggregaten |
| Medizinische Biotechnologie | diagnostische Tests und kontrollierte Studien | Wie viel Evidenz gibt es für patientenrelevante Endpunkte? | Überblick über Studien mit Unsicherheiten |
| Marine Biotechnologie | ökologische Bestandsaufnahme | Wie verschieben sich Beobachtungen durch ungleiche Erhebungsintensität? | Beobachtungsabdeckung und Zeitvergleich |
| Tierwohl und Alternativmethoden | klassische Tierstudien | Für welche Endpunkte sind Ersatzmodelle validiert? | Vergleich von Geltungsbereichen und Evidenz |
| Synthetische Biologie und Bioethik | Vererbung, frühe Gentechnik | Wie werden Risiken, Nutzen und Verantwortung verteilt? | versioniertes Dossier mit Gegenpositionen |

Die historische Perspektive ist ein kuratierter Überblick. Sie ist kein Anspruch auf eine vollständige Chronik aller biotechnologischen Entdeckungen.

### Historische Meilensteine als Recherchepfad

| Phase | Wendepunkt | Was sich an wissenschaftlicher Evidenz ändert |
|---|---|---|
| Frühe Nutzungsverfahren | Gärung, Konservierung und Auslese | Beobachtete Eigenschaften gehen der Erklärung zugrunde liegender Mechanismen voraus |
| 19. Jahrhundert | quantitative Vererbungslehre, Mikroskopie und Mikrobiologie | systematische Beobachtung, gezählte Merkmale und kontrollierte Vergleiche |
| Mitte des 20. Jahrhunderts | Molekulargenetik und Strukturaufklärung | Verbindung von molekularer Erklärung und beobachtetem Merkmal |
| 1970er bis 1990er | rekombinante DNA, Sequenzierung und PCR | Standardisierung, Datenbanken, neue Fragen zu Eigentum und Zugriff |
| 2000er | Genomprojekte und Hochdurchsatzdaten | Kohorten, Mehrfachtests und Datenharmonisierung gewinnen an Bedeutung |
| 2010er | Genomeditierung, Einzelzellanalysen, tiefe Bildmodelle | höhere Auflösung, neue Interventionsmöglichkeiten und Governance-Fragen |
| 2020er | räumliche Daten, multimodale Grundmodelle, offene Bildarchive | Datenherkunft, Domänenwechsel, externe Validierung und Modellgrenzen |

Als Startpunkte für die historische Einordnung dienen die Nobelpreisüberblicke zu [DNA-Struktur](https://www.nobelprize.org/prizes/medicine/1962/summary/), [Sequenzierung und rekombinanter DNA](https://www.nobelprize.org/prizes/chemistry/1980/summary/), [PCR](https://www.nobelprize.org/prizes/chemistry/1993/summary/), [Genomeditierung](https://www.nobelprize.org/prizes/chemistry/2020/summary/) und [Proteinstrukturvorhersage](https://www.nobelprize.org/prizes/chemistry/2024/summary/). Ein Preisjahr ist kein Entdeckungsdatum. Für den Zeitstrahl Erstpublikation, spätere Bestätigung, Anwendung und Auszeichnung als getrennte Ereignisse modellieren.

```mermaid
flowchart TD
    A["Studie oder öffentlicher Datensatz"] --> B["Herkunft, Rechte und Einheiten"]
    B --> C["Messung aus Bild oder Zeitreihe"]
    B --> D["Publizierte Ergebnisse und Annahmen"]
    C --> E["Klassische Baseline"]
    C --> F["Moderne Modellvariante"]
    E --> G["Unabhängige Testgruppen"]
    F --> G
    D --> H["Evidenz und Gegenpositionen"]
    G --> I["Versionierter Forschungsbericht"]
    H --> I
```

## 2. PlantVision und digitale Morphometrie

### BIO-01 · Von Einzelbildern zu belastbaren Messungen

**Datengrundlage.** [PlantCV](https://plantcv.org/about) ist eine modulare Open-Source-Referenz für Pflanzenphänotypisierung. [MIAPPE](https://www.miappe.org/overview/) ist eine Grundlage für Versuchsmetadaten. Die [CVPPP-Challenge](https://www.plant-phenotyping.org/CVPPP2014-dataset) beschreibt Blattsegmentierung und verweist beim alten Download auf die Datensatzseite. Daher keinen stillen Download vom historischen Link in die CI einbauen. Datenzugang und erlaubte Weitergabe vor jeder Aufnahme in ein Release dokumentieren.

Zwei aktuelle Forschungsrichtungen liefern gezielte Gegenproben. [ReLeaf, Mai 2026](https://arxiv.org/abs/2605.03784) untersucht Arten- und Domänenwechsel und beschreibt Blattmasken für 23 Pflanzenarten. [LeafInst, März 2026](https://arxiv.org/abs/2603.03616) behandelt Blätter von Jungbäumen in Freilandaufnahmen. Die publizierten Ergebnisse sind keine eigenen Messwerte. Für einen direkten Vergleich jeweils Labeldefinition, tatsächliche Verfügbarkeit, Splits und Originalmetrik übernehmen. Sonst die eigene Studie gesondert kennzeichnen.

| Variante | Implementierung | Zu prüfende Annahme |
|---|---|---|
| P0 | Median der Trainingszählungen und immer leerer Maskenprädiktor als Negativkontrollen | Mehrwert gegenüber Häufigkeiten |
| P1 | Farbindex, Otsu, Morphologie, verbundene Komponenten | reicht Kontrast bei kontrollierter Beleuchtung? |
| P2 | Distanztransformation, lokale Maxima und markerbasiertes Watershed | verbessert Trennung überlappender Blätter die Zählung? |
| P3 | U-Net oder DeepLabV3+ mit festem Instanz-Nachschritt | verbessert räumlicher Kontext die Vordergrundmaske? |
| P4 | Mask R-CNN oder Mask2Former | lohnt die direkte Instanzvorhersage? |
| P5 | eingefrorener visueller Encoder und kleiner Decoder, optional SAM-basierte Interaktion | wie viel annotierte Fläche oder menschliche Hilfe wird benötigt? |

**Faire Bedingungen.** Ein manuell gesetzter Punkt pro Blatt verrät bereits die Anzahl. Promptbasierte Ansätze daher in eigenen Spuren für vollautomatische Eingaben, feste Klickbudgets und interaktive Korrektur testen. Kein Referenzrechteck als automatische Eingabe deklarieren. Für den 8-GB-Rechner zunächst P1, P2 und ein kleines U-Net mit 256er oder 512er Ausschnitten testen. GPU-Speicher messen. Niemals aus einem erfolgreichen kleinen Batch die Machbarkeit des gesamten Modells ableiten.

```mermaid
flowchart TD
    A["Original und Pflanzen-ID"] --> B["Gruppen und Aufnahmeorte aufteilen"]
    B --> C["Training und Validierung"]
    C --> D["Schwellen und Gewichte einfrieren"]
    D --> E["Test mit bekannter Kamera"]
    D --> F["Test mit neuer Kamera"]
    D --> G["Test mit neuer Art"]
    E --> H["Fehler pro Pflanze und Umgebung"]
    F --> H
    G --> H
```

**Splits.** Alle Zeitpunkte, Bildausschnitte und augmentierten Varianten derselben Pflanze gehören in dieselbe Partition, wenn die Generalisierung auf neue Pflanzen bewertet wird. Eine separate Prognoseaufgabe darf frühere Zeitpunkte derselben Pflanze sehen. Ein neuer Kameratyp und eine neue Art sind zwei verschiedene Verteilungswechsel. Sind beide vollständig gekoppelt, nur den kombinierten Wechsel behaupten.

### Formeln und Fehlerklassen

Für RGB-Kanäle auf vergleichbarer Skala dient $ExG=2G-R-B$ als einfache Grünbetonung. Die Schwelle auf Development-Daten festlegen. Farbkarte, Weißabgleich und Hintergrund dokumentieren. Eine grüne Fläche ist kein Nachweis biologischer Gesundheit.

Für vorhergesagte Vordergrundpixel $P$ und Referenz $G$:

$$
IoU=\frac{|P\cap G|}{|P\cup G|},\qquad
Dice=\frac{2|P\cap G|}{|P|+|G|}.
$$

Zwei leere Masken separat als korrekt leer zählen und für die hier gewählte Vordergrund-IoU aus dem Mittel ausschließen. Bei nur einer leeren Maske ist IoU null. Metriken pro Bild berechnen, dann pro Pflanze mitteln. Für Instanzen über maximale zulässige eindeutige Paarung mit vorab fixierter IoU-Schwelle auswerten. Im Fall weniger überlappender Objekte Hungarian Matching mit expliziten Dummy-Zuordnungen und priorisierter Trefferzahl. Splits, Verschmelzungen, Auslassungen und falsche Instanzen einzeln zählen.

$$
MAE_{count}=\frac{1}{n}\sum_i |\hat c_i-c_i|,\qquad
Bias_{count}=\frac{1}{n}\sum_i(\hat c_i-c_i).
$$

Ein Bias von null kann durch gleich häufige Über- und Unterzählungen entstehen. Primär den Zähl-MAE pro Pflanze zeigen. Bei kalibrierter orthogonaler Projektion ist $A=N_{px}s_xs_y$. Ohne Maßstab nur Pixelwerte ausgeben. Projektionsfläche ist weder Blattoberfläche noch Biomasse. Bei Perspektive zuerst Ebenenkalibrierung oder geometrisch passende Referenz verlangen.

### Ausführbare CPU-Demo A

Als `plant_demo.py` speichern und mit `python plant_demo.py` unter Python 3.12 ausführen. Die kleinen Masken sind rein geometrisch. Sie demonstrieren den Unterschied zwischen Flächen- und Instanzfehler.

```python
from math import isclose, isfinite

def measure(truth, pred, sx, sy):
    if not all(isfinite(v) and v > 0 for v in (sx, sy)):
        raise ValueError("invalid calibration")
    def merge(instances):
        pixels = set()
        for mask in instances:
            if not mask or pixels & mask:
                raise ValueError("expected nonempty disjoint visible masks")
            pixels.update(mask)
        return pixels
    a, b = merge(truth), merge(pred)
    return {
        "iou": len(a & b) / len(a | b) if a | b else None,
        "count_error": len(pred) - len(truth),
        "area_mm2": len(b) * sx * sy,
    }

gold = [{(0, 0), (0, 1)}, {(1, 0), (1, 1)}]
merged = [gold[0] | gold[1]]
result = measure(gold, merged, 0.2, 0.25)
assert result["iou"] == 1 and result["count_error"] == -1
assert isclose(result["area_mm2"], 0.2)
assert measure([], [], 1, 1)["iou"] is None
assert measure(gold, [], 1, 1)["iou"] == 0
print(result)
```

Erwartet werden perfekte Vordergrund-IoU, ein übersehenes Blatt und 0,2 mm² Projektionsfläche. Das Ergebnis erklärt, weshalb die Demo zwei Metriken und eine Instanzansicht braucht.

### BIO-02 · Zeitverläufe und 3D-Punktwolken

Der Datensatz [Arabidopsis 3D+T](https://zenodo.org/records/5205562) enthält wiederholte Punktwolken von fünf Pflanzen sowie für einen Teil der Aufnahmen Skelettgraphen. Er eignet sich für eine Machbarkeitsstudie, nicht für belastbare Aussagen über ganze Arten. Einen Durchlauf pro zurückgehaltener Pflanze zeigen. Einheit und räumliche Skalierung vor metrischen Größen prüfen.

Für eine positive Projektionsfläche ist die mittlere logarithmische Änderungsrate zwischen zwei Messzeitpunkten

$$
r=\frac{\ln(A_2/A_1)}{t_2-t_1}.
$$

Bei 40 und 50 cm² im Abstand von zwei Tagen ergibt sich rund $0{,}1116$ pro Tag. Änderungen durch Blattstellung oder Kamerabewegung als alternative Erklärung sichtbar machen. Bei fehlendem oder nicht positivem Wert keine Rate berechnen. Persistenz und lineare Extrapolation gegen Splines, robuste Zustandsmodelle und Gaußprozesse testen. Für Prognosen nur frühere Beobachtungen verwenden. Glättung mit späteren Werten ist eine retrospektive Analyse.

**3D-Experiment.** Mit Open3D oder PCL Punktwolken im dokumentierten Koordinatensystem anzeigen. Pro Zeitpunkt Bounding Box, Projektion und Anzahl zusammenhängender Komponenten bestimmen. Messstabilität bei veränderter Punktdichte testen. Für eine 3D-Ansicht und einen 2D-Vergleich desselben Objekts ausschließlich tatsächlich gekoppelte Aufnahmen nutzen. Das gemeinsame DynamicsKit kann die Zeitbasis und numerische Filter liefern.

## 3. Mikroskopie, Biodiversität und Umwelt

### BIO-03 · WoodMicroscopy

Die [Forest Species Database](https://zenodo.org/records/10214312) enthält 2.240 Mikroskopiebilder aus 112 Holzarten. Die Quelle nennt nichtkommerzielle Forschung und Zitierpflicht. Daher liegen im öffentlichen Git-Repo nur synthetische Texturbeispiele, Importbeschreibungen, Prüfsummen und erlaubte aggregierte Ergebnisse. Eine spätere kommerzielle Nutzung separat klären.

- **Klassisch.** Grauwert-Kookkurrenzmatrix, Local Binary Patterns, Gabor-Filter, HOG und lineare SVM. Eine Variante ausschließlich mit Farbe und Hintergrund dient der Kontrolle auf Aufnahmeeffekte.
- **Modern.** ResNet18, ConvNeXt-Tiny und eingefrorene DINO-Merkmale mit linearem Klassifikator. Eine zusätzliche Few-Shot-Studie trennt bekannte und unbekannte Arten. Ein niedriger maximaler Klassenscore allein ist kein verlässlicher Neuheitsnachweis.
- **Datenkontrolle.** Objektträger, Probe und alle Ausschnitte gruppieren. Sind Quellproben nicht identifizierbar, nur Generalisierung auf Bilder beanspruchen. Gleiche Scanränder dürfen kein trivialer Klassenschlüssel sein.
- **Bewertung.** Macro-F1, ausgewogene Genauigkeit, Recall nach Klasse und Konfusionsmatrix auf Arten- und Gattungsebene. Bei abgewiesenen Beispielen zusätzlich Abdeckung und Fehlerquote der akzeptierten Fälle ausweisen.
- **Werkzeuge.** Fiji/ImageJ für manuelle Kontrolle, napari für Ebenenansicht, scikit-image für klassische Baselines. [OME-Zarr](https://ngff.openmicroscopy.org/about/index.html) für mehrskalige Bilddaten. Ein kleines PNG benötigt keinen verteilten Speicher.

### BIO-04 · Wildlife und Bioakustik

[BioCLIP 2](https://arxiv.org/abs/2505.23883) motiviert den Vergleich biologisch spezialisierter und allgemeiner Bildrepräsentationen. [Kamerafallen im Zeitverlauf, 2026](https://arxiv.org/abs/2603.20509) untersucht die Verschiebung der Daten am gleichen Ort. [BirdSet](https://arxiv.org/abs/2403.10380) liefert eine Benchmarkgrundlage für Vogelstimmen.

| Aufgabe | Baseline | Kandidat | Typischer Fehler |
|---|---|---|---|
| Wildtierbilder | eingefrorener allgemeiner Bildencoder | BioCLIP 2 mit identischem linearem Kopf | Standort statt Tier erkannt |
| Vogelstimmen | MFCC plus logistische Regression | Log-Mel-CNN und Audio Transformer | Ausschnitte derselben Aufnahme im Test |
| Verteilungswechsel | unveränderte Referenz | Kalibrierung mit freigegebenen früheren Daten | spätere Jahreszeit versehentlich zur Modellwahl genutzt |
| Beobachtungsabdeckung | Beobachtungen pro Zeitfenster | hierarchisches Modell mit Erfassungsaufwand | fehlende Sichtung mit Abwesenheit verwechselt |

Bei mehreren Arten im selben Clip Multi-Label-Metriken je Art verwenden. Aufnahme-IDs und Standorte vor der Fensterbildung aufteilen. Hintergrund- und Stillekontrollen ergänzen. Bild- und Audioscores nur fusionieren, wenn die Daten zeitlich und sachlich gekoppelt sind. Nicht verknüpfte Sammlungen als getrennte Aufgaben behandeln.

**Schutz sensibler Arten.** Öffentliche Berichte enthalten keine präzisen Fundorte oder verräterischen EXIF-Angaben. [GBIF-Empfehlungen](https://docs.gbif.org/sensitive-species-best-practices/en/) zur räumlichen Vergröberung und [Datennutzungsprinzipien](https://training.gbif.org/en/data-use/gbif-mediated-data-principles) berücksichtigen. Medienrechte separat vom Beobachtungsdatensatz prüfen. Seltene Kombinationen zusätzlich unterdrücken, wenn sich Orte trotz Aggregation erschließen lassen.

### BIO-05 · WaterObservation

Der [Sentinel-2-Datenwürfel für den Yliki-See](https://zenodo.org/records/15024717) ist ein Eingangsdatensatz für Chlorophyll-a-Schätzungen. Ein Eingangsdatensatz allein liefert keinen unabhängigen Referenzwert. Ohne zeitlich und räumlich zugeordnete geprüfte Messungen bleibt die Demo bei Datenabdeckung, Wolkenmasken und Visualisierung.

Mit freigegebenen Referenzen robuste lineare Regression, Random Forest, CatBoost und Quantilregression vergleichen. Zuordnungstoleranzen vor der Auswertung fixieren. Nie benachbarte Pixel desselben Referenzmesspunkts als unabhängige Stichproben zählen. Ganze Messtage für zeitlichen Transfer, ganze Gewässer für räumlichen Transfer zurückhalten. Mit nur einem See ist keine Aussage über andere Gewässer zulässig. Keine Gesundheits- oder Trinkwasserfreigaben aus dem Modell ableiten.

Für Zielwert $y_i$, Vorhersage $\hat y_i$ und Intervall $[l_i,u_i]$:

$$
RMSE=\sqrt{\frac{1}{n}\sum_i(y_i-\hat y_i)^2},\qquad
Coverage=\frac{1}{n}\sum_i\mathbf{1}\{l_i\le y_i\le u_i\}.
$$

Intervallbreite immer mitberichten. Auf Gruppen mit geringer Abdeckung nur beschreibende Ergebnisse zeigen. Bei gleichbleibendem RMSE kann ein systematischer Fehler in einzelnen Jahreszeiten verborgen sein.

## 4. Biobasierte Materialien und Kreislaufwirtschaft

### BIO-06 · Werkstoffdaten und Übertragbarkeit

Der [Zenodo-Datensatz zu europäischem Buchenfurnier](https://zenodo.org/records/17208606) umfasst 402 Dateien in 20 Prüfserien für Zug-, Druck- und Scherversuche. Eine Datei ist nicht automatisch eine unabhängige Probe. Vor der Auswertung Zuordnung von Serie, Proben-ID, Geometrie, Belastungsart, Feuchtezustand und Messkanälen prüfen. Die Daten betreffen Furnier. Aus den Messwerten keine Eigenschaften eines vollständigen Verbundprodukts behaupten.

| Arbeitsschritt | Verfahren | Prüfung |
|---|---|---|
| Parser | einheitliche Kanalnamen, SI-Konvertierung, dokumentierte Vorzeichen | unbekannte Einheit blockiert Berechnung |
| Referenz | robuste lineare Regression auf vorab definiertem Bereich | plausibler Achsenmaßstab und Residuen |
| Merkmale | Steigung, Maximum, Flächenintegral mit Trapezregel | unterschiedliche Belastungsarten getrennt |
| Modell | Ridge, Random Forest, CatBoost, Gaussian Process | ganze Prüfserie zurückhalten |
| Transfer | Lernkurven bei 1, 3 und mehreren Serien | Datenmenge und Streuung je Serie angeben |

Für einen axialen Zugversuch mit ausreichenden Metadaten gelten technische Spannung $\sigma=F/A_0$ und Dehnung $\epsilon=\Delta L/L_0$. Bei $F$ in N und Querschnitt in mm² ergibt sich MPa. Eine Steigung $E=\Delta\sigma/\Delta\epsilon$ ist nur im geeigneten elastischen Bereich und bei belastbarer Dehnungsmessung als Elastizitätsmodul interpretierbar. Fehlende Geometrie begrenzt die Aussage auf Kraft und Weg. Bei Scherung getrennte fachliche Definitionen verwenden.

**Leakage-Test.** Bei Vorhersage des späteren Maximalkraftwerts nur ein vorab festgelegtes frühes Kurvenfenster zulassen. Gesamtdauer, finale Punktzahl oder Dateiname können das spätere Ergebnis verraten. Dieselbe Auswertung einmal mit Dummy-Eingabe und einmal mit Metadaten allein wiederholen.

### BIO-07 · Welches Material erfüllt dieselbe Funktion mit geringerer Belastung?

Eine biobasierte Herkunft beschreibt die Rohstoffquelle. Biologische Abbaubarkeit und Kompostierbarkeit sind separate Eigenschaften mit konkreten Umgebungsbedingungen. Die [EU-Kommission](https://environment.ec.europa.eu/topics/plastics/bio-based-biodegradable-and-compostable-plastics_en) behandelt diese Unterscheidung ausdrücklich.

Die Demo vergleicht zwei fiktive Behälter für 1.000 gleichwertige Nutzungen. Funktionseinheit, Last, Haltbarkeit, Ausschuss, Strommix, Reinigung und Lebensende vor der Auswertung festlegen. [openLCA](https://www.openlca.org/) eignet sich für die Modellierung. Die Softwarelizenz gilt nicht automatisch für Inventardatenbanken. [JRC DataM Bioeconomy](https://datam.jrc.ec.europa.eu/datam/area/BIOECONOMY) liefert aggregierten Kontext zu Biomasseströmen, jedoch keine produktspezifische Umweltbilanz.

Für $N$ Nutzungen, $r$ verlässlich erreichte Nutzungen je Gegenstand, einmalige Belastung $p$, laufende Belastung $u$ und Belastung am Lebensende $e$ lautet das vereinfachte Szenario

$$
I(N)=\lceil N/r\rceil(p+e)+Nu.
$$

Mit einheitlicher Wirkungskategorie rechnen, etwa kg CO₂e. Wasser, Fläche und Abfall als separate Achsen ausweisen. Keine Addition heterogener Einheiten. Die folgende Rechnung ist eine Sensitivitätsanalyse ohne empirische Produktbehauptung.

```python
from math import ceil, isclose

def impact(n, life, production, use, end):
    if type(n) is not int or type(life) is not int or n < 0 or life < 1:
        raise ValueError("invalid count")
    return ceil(n / life) * (production + end) + n * use

a = impact(1000, 1, 0.045, 0, 0.005)
b = impact(1000, 25, 0.65, 0.01, 0.10)
short = impact(1000, 10, 0.65, 0.01, 0.10)
assert all(isclose(v, t) for v, t in zip((a, b, short), (50, 40, 85)))
assert a > b and a < short
print(a, b, short)
```

Bei 25 Nutzungen liegt B mit 40 unter A mit 50. Bei zehn Nutzungen steigt B auf 85. Dadurch kehrt sich die Rangfolge um. Für unvollständige Lebenszyklen berücksichtigt dieses Modell die komplette Herstellung auch des letzten Exemplars. Als Erweiterung Nutzungsdauer und Reinigungsaufwand gemeinsam variieren, Verteilungen begründen, Monte-Carlo-Seeds fixieren und das Ergebnis als Anteil der Szenarien mit Vorteil berichten. Keine Kausalität aus einer beliebig gewählten Eingangsverteilung ableiten.

## 5. BioEvidence und kontroverse Themen

### BIO-08 · Was ist belegt, was ist umstritten?

Der Benutzer wählt eine Behauptung, beispielsweise „Ein biobasierter Behälter verursacht weniger Emissionen“. Das System fragt nach Vergleichsprodukt, Funktionseinheit, Zeitraum und Systemgrenze. Es zeigt Primärquellen, Methodenunterschiede, Gegenbelege und offene Fragen. Die oben berechnete Umkehr der Rangfolge wird als Annahmeeffekt hervorgehoben.

```mermaid
flowchart TD
    Q["Behauptung mit Geltungsbereich"] --> F["Fehlende Vergleichsmerkmale"]
    F --> S["Quellen und Versionen"]
    S --> T["Studienfamilien und Endpunkte"]
    T --> V{"Vergleichbar?"}
    V -->|Ja| R["Effekt und Unsicherheit"]
    V -->|Nein| N["Getrennte Befunde mit Gründen"]
    R --> P["Prüfung der Aussagen"]
    N --> P
    P --> D["Dossier mit Einwänden und Prüfdatum"]
```

**Quellenadapter.** [BioStudies](https://www.ebi.ac.uk/biostudies/) für Beschreibungen und Verknüpfungen wissenschaftlicher Studien, [ClinicalTrials.gov](https://www.clinicaltrials.gov/data-about-studies/learn-about-api) für öffentlich dokumentierte Studienfelder und [OpenAlex](https://help.openalex.org/data/works/attributes/) für bibliografische Merkmale und bekannte Rückzüge. Nur erforderliche Metadaten, zulässige Texte und aggregierte Ergebnisse verarbeiten. Eine Studienregistrierung ist kein Wirksamkeitsnachweis. Ein fehlender Rückzugsvermerk beweist keine Fehlerfreiheit.

**Verfahren.** BM25 als Referenz, Dense Retrieval mit multilingual-e5 oder BGE-M3, Reciprocal Rank Fusion, Cross-Encoder und experimenteller Evidenzgraph. Kanten für „berichtet über“, „verwendet dieselbe Kohorte“, „korrigiert“, „widerspricht“ und „bestätigt unter Bedingung“. GraphRAGLab als Ausgangspunkt für den Vergleich. Die Existenz einer Fundstelle und die inhaltliche Tragfähigkeit der Aussage separat bewerten. Dasselbe Paper als Preprint und Journalartikel nur einmal als unabhängige Evidenz werten.

**Statistik.** Bei tatsächlich vergleichbaren unabhängigen Schätzern $y_i$ gleicher Zielgröße mit bekanntem Standardfehler $s_i>0$ ist ein einfaches Modell gemeinsamer Effekte

$$
w_i=1/s_i^2,\qquad \hat\theta=\frac{\sum_iw_iy_i}{\sum_iw_i},\qquad SE(\hat\theta)=1/\sqrt{\sum_iw_i}.
$$

Nur bei begründeter Annahme eines gemeinsamen Effekts verwenden. Bei Heterogenität nach Population, Endpunkt und Design stratifizieren. Random-Effects-Modelle als fachlich geprüfte Erweiterung mit dokumentierter Varianzschätzung. Keine Aggregation abhängiger Schätzungen ohne Abhängigkeitsmodell. Unterschiedliche ethische Positionen lassen sich nicht durch diese Formel zusammenführen.

### Dossierkatalog

| Kontroverse | Forschungsauftrag für die Software | Grenze der Aussage |
|---|---|---|
| Keimbahneingriffe und menschliche Genomeditierung | Aufsicht, Einwilligung, Verteilung von Risiken und Nutzen anhand der [WHO](https://www.who.int/teams/health-ethics-governance/emerging-technologies/human-genome-editing/) einordnen | ethische Bewertung und Rechtslage getrennt |
| Embryomodelle, Organoide und Stammzellen | Kategorien und Überprüfung nach den [ISSCR-Leitlinien](https://www.isscr.org/resources/guidelines-for-stem-cell-research) vergleichen | Leitlinien sind keine pauschale nationale Erlaubnis |
| Tierversuche, Organ-on-Chip und Ersatzmethoden | [NIH-Überblick zu Alternativen](https://www.grants.nih.gov/policy-and-compliance/policy-topics/animal-welfare/compliance-topics/alternatives-nams), Validierung nach Endpunkt und Einsatzkontext | eine validierte Teilaufgabe ersetzt keine gesamte Evidenzkette |
| Kultivierte Lebensmittel, alternative Proteine und Präzisionsfermentation | Nachhaltigkeits-, Kosten- und Sicherheitsargumente getrennt erfassen, [FAO/WHO-Überblick](https://www.fao.org/north-america/resources/publications/food-safety-aspects-of-cell-based-food/en) | weder allgemeine Unbedenklichkeit noch generellen Umweltvorteil behaupten |
| Biosimilars, Patente und Zugang | öffentliche [EMA-Einordnung](https://www.ema.europa.eu/en/human-regulatory-overview/biosimilar-medicines-overview), Vergleichbarkeit, Erstattung und Zugang als verschiedene Fragen | keine individuelle Arzneimittelentscheidung |
| Digitale Sequenzinformationen und Vorteilsausgleich | Herkunft, Repräsentation und Nutzenverteilung in der [CBD-Debatte zum Cali Fund](https://www.cbd.int/califund/cali%20fund%20faq.pdf) dokumentieren | keine Rohsequenzen erforderlich, Rechtsstatus mit Datum erfassen |
| Genetische Privatsphäre und kommerzielle Abstammungstests | Einwilligung, Familienbezug, Datenweitergabe und Löschbarkeit anhand öffentlicher Policies vergleichen | keine Individualprofile oder Reidentifikation |
| Neurotechnologie und mentale Privatsphäre | [UNESCO-Empfehlung](https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology), Freiwilligkeit und asymmetrische Machtverhältnisse | keine individuelle Ableitung psychischer Eigenschaften |
| Gene Drives, De-Extinction und Wiederansiedlung | Argumente zu Reversibilität, Ökosystemunsicherheit, Beteiligung und Alternativkosten katalogisieren | rein gesellschaftliche und ökologische Evidenzbewertung |
| Agrarbiotechnologie und Saatgutrechte | Ertrag, Ressourceneinsatz, Marktstruktur, Landwirte und Verbraucher getrennt betrachten | Beobachtungsstudie und kausale Behauptung unterscheiden |
| Langlebigkeit und kommerzielle Anti-Aging-Versprechen | Surrogatmarker, Lebensqualität, Sterblichkeit und Interessenkonflikte auseinanderhalten | keine Therapie- oder Dosierungsempfehlungen |
| KI in der Biologie und offene Wissenschaft | Reproduzierbarkeit, Datenrechte, Veröffentlichungstiefe und verantwortliche Aufsicht dokumentieren | Softwarelizenz gewährt keine Rechte an allen Eingabedaten |

**Reviewregel.** Ein Dossier führt empirische Behauptung, normative Position, Rechtsraum und verbleibende Unsicherheit in eigenen Feldern. Gegenpositionen nach methodischer Qualität und Relevanz gewichten. Keine künstliche 50:50-Verteilung. Fehlende Evidenz ausdrücklich kennzeichnen. Ergebnisse mit Quellenstand und Änderungsverlauf anzeigen.

### BIO-09 · Reproduzierbarkeit in Omics und medizinischer Forschung

Für Genomik, Transkriptomik, Proteomik, Metabolomik, Einzelzell- und räumliche Studien nur das Studiendesign und publizierte Aggregatmerkmale vergleichend auswerten. Fragen sind etwa, ob unabhängige Stichprobeneinheiten erkennbar sind, ob technische Replikate von unabhängigen Proben getrennt wurden und ob externe Validierung dokumentiert ist. Die Software extrahiert weder biologische Zielsequenzen noch experimentelle Herstellungsanleitungen.

| Prüfpunkt | Mögliches Signal | Metrik |
|---|---|---|
| Replikation | unabhängige Einheiten und technische Wiederholungen getrennt beschrieben | Anteil mit eindeutiger Einheit |
| Batch Effects | Herkunft und Messserie dokumentiert | Rate nicht beurteilbarer Studien |
| Multiple Tests | Korrekturverfahren und Zahl der Tests angegeben | Vollständigkeit des Methodenberichts |
| Externe Validierung | Evaluationskohorte vom Training getrennt | Anteil unabhängiger Evaluationen |
| Publikationsstatus | Preprint, korrigierte Fassung oder Rückzug verknüpft | korrekt aufgelöste Studienfamilien |

Vorgehen für den ersten Test ist eine überschaubare Sammlung manuell geprüfter Metadatenausschnitte. Pro Feld `reported`, `not_reported`, `not_applicable` und `unclear` unterscheiden. Als Baseline exakte Feldsuche, danach regelbasierte Extraktion und lokales Sprachmodell mit strengem JSON-Schema. Pro Feld Macro-F1 und belegte Extraktionen messen. Fehlende Angaben im Text sind kein Beleg dafür, dass ein Verfahren nicht durchgeführt wurde.

## 6. Architektur und gemeinsame Bibliotheken

### GitHub-Beschreibung

> Reproducible computational biotechnology benchmarks for plant phenotyping, biological imaging, biodiversity, biobased materials and scientific evidence assessment.

Das vorgeschlagene Repo heißt **BioTechnologyLab**. Empfohlene Startdatei im Repo ist `docs/BLUEPRINT.md`. Öffentliche READMEs und Paket-APIs auf Englisch, fachliche Dossiers bei Bedarf zusätzlich auf Deutsch. Der erste Release beschränkt sich auf PlantVision, die Messverträge und die Berichtsvorlage.

```text
BioTechnologyLab/
  apps/{cli/,api/,web/}
  src/biotechnologylab/
    domain/{plant/,wood/,wildlife/,water/,materials/,evidence/}
    application/{measure.py,replay.py,compare.py,review.py}
    ports/{image.py,annotations.py,study.py,report.py}
    adapters/{plantcv/,omezarr/,gbif/,openalex/,local/}
    bootstrap/
  protocols/{leaf_count/,growth/,microtexture/,audio/,lca/,evidence/}
  data/{manifests/,synthetic_fixtures/}
  tests/{unit/,contracts/,properties/,integration/,regression/}
  research/{papers/,hypotheses/,ablations/,negative_results/}
  reports/{figures/,tables/,cards/}
  docs/{architecture/,adr/,backlog/,examples/}
  .github/workflows/{ci.yml,benchmark.yml,release.yml}
  pyproject.toml · uv.lock · README.md · AGENTS.md · SECURITY.md
  DATA_CARD.md · MODEL_CARD.md · CITATION.cff · LICENSE
```

Die Klammern stehen für Geschwisterordner. Module erst bei Umsetzung anlegen. Der modulare Monolith arbeitet ohne externe Dienste. Eine Composition Root verbindet fachliche Ports mit konkreten Adaptern. Getrennte Worker sind bei GPU-Auslastung, fehleranfälligen Decodern oder unterschiedlichen Zugriffsrechten sinnvoll.

```mermaid
flowchart TD
    A["Web und CLI"] --> B["Anwendungsfälle"]
    B --> C["Messung und Auswertung"]
    B --> D["Studien und Evidenz"]
    C --> E["Fachliche Ports"]
    D --> E
    F["Datei- und Modelladapter"] --> E
    G["ResearchKit"] --> H["Vergleich und Bericht"]
    C --> H
    D --> H
    H --> I["Review und versionierte Freigabe"]
```

### Was gehört wohin?

| Bibliothek oder Repo | Auslagern oder wiederverwenden | Bleibt bei BioTechnologyLab |
|---|---|---|
| ResearchKit, geplant | Messwert mit Einheit und Herkunft, DatasetManifest, Gruppensplits, Scorer, Unsicherheit, Artefaktverwaltung | Definition von Blatt, Messumfang und fachliche Freigabe |
| ResearchKit Vision, optionales Paket im selben allgemeinen Repo | Maskenprüfung, Kachelkoordinaten, Instanz-Matching, Größenkalibrierung | Definition der sichtbaren Blattanteile und Holzannotation |
| DynamicsKit, geplant | Zeitachsen, Filter, Interpolation, numerische Integration | Interpretation der Änderungsrate und Einheiten |
| [FigureKit](https://github.com/BenBotsch/FigureKit) | konsistente Abbildungen und barrierearme Paletten | Auswahl der aussagefähigen Vergleichsgruppen |
| [GraphRAGLab](https://github.com/BenBotsch/GraphRAGLab) | Suchstrategien und Vergleich lexical/dense/graph | Zuordnung von Studienfamilien und wissenschaftliche Bewertung |
| [ReviewGate](https://github.com/BenBotsch/ReviewGate) | Freigabestatus, Diff und Prüfergebnis | Entscheidungen über Nutzungsrechte und Evidenzqualität |
| [SurfaceDefectInspection](https://github.com/BenBotsch/SurfaceDefectInspection) | HOG/SVM und PyTorch-ONNX-Parität als Referenz | Holz- und Blattdatensätze getrennt trainieren |
| [RemoteSensingVQA](https://github.com/BenBotsch/RemoteSensingVQA) | Fernerkundung, Kontrolle ohne Bild und VRAM-Messung | Zuordnung von Referenzmessungen zu Gewässern |
| SyntheticDataLab und MediaForensicsLab | synthetische Formen, Bildherkunft, robuste Kompressions- und Audiotests | fachlich zulässige Verzerrung und externe Testmenge |
| ClinicalReasoningLab und LexReason | Zeitbezug, Quellenpassagen, Umgang mit Unbekanntem | wissenschaftliche Evidenz statt Diagnose oder Fallberatung |
| DigitalTwinRL und ControlSystemsLab | Simulation, Sensorausfall und Prognoseauswertung | keine physische Steuerung aus biologischen Befunden |
| DefenceLab und CyberSecurityLab | Earth-Observation-Adapter, Datengüte, Herkunft eigener Builds | Veröffentlichungsschutz für Orte, Bilder und Audiodaten |
| MLOpsTemplate, UniversalProjectTemplate, AgenticEngineeringTemplate | Projektstart, CI, Agentenregeln, Releasevorlagen | fachliche Grenzfälle und Abnahmekriterien |

**Konkrete Auslagerungsentscheidung.** Sobald SyntheticDataLab und BioTechnologyLab dieselbe Maskenfunktion mit identischer Semantik verwenden, die generische Funktion `measure` in `bb-research-vision` im ResearchKit-Repo aufnehmen. Die beiden Projekte liefern eigene Vertragstests. Der generische Kern kennt ausschließlich Pixel, Gruppen und Einheiten. Änderungen beider Nutzer laufen über dieselbe veröffentlichte Version. Bei einem neuen projektspezifischen Parameter zuerst einen lokalen Adapter prüfen. Kein viertes Hilfsrepo allein für wenige Funktionen anlegen.

**Stabile Ports.** `ImageSource.read(asset_id, level)` liefert Pixel, Achsen und Kalibrierung. `Segmenter.predict(image, context)` liefert Instanzen ohne Goldmasken. `Metric.compute(reference, prediction)` läuft ausschließlich im Prüfer. `EvidenceProvider.search(query, as_of)` gibt versionierte Fundstellen zurück. `Publisher.stage(report)` erzeugt eine redigierte Vorschau. Die eigentliche Veröffentlichung ist eine menschlich freizugebende Aktion.


### Design Patterns als konkrete Entscheidungen

| Problem | Muster | Umsetzung und Abnahmetest |
|---|---|---|
| Modell oder Datenbank wechseln | Ports & Adapters, Dependency Inversion | Domäne importiert keine Anbieter-SDKs. Derselbe Test läuft mit Fake und echtem Adapter |
| Algorithmen vergleichen | Strategy | Konfiguration wählt registrierte Strategie, gleiche Eingaben für alle |
| Objekte zusammensetzen | Composition Root und Factory | Nur `bootstrap/` erzeugt konkrete Clients. Keine global editierbare Registry |
| Teure Schritte wiederholen | Pipeline mit unveränderlichen Zwischenprodukten | Nach Parserwechsel werden nur abhängige Indizes und Ausgaben neu berechnet |
| Fachliche Fallzustände | State Machine | Ungültiger Übergang von Entwurf zu Veröffentlichung schlägt fehl |
| Lange Jobs | Command und idempotente Verarbeitung | Doppelte Jobzustellung erzeugt genau eine gültige Publikation |
| Seiteneffekte bei DB-Schreibvorgängen | Transactional Outbox bei asynchronem Betrieb | Status und Ereignis in gleicher Transaktion, Consumer dedupliziert |
| Externe Formate ändern sich | Anti-Corruption Layer | MIAPPE, OME-Zarr und Studienmetadaten an der Grenze übersetzen |
| Metriken und Limits | Decorator | Zeit und Speicher messen, ohne Modellcode zu ändern |
| Neue Algorithmen erproben | Shadow Mode und Feature Flag | Kandidat schreibt eigenen Ergebnissatz, keine Auswirkung auf Referenzentscheidungen |

Für lokale Experimente reicht ein Prozess mit CLI. Erst GPU-Auslastung, fehleranfällige Decoder oder besondere Datenrechte rechtfertigen getrennte Worker. Bei nicht vertrauenswürdigen Medien ist Prozessisolation von Beginn an einzuplanen.

### Wie ein Repo eine Komponente eines anderen lädt

1. **Quellcode.** Öffentliche Python-API als Wheel, C++ über versioniertes Conan-Paket und CMake-Target. Im Python-Projekt die Paketquelle explizit festlegen, Versionen im Lockfile einfrieren und unter Windows und Linux in frischer Umgebung installieren. Nur während lokaler Entwicklung einen Workspace-Override nutzen. [uv Workspaces](https://docs.astral.sh/uv/concepts/workspaces/) und [Index-Einstellungen](https://docs.astral.sh/uv/reference/settings/).
2. **Ergebnisse.** Versionsmanifest mit Ursprungsrepo, Commit, Release, Medientyp, Schema, Hash, Rechteklasse und Elternobjekten bereitstellen. Auf dem Zielsystem zunächst in Quarantäne laden. Nur freigegebene Quellen und lokale Zielverzeichnisse verwenden. Dateigröße, Prüfsumme, Herausgeber, Format, Nutzungsrecht, zulässige Zeit und Split vor Import prüfen. Ein Hash alleine beweist keine Herkunft.
3. **Plugins.** Über [PyPA Entry Points](https://packaging.python.org/en/latest/specifications/entry-points/) installierte Plugins entdecken, aber erst nach Abgleich mit freigegebenem Katalog laden. Keine Python-Module aus einem Datenmanifest importieren. ONNX, FMUs und native Pakete als ausführbare bzw. potenziell ausführbare Artefakte behandeln. Isoliert und nur nach Prüfung starten.
4. **CI.** [Wiederverwendbare GitHub-Workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows) über `workflow_call` mit festen Eingabetypen und einer geprüften vollständigen Commit-SHA referenzieren. Keine pauschale Secret-Vererbung. Der Consumer checkt seine eigenen Dateien aus. Benötigte gemeinsame Hilfsprogramme explizit als überprüftes Paket installieren.
5. **Dokumentation.** Öffentliches Repo mit Downloadlink zum Release, DOI falls vorhanden, Lizenz, `CITATION.cff`, Modellkarte und Rückverweis im Consumer. Markdown-Links für lesbare Verweise, unveränderliche IDs für die Ausführung.

Beispiel für einen geplanten Paketbezug nach Veröffentlichung. Die Version ist fiktiv. Für eine Offline-Installation vorab einen geprüften lokalen Wheelbestand für die konkrete Plattform bereitstellen.

```toml
[project]
name = "biotechnologylab"
version = "0.1.0"
requires-python = ">=3.12,<3.14"
dependencies = ["bb-research-contracts>=1.0,<2", "bb-research-bench>=1.0,<2"]
```

```powershell
# Nach Freigabe des Lockfiles im jeweiligen Consumer
uv sync --locked
uv run --locked python -m pytest -q
```

Abhängigkeiten vor 1.0 auf explizit unterstützte Minor-Versionen begrenzen. Ein neues Major-Schema liest der alte Consumer nur über einen geprüften Migrationsadapter. Ein unbekanntes Pflichtfeld oder inkompatible Einheit blockiert den Import.

### Gemeinsames Szenario B01 · Ein Fehler wird zum Regressionstest

```mermaid
sequenceDiagram
    participant S as SyntheticDataLab
    participant B as BioTechnologyLab
    participant R as ResearchKit
    participant C as CyberSecurityLab
    S->>B: Synthetische Doppelmaske mit Rechten
    B->>B: IoU 1 und Zählfehler erkennen
    B->>R: Minimales Fixture mit erwartetem Ergebnis
    C->>R: Herkunft des Testartefakts prüfen
    R->>S: Vorabpaket für Vertragstest
    R->>B: Gleiche Vorabversion prüfen
    B->>R: Freigabe oder Regressionsbericht
```

```yaml
proposal_id: B01
source: BioTechnologyLab
target: ResearchKit
package: bb-research-vision
fixture: two-visible-components-merged
rights: synthetic-demo
expected:
  foreground_iou: 1.0
  signed_count_error: -1
allowed_uses: [development, regression]
forbidden_uses: [sealed_evaluation]
required_consumers: [BioTechnologyLab, SyntheticDataLab]
status: proposed
```

Nach einem Merge Vorab-Wheel in beiden Consumer-Suiten testen, Changelog und Migration schreiben, stabile Version veröffentlichen und über getrennte Lockfile-PRs ausrollen. Vorherigen Stand für Rollback behalten. Für eine gemeinsame Metrikänderung alte und neue Auswertung auf denselben Vorhersagen neu rechnen. Kein automatischer Modellwechsel. Ein hinzugefügter Fall ist nach öffentlicher Diskussion kein unberührter Abschlusstest mehr.

**Modelltransfer.** Gleiche Architektur mit zufälliger Initialisierung, allgemeinem Vortraining und biologisch spezialisiertem Vortraining bei gleicher Zielstichprobe vergleichen. Bei Kostenmetriken ist $G=C_{Basis}-C_{Transfer}$, bei zu maximierenden Kennzahlen $G=M_{Transfer}-M_{Basis}$. Negative Werte veröffentlichen. Unbekannte Überschneidungen des Vortrainings mit Testbildern als mögliche Verzerrung kennzeichnen.

## 7. Datenobjekte und Schnittstellen

| Objekt | Typisierte Felder | Invariante |
|---|---|---|
| ObservationUnit | id:str, kind:str, group_id:str, parent_id:str?, rights_ref:str | eine Pflanze oder Probe bleibt eine Einheit über alle Aufnahmen |
| ImageAsset | id:str, unit_id:str, axes:str, shape:int[], captured_at:UTC, calibration_id:str? | Achsenreihenfolge und Skalierung explizit |
| Calibration | sx:float, sy:float, unit:str, source:str, uncertainty:float? | positive Maßstäbe und kompatibler Bildstand |
| InstanceMask | image_id:str, instance_id:str, label:str, rle:str, annotator_ref:str | Kodierung, Pixelursprung und Überlappungsregeln versioniert |
| TraitObservation | trait_id:str, value:float?, unit:str, method_rev:str, quality:str | fehlend ist ein eigener Status, kein Nullmesswert |
| AudioSegment | recording_id:str, start_ms:int, end_ms:int, species_labels:list | Ende exklusiv und innerhalb der Aufnahme |
| MaterialTrial | series_id:str, sample_id:str, loading_mode:str, channels:list | Geometrie erforderlich für Spannungswerte |
| LifeCycleScenario | functional_unit:str, boundary:str, region:str, inventory_rev:str, impact_category:str | keine Summierung über inkompatible Wirkungskategorien |
| StudyFamily | id:str, registry_id:str?, publications:list, cohort_ref:str?, status:str | kein doppeltes Zählen derselben Studie |
| EvidenceClaim | claim_id:str, endpoint:str, scope:str, sources:list, counterevidence:list, decision:str | keine bestätigte Aussage ohne prüfbare Quelle |

```json
{
  "schema": "bio.trait@1",
  "unit_id": "synthetic-rosette-01",
  "image_id": "fixture-B01",
  "group_id": "plant-01",
  "partition": "fixture",
  "calibration": {"sx_mm_per_px": 0.2, "sy_mm_per_px": 0.25},
  "prediction": {"visible_instances": 1, "foreground_pixels": 4, "projected_area_mm2": 0.2},
  "quality": ["synthetic", "uncertainty_not_estimated"],
  "method": "merged-mask-demo@1",
  "rights_ref": "synthetic-demo"
}
```

Das Referenzlabel liegt in einem eigenen Prüfobjekt. Weder der Dateiname im Produktionsdatensatz noch ein Eingabefeld darf die erwartete Blattzahl verraten. Ein Export in ein anderes Repo entfernt nicht freigegebene Personen-, Standort- und Eigentümerdaten. Die Rohquelle verbleibt im ursprünglichen Rechtebereich.

### Gemeinsame Entwicklungsverträge

| Port | Vertrag | Zentrale Invariante |
|---|---|---|
| ArtifactStore | stage, verify, publish, resolve | unveränderliche Objekte, keine Veröffentlichung bei Fehler |
| DatasetAdapter | inspect, normalize, groups, manifest | Einheiten und Zeitbezug explizit, unbekannte Zustände nicht als Nullwert |
| Strategy | fit, reset, predict oder step | Modellprozess hat keinen Zugriff auf Testlabels |
| Evaluator | validate_pairs, score, stratify | fehlende Fälle und nicht definierte Metriken sichtbar |
| ProposalStore | submit, review, supersede | Änderung des Artefaktdigests hebt Freigabe auf |
| Clock | now, available_at | Replay und reale Zeit strikt trennen |

Für CLI, FastAPI und optionale MCP-Tools dieselben Use Cases aufrufen. `POST /v1/runs` erzeugt mit Idempotenzschlüssel einen Job, `GET /v1/runs/{id}` zeigt den Status, `POST /v1/comparisons` lehnt inkompatible Protokolle mit 409 ab. MCP zunächst auf Lesen und Vergleichen beschränken. Keine frei wählbare Shell, URL oder SQL-Anweisung als Agentenparameter.

### Gemeinsames Datenmodell

```mermaid
erDiagram
    DATASET ||--o{ SPLIT : defines
    SPLIT ||--o{ RUN : supplies
    PROTOCOL ||--o{ RUN : governs
    COMPONENT ||--o{ RUN : implements
    RUN ||--o{ PREDICTION : produces
    RUN ||--o{ ARTIFACT : writes
    PREDICTION ||--o{ EVIDENCE : cites
    RUN ||--o{ SCORE : measures
    SCORE }o--|| METRIC : uses
    RUN ||--o{ REVIEW : receives
```

Das Diagramm zeigt die primäre Komponente eines Runs. Weitere Modelle, Promptversionen, Indizes und Simulatoren werden in einer Zuordnung `run_components(run_id, role, component_id, digest)` gespeichert. Eine Prediction kann mehrere Belege referenzieren. Den Katalog gemeinsam genutzter Belege über eine Zuordnungstabelle anbinden.

| Objekt | Pflichtfelder und Typen | Invarianten |
|---|---|---|
| DatasetManifest | id, revision, sha256, source_uri, license_ref, allowed_uses[], sensitivity, group_key, schema_rev | Herkunft und erlaubte Nutzung müssen geklärt sein |
| SplitManifest | id, dataset_digest, method, seed, partitions, exclusions, digest | Keine Gruppe in verschiedenen Partitionen |
| ComponentSpec | id, version, kind, entrypoint, digest, params, capabilities[], license_ref | Aufgelöste Konfiguration archivieren |
| Protocol | id, version, task, input_schema, label_schema, metric_specs[], budget, stop_rules | Keine nachträgliche Änderung beim Ergebnisvergleich |
| RunSpec | id, study_id, protocol_ref, components[], seed, split_ref, environment_ref, config_digest | ID für Ausführung, Fingerprint für Inhalt |
| Prediction | run_id, case_id, status, value, confidence, evidence_ids[], reason_code | Abstention hat leeren Wert und Grund, Erfolg hat wohldefinierten Wert |
| Evidence | id, source_snapshot, locator, extracted_at, valid_from, valid_to, relation | Locator verweist auf konkrete Passage, Region oder Zeitspanne |
| MetricSpec | name, version, unit, direction, population, aggregation, missing_policy | Grenzfälle und Nenner dokumentieren |
| Score | run_id, metric_ref, stratum, estimate, n, lower, upper, method | Fehlender Wert mit Grund, keine stillen Nullen |
| Artifact | id, uri, media_type, size_bytes, digest, access_class, retention | Vertraulichkeit des Ausgangsmaterials vererben |
| Review | artifact_digest, reviewer_role, decision, rationale, reviewed_at | Änderung am Dokument hebt Freigabe auf |

UTC-Zeitstempel in RFC 3339, lokale Rechtsdaten als Kalendertag mit Zuständigkeitsbereich, physikalische Größen immer mit Einheit. Konfidenz nur als Wahrscheinlichkeit kennzeichnen, wenn Ereignis, Referenzpopulation und Kalibrierung definiert sind. Geld in Minor Units oder Decimal, kein gerundeter Displaywert als Recheneingabe. Rohdaten, abgeleitete Tabellen und veröffentlichbare Zusammenfassungen getrennt speichern.

### Maschinenlesbares Minimalformat für Metriken

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["run_id", "metric", "n", "estimate", "status"],
  "properties": {
    "run_id": {"type": "string", "minLength": 1},
    "metric": {"type": "string", "pattern": "^[a-z_]+@[1-9][0-9]*$"},
    "n": {"type": "integer", "minimum": 0},
    "estimate": {"type": ["number", "null"]},
    "status": {"enum": ["ok", "undefined", "failed"]}
  },
  "if": {"properties": {"status": {"const": "ok"}}},
  "then": {"properties": {"estimate": {"type": "number"}, "n": {"minimum": 1}}},
  "else": {"properties": {"estimate": {"type": "null"}}}
}
```

Die vollständige Schemafamilie braucht zusätzlich Wertebereiche je Metrik, Strata, Intervallmethode und Fehlergründe. Zwischen `undefined` etwa bei fehlenden Positivfällen und einem technischen Fehler unterscheiden. Ein Importer validiert erst das Schema, dann Fremdschlüssel und domänenübergreifende Invarianten.

### Datenbankkern für ein lokales Experiment

```sql
CREATE TABLE runs (
  run_id TEXT PRIMARY KEY,
  study_id TEXT NOT NULL,
  protocol_digest TEXT NOT NULL,
  split_digest TEXT NOT NULL,
  component_digest TEXT NOT NULL,
  seed INTEGER NOT NULL,
  attempt INTEGER NOT NULL CHECK (attempt > 0),
  state TEXT NOT NULL,
  UNIQUE(study_id, protocol_digest, split_digest, component_digest, seed, attempt)
);
CREATE TABLE predictions (
  run_id TEXT NOT NULL REFERENCES runs(run_id),
  case_id TEXT NOT NULL,
  group_id TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('ok','abstain','failed')),
  value_json TEXT,
  reason_code TEXT,
  PRIMARY KEY(run_id, case_id),
  CHECK ((status = 'ok' AND value_json IS NOT NULL)
      OR (status <> 'ok' AND value_json IS NULL AND reason_code IS NOT NULL))
);
```

Für diesen Ausschnitt umfasst `component_digest` die aufgelöste Strategie einschließlich Konfiguration und Umgebung. Bei SQLite Fremdschlüssel pro Verbindung aktivieren. Vor Freigabe mit dem Splitmanifest abgleichen, ob alle erwarteten Fälle genau einmal vorliegen. Das SQL erzwingt keine gültige JSON-Struktur. Diese Prüfung übernimmt die Vertragsschicht.

## 8. Benchmark und Aktualisierung

### Entwicklungsstudie LeafCount-01

```json
{
  "study_id": "bio-leaf-001",
  "protocol": "plant.visible_instances@1",
  "dataset": "reviewed-rosettes@1",
  "group_key": "plant_id",
  "partition": "development",
  "strategies": ["exg_components", "watershed", "unet_watershed"],
  "metric": "plant_macro_count_mae@1",
  "direction": "min",
  "seeds": [17, 29, 43],
  "human_click_budget": 0,
  "secondary": ["foreground_iou", "signed_count_bias", "coverage", "peak_vram_mb"],
  "network": "disabled"
}
```

Alle IDs sind vorgeschlagen. Vor dem Start reale Artefakte, Lizenzen und Revisionen auflösen. Bei fehlender Pflanzen-ID keine vermeintlich unabhängigen Pflanzen erfinden. Vergleich abbrechen oder explizit auf eine andere Fragestellung wechseln.

**Primärmetrik.** Für $N$ Pflanzen mit jeweils $T_i$ Aufnahmen wird jede Pflanze gleich gewichtet:

$$
MAE_{plant}=\frac{1}{N}\sum_{i=1}^{N}\frac{1}{T_i}\sum_{t=1}^{T_i}|\hat c_{it}-c_{it}|.
$$

Technische Ausfälle getrennt erfassen. Nur bei vollständigen, gepaarten Vorhersagen oder einer vorher festgelegten Ausfallregel einen Gewinner ausweisen. Bei abstimmungsbedürftigen Annotationen mehrere Referenzpersonen Ergebnisse unabhängig prüfen lassen, Inter-Annotator-Abweichung zeigen und strittige Beispiele dokumentieren.

| Prüfgruppe | Einheit zum Resampling | Unzulässiger Kurzschluss |
|---|---|---|
| Blattmessung | Pflanze | Zeitpunkte als unabhängige Pflanzen zählen |
| Holzmikroskopie | Probe oder Objektträger | Kacheln derselben Probe auf Training und Test verteilen |
| Vogelstimmen | Aufnahme und Standort | überlappende Fenster beiderseits des Splits |
| Gewässer | Messtag oder Gewässer | nahe Pixel als unabhängige Referenzen |
| Material | Prüfserie | späteren Kurvenverlauf für Frühprognose nutzen |
| Literatur | Studienfamilie | Preprint und Journalversion mehrfach werten |

### Was ein fairer Vergleich verlangt

Vor dem ersten Ergebnis die Hypothese, den Anwendungsbereich, Ausschlüsse, Mindestverbesserung, Primärmetrik und maximal akzeptablen Schaden festlegen. Protokolländerungen im Git-Verlauf begründen. Es gibt keinen fachübergreifenden Gesamtscore, der juristische Fehler gegen niedrigere GPU-Kosten verrechnet.

```mermaid
flowchart TD
    H["Hypothese und Budget einfrieren"] --> D["Datenrechte und Gruppen prüfen"]
    D --> V["Train und Entwicklung"]
    V --> K["Kandidat und Schwelle fixieren"]
    K --> T["Versiegelter Test mit Baseline"]
    T --> P["Paarweiser Vergleich und Fehleranalyse"]
    P --> G{"Kriterien erfüllt?"}
    G -->|Ja| R["Review und versionierter Bericht"]
    G -->|Nein| N["Negatives Ergebnis dokumentieren"]
    N --> H
```

| Suite | Zweck | Daten | Ausführung |
|---|---|---|---|
| smoke | Installation und Vertragsprüfung | kleine künstliche Grenzfälle | jeder PR, CPU, offline |
| regression | bekannte Fehler reproduzieren | öffentliche versionierte Fixtures | PR mit betroffenen Komponenten |
| development | Modellwahl und Ablationen | train/dev, beliebig oft, Tests protokolliert | manuell oder geplant |
| release | finale Aussage | zuvor unberührter Holdout | kontrollierter Releasejob |
| external | Übertragbarkeit | andere Quelle, Zeit, Einrichtung, Generator oder Klima | vor weitergehenden Aussagen |

Ein öffentlicher Test mit veröffentlichten Labels ist eine Regressionssuite. Für neue wissenschaftliche Aussagen jeweils frische oder extern verwaltete Testfälle vorsehen. Nach Sichtung fehlerhafter Testfälle betroffene Fälle ins Entwicklungsset der nächsten Generation überführen und die historische Auswertung erhalten.

### Statistische Auswertung

Für gepaarte Scores $s$ pro unabhängiger Einheit $i$:

$$
\Delta=\frac{1}{n}\sum_{i=1}^{n}(s_{B,i}-s_{A,i}).
$$

Bei Kostenmetriken die gewünschte Richtung im Bericht ausdrücklich markieren. Beim Bootstrap dieselben gezogenen Gruppen für A und B verwenden. Nichtadditive Metriken wie PR-AUC auf den gezogenen Rohvorhersagen jeweils vollständig neu berechnen. Für zeitliche Abhängigkeiten Block-Bootstrap, für gepaarte binäre Ergebnisse bei unabhängigen Paaren McNemar, für viele bestätigende Vergleiche beispielsweise Holm-Korrektur verwenden. Konfidenzintervalle, Effektgröße und Fallanzahl ausweisen. Bei wenigen Gruppen Einzelergebnisse und Unsicherheit offenlegen.

- **Fehlerquoten.** Geplante Fälle bleiben im Nenner. Technische Abbrüche, fachliche Enthaltung und falsche Antworten getrennt ausweisen. Bedingte Qualität immer neben Coverage berichten.
- **Kalibrierung.** Brier Score als Mittel von $(p_i-y_i)^2$, Reliability Diagram und ECE mit vorab definierten Bin-Grenzen. Kalibrator auf separater Validierungsmenge fitten. Temperature Scaling, Platt Scaling und Isotonic Regression gegeneinander prüfen.
- **Unsicherheit.** Ensembles, MC Dropout und konforme Vorhersagemengen als optionale Strategien. Garantien konformer Verfahren hängen u. a. von der Austauschbarkeit der Daten ab. Bei Verteilungswechsel Abdeckung erneut messen.
- **Leistung.** Kaltstart separat, Warm-up fest, gleiche Parallelität und Batchgröße, GPU vor Zeitmessung synchronisieren. p50/p95, Durchsatz, Peak RAM/VRAM, Token, Modellgröße und Kosten pro erfolgreichem Fall berichten.
- **Stochastik.** Pilot mit mehreren Seeds, danach Stichprobenumfang nach beobachteter Streuung und kleinster relevanter Differenz planen. Bei RL zusätzlich Interquartilsmittel und Leistungsprofile nach [Agarwal et al.](https://arxiv.org/abs/2108.13264) prüfen.

### Ein neues Verfahren hinzufügen

1. Paper, Lizenz, behauptete Verbesserung, erwartete Fehler und Rechenbudget in `research/papers/` erfassen.
2. Eigenen Adapter mit stabiler ID schreiben. Trainingszugriff über separaten Fit-Port, Inferenz ohne Zugriff auf Labels.
3. Testfälle für leere Eingabe, falsche Version, Timeout, beschädigtes Artefakt und reproduzierbare Ausgabe ergänzen.
4. Identische Daten und Einstellungen auf der Entwicklungssuite wiedergeben. Erst nur eine Komponente wechseln.
5. Zwei Modi unterscheiden. Gleiche Ressourcen beantworten die Effizienzfrage. Gleiches Tuningbudget je Modell beantwortet die Frage nach bestmöglicher Leistung.
6. Schwellenwerte vor dem finalen Test sperren. Baseline und Kandidat im selben Laufkontext ausführen.
7. Ergebnis, Negativbefunde, Kosten, bekannte Grenzen und Migration dokumentieren. Erst nach fachlichem Review in die Referenzkonfiguration übernehmen.
8. Alte Gewichte, Container-Digests und Konfigurationen weiter referenzierbar halten, soweit die Lizenz es zulässt.

Bei einem Versionswechsel von Daten und Modell ein 2×2-Experiment mit altem und neuem Modell auf altem und neuem Korpus durchführen, sofern alle Kombinationen zulässig sind. Damit wird sichtbar, ob das Ergebnis auf bessere Daten oder einen Modellwechsel zurückgeht.

### Aktualisierung ohne Verlust historischer Vergleichbarkeit

Monatlich neue Arbeiten aus arXiv, ACL Anthology, OpenReview, Fachzeitschriften, Modellkarten und offiziellen Projektreleases sichten. Datensatzrevisionen und Schemaänderungen vor jeder neuen Studie prüfen. Jeder Bericht nennt den letzten erfolgreich verifizierten Quellenstand. Eine fehlgeschlagene Synchronisation sichtbar markieren. Kein automatisches Umschalten auf einen neuen Stand.

| Registerfeld | Beispiel oder Regel |
|---|---|
| paper_id, revision, URL | stabile DOI oder arXiv-ID samt tatsächlich geprüfter Version |
| status | Preprint, begutachtete Veröffentlichung, offizielle Dokumentation, eigener Versuch |
| claim und task | konkrete widerlegbare Aussage für genau eine Aufgabe |
| code, weights, data | getrennte Verfügbarkeit, Herkunft, Lizenz, Zugang und Hash |
| protocol_match | gleiche Population, Splits, Informationslage, Metrik und Budget? |
| reproduction | ausstehend, teilweise, reproduziert, widersprüchlich oder blockiert |
| decision | übernehmen, als Alternative behalten, erneut prüfen oder verwerfen |
| revisit | Auslöser wie neue Gewichte, neuer Datensatz, Fehlerkorrektur oder Lizenzänderung |

Die in den Fachkapiteln verlinkten arXiv-Einträge sind Forschungsbeiträge. Veröffentlichungsstatus und Reproduzierbarkeit einzeln bewerten. Eine Publikation allein garantiert weder offene Gewichte noch weiterverteilbare Daten. Alle Links sind Rechercheeinstiege. Vor einer automatisierten Pipeline Zugänglichkeit, aktuelle Nutzungsrechte und konkrete Revision je Quelle fixieren.

## 9. Betrieb und Sicherheit

### Betriebsprofile

| Profil | Bestandteile | Zweck |
|---|---|---|
| CPU lokal | Python 3.12, uv, JSONL oder SQLite, kleine Fixtures, pytest | Jede Demo ohne externe Dienste |
| Einzelne GPU | PyTorch, optional llama.cpp oder Ollama, Modellcache, lokale Messung | Forschung auf der vorhandenen 8-GB-Karte |
| Team | FastAPI, PostgreSQL, Artefaktspeicher, MLflow, OpenTelemetry, React | parallele Studien mit Rollen |
| Skalierung bei Bedarf | isolierte Worker, Queue, Object Storage, Prometheus/Grafana, später Kubernetes | unabhängige Rechen- oder Vertrauensgrenzen |

Die vorhandene Quadro RTX 4000 und RTX 3050 einzeln profilieren. VRAM nicht als automatisch gemeinsamen Speicher planen. Mit CPU-Baselines, kleinen Embeddings, 4B-Quantisierung, kurzem Kontext und Batchgröße eins beginnen. Gewichte, KV-Cache, Aktivierungen und Treiber benötigen gemeinsam Platz. Keine generelle Zusicherung, dass eine bestimmte Variante auf 8 GB läuft. Kleine 2D-Datensätze, eingefrorene Encoder, LoRA/QLoRA und Gradient Accumulation priorisieren. Größere Diffusions- und Videoläufe optional. Ein OOM bleibt im Ergebnis als Ressourcenfehler sichtbar.

**Windows und Linux.** Plattformneutrale Pfade mit pathlib, UTF-8, UTC, reproduzierbare Pfadauflösung über Konfiguration. WSL2-Daten im Linux-Dateisystem halten, wenn viele kleine Dateien gelesen werden. CPU-Vertragstests unter Windows und Ubuntu. GPU-Performance nur innerhalb einer festen Rechnerklasse vergleichen. C++20, CMake, Conan und ONNX nur bei nachweisbarem Inferenzbedarf. Bei nativer Portierung Vorverarbeitung, Eingabe- und Ausgabetensoren mit dokumentierter Toleranz vergleichen.

### Datenfluss und Bedrohungsmodell

| Risiko | Kontrolle | Nachweis |
|---|---|---|
| Datenabfluss über Traces | Positivliste für Felder, keine Rohprompts, personenbezogenen Objekte oder Medien in Telemetrie | künstliche Marker dürfen in Logs und Reports nicht auftauchen |
| Anweisungen in Quellen | Quellen als Daten, getrennte Systemregeln, keine Werkzeugrechte im Extraktor | Dokument mit fremder Handlungsanweisung ändert keine Berechtigung |
| Unsichere Modellartefakte | versionierte erlaubte Quellen, Hash und Herkunft prüfen, bevorzugt Safetensors, keine unkontrollierte Codeausführung | beschädigter Download beendet Import vor Modellstart |
| Paketverwechslung | eindeutige Paketquelle, Lockfile, freigegebene Wheels, Abhängigkeitsprüfung | unbekannter Paketlieferant wird abgelehnt |
| Fremde Medien und Archive | isolierter Decoder, keine Netzrechte, Limits für Größe, Pfade, Auflösung und Rechenzeit | defekte Datei führt zu kontrolliertem Fehler |
| Zugriff auf fremde Fälle | objektbezogene Autorisierung je Abruf, getrennte Stores, minimale Rechte | zweite Testidentität kann Fall und Artefakt nicht lesen |
| Doppelte Ausführung | eindeutiger Schlüssel, atomisches Commit, idempotenter Consumer | wiederholte Zustellung hinterlässt ein finales Ergebnis |
| Vergifteter Cache | Schlüssel enthält Schema, Daten, Rechtebereich, Modell, Code und Parameter | Rollenwechsel oder neues Modell erzwingt getrennten Eintrag |
| Testdaten im Training | isoliertes Testvolume, Hash- und Gruppenprüfung, Zugriff nur im Scorer | absichtlich überlappende ID blockiert Run |
| Fehlerhafte Freigabe | Review mit Artefaktdigest, Audit-Ereignis, unveränderliches Release | nach Änderung ist neue Freigabe nötig |

Datenklassen `public`, `synthetic-reviewed`, `restricted` und `sensitive` explizit setzen. Unbekannte Herkunft bleibt gesperrt. Sensible Verarbeitung standardmäßig deaktiviert. Für eventuelle reale Anwendungen Datenminimierung, Rechtsgrundlage, Löschkonzept, Berechtigungen, Aufbewahrung, Backup-Löschung und ggf. Datenschutz-Folgenabschätzung vorab klären. Ein pseudonymisierter Datensatz kann weiterhin personenbezogen sein. Löschbare Inhalte von unveränderlichen technischen Ereignissen trennen. Keine identifizierenden Werte in einem dauerhaften Audit-Log.

### CI/CD mit geringem Minutenverbrauch

1. **Pull Request.** Nur betroffene Pakete und deren abhängige Consumer-Suites wählen. Erst Formatting, Lint, Typen, Schema- und Importgrenzen. Dann Unit- und Property-Tests. Für gemeinsame Verträge immer die Mini-Suiten aller registrierten Consumer. Keine GPU, keine echten Fälle, keine externen Modellabfragen.
2. **Merge.** Wheels bauen, in frischer Umgebung installieren, CLI und API testen, Docker-Image falls relevant bauen, SBOM erzeugen und Abhängigkeiten prüfen. Ein gesonderter Job testet, dass kein lokaler Workspace-Import ein fehlendes Wheel verdeckt.
3. **Geplanter Dev-Lauf.** Auf kontrolliertem Runner bei neuen Eingaben oder Komponenten Benchmarks mit freigegebenen Entwicklungsdaten starten. Unveränderte teure Features über validierte Caches wiederverwenden. Keine unüberprüften externen Pull Requests auf privaten Runnern.
4. **Release.** Expliziter manueller Start für geschützte Holdouts, Ergebnisreview, Artefakt-Attestierung, Changelog, reproduzierbare Berichtsgenerierung. Kein automatischer Push vertraulicher Dateien. Kosten- und Laufzeitlimit setzen.
5. **Nach Release.** Rollback auf vorherige Artefaktversion testen. Geänderte Quellen und Softwarestände als neue Kandidaten behandeln. Ein geplanter Aktualisierungslauf öffnet bei Bedarf einen überprüfbaren Änderungsvorschlag.

[GitHub empfiehlt das Fixieren von Actions auf vollständige Commit-SHAs](https://docs.github.com/en/actions/reference/security/secure-use). Standardberechtigung `contents: read`, Schreib- und OIDC-Rechte nur in benötigten Releasejobs. Reusable Workflows ebenfalls unveränderlich referenzieren. Keine lang lebenden Veröffentlichungstoken in den Repos. [MLflow Dataset Tracking](https://mlflow.org/docs/latest/dataset) für Datensatzbezug nutzen, die kanonischen Manifeste dennoch im portablen Format behalten.

### Beobachtbarkeit und Wiederherstellung

Ein Trace spannt `resolve → load → preprocess → infer → score → publish` auf. Attribute sind Run-ID, Komponenten-ID, Dauer, Größenklasse und Fehlercode. Keine Falltexte in Span-Namen. Prometheus-Metriken für Queue-Länge, Versuche, Fehlerquoten, Ressourcen und Latenz, keine Fall-IDs als Labels. Im UI zwischen Datenfehler, Modellfehler, Richtlinienabbruch und Infrastrukturfehler unterscheiden.

Nur vorübergehende Netzwerkfehler mit begrenztem Backoff und Jitter erneut versuchen. Fehlerhafte Eingaben und unzulässige Operationen sofort beenden. Ist ein Modell nicht verfügbar, keinen stillen Ersatz im laufenden Benchmark verwenden. Ein expliziter Fallback ist eine eigene Variante. Wiederherstellung monatlich mit Mini-Studie aus Datenmanifest und Artefaktarchiv testen.

## 10. Oberfläche und Implementierungsplan

### Interaktive Forschungsansichten

| Ansicht | Primäre Aktion | Sichtbares Ergebnis |
|---|---|---|
| PlantVision | Referenz, Baseline und Kandidat überblenden | Farblich und durch Muster getrennte Fehlsegmente, Zählfehler, Größe und Kalibrierung |
| Growth Explorer | Zeitpunkt wählen und Kameraperspektive ändern | tatsächliche Messpunkte, fehlende Werte und Intervallband |
| Biodiversity | Region und Zeitfenster vergleichen | vergröberte Verteilung mit Erfassungsaufwand und Unsicherheit |
| Materials | Belastungsart, Serie oder Nutzungsdauer wählen | Kurven, Einheiten und Wechsel des bevorzugten Szenarios |
| Evidence Explorer | Aussage und Gegenposition öffnen | Quelle, Endpunkt, Gültigkeitsbereich, Korrekturstatus und offene Fragen |
| Benchmark | zwei kompatible Runs wählen | gepaarte Differenz, Fallzahl, Streuung, Ressourcen und Fehlbeispiele |

React mit TypeScript, FastAPI und generiertem OpenAPI-Client. ECharts für Zeitreihen, React Flow für Evidenzbeziehungen, optional Three.js für kleine Punktwolken. Im ersten Release genügt ein statischer HTML-Bericht mit lokalen Abbildungen. Erst eine zweite Datenquelle rechtfertigt eine umfangreiche Importoberfläche.

### Backlog für Coding-Agenten

| ID | Abhängigkeit | Arbeitspaket | Abnahme |
|---|---|---|---|
| BIO-00 | – | Projekt, Rechtekatalog, CPU-Fixture, CLI und Modultests | keine Fremddaten für ersten Test erforderlich |
| BIO-01 | BIO-00 | Blattsegmentierung und Zählung | B01 zeigt perfekte Flächen-IoU bei falscher Anzahl, kein Gruppenleck |
| BIO-02 | BIO-01 | Längsschnitt und 3D | zurückgehaltene Pflanze getrennt, kein zukünftiger Messwert im Prognosepfad |
| BIO-03 | BIO-00 | Holztexturen und Mikroskopie | Scanrandkontrolle und dokumentierte Probenherkunft |
| BIO-04 | BIO-00 | Bild- und Audio-Biodiversität | kein präziser geschützter Standort im öffentlichen Export |
| BIO-05 | BIO-00 | Gewässerbeobachtung | ohne unabhängige Referenz keine Qualitätsbehauptung |
| BIO-06 | BIO-00 | Werkstoffserien | ungültige Einheiten und fehlende Geometrie kontrolliert behandelt |
| BIO-07 | BIO-00 | Lebenszyklusvergleich | 50, 40 und 85 aus Referenzbeispiel reproduziert |
| BIO-08 | BIO-00 | Kontroversen und Evidenzgraph | jede überprüfbare Aussage mit Quelle oder explizit ungeklärt |
| BIO-09 | BIO-08 | Studienmetadaten und Replikationsaudit | nicht berichtet, unklar und nicht anwendbar getrennt |
| BIO-10 | BIO-01, zweiter Consumer | gemeinsame Vision-Funktionen freigeben | gleiche Metrikrevision in beiden Repos, Rollback demonstriert |

### Erster Issue als Vorlage

```yaml
id: BIO-01-01
title: Separate foreground agreement from visible instance counting
depends_on: [BIO-00]
labels: [scope:vision, type:feature, priority:high]
inputs: [synthetic_masks, pixel_calibration]
outputs: [foreground_iou, signed_count_error, projected_area_mm2]
tests:
  - merged_instances_perfect_foreground
  - empty_reference_and_prediction
  - invalid_pixel_scale
  - duplicate_instance_pixels
  - missing_calibration_no_physical_area
artifacts: [predictions.jsonl, metrics.json, limitations.md]
```

**Arbeitsauftrag.** Zuerst die beiden eingebetteten Beispiele in eigenständige Tests überführen. Den fachlichen Kern ohne Netzwerk umsetzen. Fehlende Kalibrierung im vollständigen Adapter als Pixelmessung ohne physikalischen Wert erhalten. Neue Methoden über registrierte Strategien ergänzen. Keine Testlabels zum Optimieren verwenden. Änderungen zentraler Bibliotheken als eigenen PR mit Migration und Consumer-Test liefern.

**Priorisierung.** Zuerst BIO-00 und BIO-01 bis zu einem sichtbaren Vergleich abschließen. Dann BIO-07 und ein Dossier aus BIO-08 zur Aussage über biobasierte Verpackungen verbinden. Erst danach weitere Module anhand von Datenrechten und wissenschaftlicher Aussagekraft auswählen. So entstehen ein überzeugender Bildvergleich und ein zweiter Demonstrator für die Prüfung umstrittener Aussagen.

### Definition of Done

- [ ] Frischer Clone startet eine dokumentierte CPU-Demo ohne privaten Schlüssel.
- [ ] Code, Modell, Daten, Split, Umgebung und Konfiguration sind versioniert.
- [ ] Baseline und Kandidat verwenden gleiche zulässige Informationen.
- [ ] Negativfälle, Abbruch, Speichergrenze und Versionsfehler sind getestet.
- [ ] Ergebnis mit Fallzahl, Streuung, Ausfällen, Hardware und Grenzen veröffentlicht oder als noch ungemessen markiert.
- [ ] Quellrechte, Modellbedingungen, Datenschutz und Freigabe der Beispieldaten dokumentiert.
- [ ] CI installiert das gebaute Paket und prüft Windows und Linux entsprechend der Unterstützungsmatrix.
- [ ] Migration und Rückfall auf die letzte funktionierende Version nachvollziehbar.
- [ ] Englisches README, Architekturdiagramm, kurze Demo, Datenkarte, Modellkarte und CITATION.cff aktuell.

### Releasebericht als Vorlage

| Variante | Protokoll und Split | n Gruppen | Primärwert und 95-%-Intervall | Δ zur Referenz | Abdeckung | p95 und VRAM | Entscheidung |
|---|---|---:|---|---|---|---|---|
| Referenz | einzutragen | – | ungemessen | – | – | – | offen |
| Kandidat | einzutragen | – | ungemessen | – | – | – | offen |

Keine erfundenen Beispielwerte als Projektergebnisse übernehmen. Für jedes veröffentlichte Ergebnis einen reproduzierbaren Aufruf und eine Ergebnisdatei verlinken.
