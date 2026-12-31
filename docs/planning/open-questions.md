# Offene Punkte

Diese Punkte fielen bei der Übernahme des Leitfadens auf und brauchen eine Entscheidung des Maintainers.

| Punkt | Beschreibung |
|---|---|
| ResearchKit | Der Leitfaden nennt ResearchKit als geplant. Am 31. Dezember 2026 enthält das Repo die Pakete `bb-research-contracts`, `bb-research-bench` und `bb-research-testkit`. Ein `bb-research-vision` gibt es nicht. |
| Überschneidung | Teile von BIO-00-05 und BIO-01-08 können bereits durch ResearchKit abgedeckt sein. |
| Referenzmessungen | BIO-05 nennt keinen unabhängigen Referenzdatensatz für Chlorophyll-a. |
| Zweiter Consumer | BIO-10 setzt voraus, dass SyntheticDataLab dieselbe Maskenfunktion mit identischer Semantik nutzt. |
| Quellen | Die Links im [Quellenregister](../research/register.md) sind noch nicht geprüft. |
| Zahlenangaben | Angaben zu Datensätzen wie Bild-, Datei- und Artenzahlen stammen aus dem Leitfaden und sind nicht nachgeprüft. |
| Prioritäten der zusätzlichen Epics | Die Prioritäten von BIO-11 bis BIO-13 sind ein Vorschlag. Die Reihenfolge im Leitfaden enthält diese Epics nicht. |
| Themen mit Status `idea` | Sie sind an eine Bedingung geknüpft oder haben noch keine Datengrundlage. |
| Beispiele im Leitfaden | Die beiden Python-Beispiele wurden noch nicht ausgeführt. BIO-00-03 überführt sie in Tests. |
| Kopie der Planungsprüfung | `scripts/template_drift.toml` in ResearchKit führt BioTechnologyLab nicht als Nutzer von `scripts/validate_planning.py`. Abweichungen der Kopie werden dort deshalb nicht gemeldet. |
| Importgrenzen | [ADR-003](../adr/ADR-003-import-boundaries.md) ist ein Vorschlag und noch nicht bestätigt. |
| CI auf `main` | Für den Push von `0e74127` erschien auf `main` kein Lauf. Die Ursache wurde nicht untersucht. Der Lauf zu `d1d1bcc` war erfolgreich. |
