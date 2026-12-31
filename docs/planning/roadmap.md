# Roadmap

Die Reihenfolge folgt Abhängigkeiten und keinen Terminen.

```mermaid
flowchart TD
    BIO00["BIO-00 Projektgrundlage"] --> BIO01["BIO-01 Blattsegmentierung und Zählung"]
    BIO01["BIO-01 Blattsegmentierung und Zählung"] --> BIO02["BIO-02 Zeitverläufe und 3D-Punktwolken"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO03["BIO-03 Holztexturen und Mikroskopie"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO04["BIO-04 Wildlife und Bioakustik"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO05["BIO-05 Gewässerbeobachtung"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO06["BIO-06 Werkstoffserien und Übertragbarkeit"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO07["BIO-07 Lebenszyklusvergleich"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO08["BIO-08 Kontroversen und Evidenzgraph"]
    BIO08["BIO-08 Kontroversen und Evidenzgraph"] --> BIO09["BIO-09 Studienmetadaten und Replikationsaudit"]
    BIO01["BIO-01 Blattsegmentierung und Zählung"] --> BIO10["BIO-10 Gemeinsame Vision-Funktionen"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO11["BIO-11 Plattform und Oberfläche"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO12["BIO-12 Benchmarking und Aktualisierung"]
    BIO00["BIO-00 Projektgrundlage"] --> BIO13["BIO-13 Betrieb und Sicherheit"]
```

## Arbeitspakete im Wortlaut

Die Tabelle und die Issue-Vorlage stehen so in Kapitel 10 des [Leitfadens](../BLUEPRINT.md).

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

## Priorisierung

Zuerst BIO-00 und BIO-01 bis zu einem sichtbaren Vergleich abschließen. Dann BIO-07 und ein Dossier aus BIO-08 zur Aussage über biobasierte Verpackungen verbinden. Erst danach weitere Module anhand von Datenrechten und wissenschaftlicher Aussagekraft auswählen. So entstehen ein überzeugender Bildvergleich und ein zweiter Demonstrator für die Prüfung umstrittener Aussagen.

Die Epics BIO-11 bis BIO-13 kommen in dieser Priorisierung des Leitfadens nicht vor. Von ihren Features ist nur nötig, was ein Abnahmekriterium der zuerst bearbeiteten Arbeitspakete verlangt.

## Arbeitsauftrag für Coding-Agenten

Zuerst die beiden eingebetteten Beispiele in eigenständige Tests überführen. Den fachlichen Kern ohne Netzwerk umsetzen. Fehlende Kalibrierung im vollständigen Adapter als Pixelmessung ohne physikalischen Wert erhalten. Neue Methoden über registrierte Strategien ergänzen. Keine Testlabels zum Optimieren verwenden. Änderungen zentraler Bibliotheken als eigenen PR mit Migration und Consumer-Test liefern.

## Erster Release

Der erste Release beschränkt sich auf PlantVision, die Messverträge und die Berichtsvorlage. Er nutzt einen statischen HTML-Bericht mit lokalen Abbildungen.
