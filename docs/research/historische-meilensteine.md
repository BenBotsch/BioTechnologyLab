# Historische Meilensteine

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 49 bis 75. Stand der Quelle: 31. Dezember 2026.

## Historische Meilensteine als Recherchepfad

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
