# Gemeinsame Bibliotheken und Paketbezug

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 381 bis 403, 421 bis 483. Stand der Quelle: 31. Dezember 2026.

## Was gehört wohin?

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

## Wie ein Repo eine Komponente eines anderen lädt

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

## Gemeinsames Szenario B01 · Ein Fehler wird zum Regressionstest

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
