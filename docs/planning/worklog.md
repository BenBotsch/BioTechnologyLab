# Verlauf

Diese Seite hält fest, was beim Aufbau des Projekts entschieden, umgesetzt und geprüft wurde. Der Verlauf eines einzelnen Features steht in seiner Feature-Datei.

## 2026-12-31: Übernahme des Leitfadens

Der Maintainer beauftragte das öffentliche Repository `BenBotsch/BioTechnologyLab`, die Ablage des Leitfadens unter `docs/` und die Ableitung von Epics, Features und Backlog. Der Leitfaden liegt unverändert als [BLUEPRINT.md](../BLUEPRINT.md) im Repository. Die Planungsform stammt aus ResearchKit ([ADR-001](../adr/ADR-001-planning-format.md)).

Die erste Meldung über den Abschluss war zu weit gefasst. Die Prüfung der Abdeckung hatte den Schlussteil des Leitfadens ungeprüft als übernommen gezählt und mehrere beschriebene Themen hatten kein eigenes Feature. Auf Nachfrage des Maintainers wurde das offengelegt. Danach kamen die Epics BIO-11 bis BIO-13, die Architekturthemen in BIO-00, die fehlenden Kopfzeilen und die [Zuordnungstabelle](traceability.md) hinzu. Die Planung umfasst 14 Epics und 93 Features.

## 2026-12-31: Projektgerüst BIO-00-01

Der Maintainer wählte die MIT-Lizenz ([ADR-002](../adr/ADR-002-mit-license.md)) und die Umsetzung in der laufenden Sitzung. Entstanden sind das Paket mit `uv.lock`, die Prüfung der Importgrenzen ([ADR-003](../adr/ADR-003-import-boundaries.md)), ein Installationstest für das Wheel, die CI für Ubuntu und Windows sowie `README.md`, `AGENTS.md`, `SECURITY.md` und `CITATION.cff`. Die Planungsprüfung aus ResearchKit wurde übernommen und läuft in den Tests und in der CI. Die Nachweise stehen in [BIO-00-01](features/BIO-00-01-projektgeruest-mit-uv-und-cpu-ci.md).

Die vier Ansichten, die eine Weboberfläche brauchen, bleiben von ihr abhängig ([ADR-004](../adr/ADR-004-views-depend-on-web-interface.md)).

## 2026-12-31: Einstellungen auf GitHub

Das Repository ist öffentlich und `develop` ist der Standardbranch. Mit Freigabe des Maintainers wurde das private Melden von Schwachstellen aktiviert.

## Commits

| Commit | Inhalt |
|---|---|
| `fd50f4b` | Leitfaden und abgeleitete Planung |
| `b67628f` | fehlende Themen und Zuordnungstabelle |
| `054bbfa` | Projektgerüst, CPU-Prüfungen und MIT-Lizenz |
| `0e74127` | BIO-00-01 auf `review` mit lokalen Nachweisen |
| `d1d1bcc` | Planungsprüfung in Tests und CI, BIO-00-01 abgeschlossen |

## CI-Läufe

| Lauf | Branch | Commit | Ergebnis |
|---|---|---|---|
| [53023389969](https://github.com/BenBotsch/BioTechnologyLab/actions/runs/53023389969) | develop | `0e74127` | erfolgreich unter Ubuntu und Windows |
| [53024045476](https://github.com/BenBotsch/BioTechnologyLab/actions/runs/53024045476) | develop | `d1d1bcc` | erfolgreich |
| [53024045432](https://github.com/BenBotsch/BioTechnologyLab/actions/runs/53024045432) | main | `d1d1bcc` | erfolgreich |

## Nicht geprüft

Das Paket hat noch keine Funktion und es gibt keine Messergebnisse. Die externen Links, die Zahlenangaben zu Datensätzen und die beiden Python-Beispiele aus dem Leitfaden sind nicht geprüft. Die [offenen Punkte](open-questions.md) führen die ausstehenden Entscheidungen.

## Nächster Schritt

BIO-00-03 beginnt nach Entscheidung des Maintainers in einer neuen Sitzung mit diesem Auftrag.

```text
Setze BIO-00-03 (Synthetische CPU-Fixtures aus den eingebetteten Beispielen) um.
Lies zuerst AGENTS.md, die Feature-Datei und ihr Epic. Überführe die zwei
Python-Beispiele aus docs/BLUEPRINT.md in eigenständige Tests ohne Netzwerk.
Führe alle Prüfungen aus AGENTS.md aus, trage die Ergebnisse im Verlauf ein und
committe lokal. Frage vor dem Push. Stelle Entscheidungen als Auswahlfragen mit
Empfehlung.
```
