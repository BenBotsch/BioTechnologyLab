---
id: BIO-13-11
title: "Beobachtbarkeit"
epic: BIO-13
status: planned
priority: p2
owner: unassigned
depends_on: [BIO-00-05]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-13-11 Beobachtbarkeit

Epic [BIO-13](../epics/BIO-13-betrieb-und-sicherheit.md) Betrieb und Sicherheit

## Ziel

Fehlerursachen sind ohne Falltexte erkennbar.

## Umfang

- Trace `resolve → load → preprocess → infer → score → publish`
- Metriken für Queue-Länge, Versuche, Fehlerquoten, Ressourcen und Latenz

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Span-Namen enthalten keine Falltexte und Labels keine Fall-IDs
- [ ] Datenfehler, Modellfehler, Richtlinienabbruch und Infrastrukturfehler sind unterschieden

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `span_names_contain_no_case_text`

## Erwartete Artefakte

- `application/`

## Abhängig von

[BIO-00-05](BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md)

## Quelle

[Fachkapitel](../../architecture/operations-and-security.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
