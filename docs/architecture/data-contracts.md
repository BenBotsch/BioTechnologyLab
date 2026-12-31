# Datenobjekte und Schnittstellen

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 484 bis 614. Stand der Quelle: 31. Dezember 2026.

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

## Gemeinsame Entwicklungsverträge

| Port | Vertrag | Zentrale Invariante |
|---|---|---|
| ArtifactStore | stage, verify, publish, resolve | unveränderliche Objekte, keine Veröffentlichung bei Fehler |
| DatasetAdapter | inspect, normalize, groups, manifest | Einheiten und Zeitbezug explizit, unbekannte Zustände nicht als Nullwert |
| Strategy | fit, reset, predict oder step | Modellprozess hat keinen Zugriff auf Testlabels |
| Evaluator | validate_pairs, score, stratify | fehlende Fälle und nicht definierte Metriken sichtbar |
| ProposalStore | submit, review, supersede | Änderung des Artefaktdigests hebt Freigabe auf |
| Clock | now, available_at | Replay und reale Zeit strikt trennen |

Für CLI, FastAPI und optionale MCP-Tools dieselben Use Cases aufrufen. `POST /v1/runs` erzeugt mit Idempotenzschlüssel einen Job, `GET /v1/runs/{id}` zeigt den Status, `POST /v1/comparisons` lehnt inkompatible Protokolle mit 409 ab. MCP zunächst auf Lesen und Vergleichen beschränken. Keine frei wählbare Shell, URL oder SQL-Anweisung als Agentenparameter.

## Gemeinsames Datenmodell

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

## Maschinenlesbares Minimalformat für Metriken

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

## Datenbankkern für ein lokales Experiment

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
