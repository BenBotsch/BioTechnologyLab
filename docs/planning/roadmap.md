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
```

## Priorisierung

Zuerst BIO-00 und BIO-01 bis zu einem sichtbaren Vergleich abschließen. Dann BIO-07 und ein Dossier aus BIO-08 zur Aussage über biobasierte Verpackungen verbinden. Erst danach weitere Module anhand von Datenrechten und wissenschaftlicher Aussagekraft auswählen. So entstehen ein überzeugender Bildvergleich und ein zweiter Demonstrator für die Prüfung umstrittener Aussagen.

## Arbeitsauftrag für Coding-Agenten

Zuerst die beiden eingebetteten Beispiele in eigenständige Tests überführen. Den fachlichen Kern ohne Netzwerk umsetzen. Fehlende Kalibrierung im vollständigen Adapter als Pixelmessung ohne physikalischen Wert erhalten. Neue Methoden über registrierte Strategien ergänzen. Keine Testlabels zum Optimieren verwenden. Änderungen zentraler Bibliotheken als eigenen PR mit Migration und Consumer-Test liefern.

## Erster Release

Der erste Release beschränkt sich auf PlantVision, die Messverträge und die Berichtsvorlage. Er nutzt einen statischen HTML-Bericht mit lokalen Abbildungen.
