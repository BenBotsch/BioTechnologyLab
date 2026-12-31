# Ideen und noch nicht zugeordnete Themen

Der Leitfaden beschreibt diese Themen ohne eigenes Arbeitspaket. Sie sind deshalb kein Feature. Eine Aufnahme ins Backlog braucht eine Entscheidung.

| Thema | Beschreibung im Leitfaden | Quelle |
|---|---|---|
| HTTP-API und MCP | `POST /v1/runs`, `GET /v1/runs/{id}`, `POST /v1/comparisons` mit 409 bei inkompatiblen Protokollen, MCP nur lesend | [Datenverträge](../architecture/data-contracts.md) |
| Web-Oberfläche | React mit TypeScript, FastAPI, ECharts, React Flow, optional Three.js | [Ansichten](../architecture/ui.md) |
| Ansicht Benchmark | gepaarte Differenz, Fallzahl, Streuung, Ressourcen und Fehlbeispiele zweier Runs | [Ansichten](../architecture/ui.md) |
| Teamprofil | FastAPI, PostgreSQL, Artefaktspeicher, MLflow, OpenTelemetry | [Betrieb](../architecture/operations-and-security.md) |
| Skalierung | isolierte Worker, Queue, Object Storage, Prometheus, Grafana, Kubernetes | [Betrieb](../architecture/operations-and-security.md) |
| Sicherheitskontrollen | zehn Risiken mit Kontrolle und Nachweis | [Betrieb](../architecture/operations-and-security.md) |
| CI/CD-Stufen | Pull Request, Merge, geplanter Lauf, Release, Nachlauf | [Betrieb](../architecture/operations-and-security.md) |
| Beobachtbarkeit und Wiederherstellung | Trace-Kette, Retry-Regeln, monatliche Wiederherstellungsprobe | [Betrieb](../architecture/operations-and-security.md) |
| Literatursichtung | monatliche Sichtung mit Registerfeldern | [Benchmarking](../research/benchmarking.md) |
| Native Inferenz | C++20, CMake, Conan und ONNX nur bei nachgewiesenem Bedarf | [Betrieb](../architecture/operations-and-security.md) |
| Fachgebiete ohne Arbeitspaket | industrielle und marine Biotechnologie, Lebensmittel, Tierwohl, synthetische Biologie | [Fachlandkarte](../research/profil-und-fachlandkarte.md) |
