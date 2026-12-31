# Architektur und Design Patterns

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 337 bis 380, 404 bis 420. Stand der Quelle: 31. Dezember 2026.

## GitHub-Beschreibung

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

## Design Patterns als konkrete Entscheidungen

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
