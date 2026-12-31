---
id: BIO-07-02
title: "Sensitivität und Monte-Carlo"
epic: BIO-07
status: planned
priority: p1
owner: unassigned
depends_on: [BIO-07-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-07-02 Sensitivität und Monte-Carlo

Epic [BIO-07](../epics/BIO-07-lebenszyklusvergleich.md) Lebenszyklusvergleich

## Ziel

Die Abhängigkeit der Rangfolge von den Annahmen ist sichtbar.

## Umfang

- Nutzungsdauer und Reinigungsaufwand gemeinsam variieren
- Begründete Verteilungen und fixierte Seeds

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Das Ergebnis ist der Anteil der Szenarien mit Vorteil
- [ ] Aus einer beliebig gewählten Verteilung folgt keine Kausalaussage

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `fixed_seed_is_reproducible`

## Erwartete Artefakte

- `reports/`

## Abhängig von

[BIO-07-01](BIO-07-01-szenariomodell-mit-referenzbeispiel.md)

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
