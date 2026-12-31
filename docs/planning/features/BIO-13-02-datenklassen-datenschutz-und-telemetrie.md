---
id: BIO-13-02
title: "Datenklassen, Datenschutz und Telemetrie"
epic: BIO-13
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-00-02]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-02 Datenklassen, Datenschutz und Telemetrie

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Sensible Daten gelangen weder in Logs noch in Berichte.

## Umfang

- Positivliste für Telemetriefelder
- Sensible Verarbeitung standardmäßig aus
- Vorabklärung von Rechtsgrundlage, Löschkonzept und Aufbewahrung für reale Anwendungen

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Künstliche Marker tauchen in Logs und Reports nicht auf
- [ ] Unbekannte Herkunft bleibt gesperrt
- [ ] Löschbare Inhalte sind von unveränderlichen Ereignissen getrennt

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `canary_markers_never_appear_in_logs`

## Erwartete Artefakte

- `SECURITY.md`

## Abhängig von

[BIO-00-02](BIO-00-02-rechtekatalog-und-manifeste.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
