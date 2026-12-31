---
id: BIO-05-02
title: "Chlorophyll-a-Regression mit zugeordneten Referenzen"
epic: BIO-05
status: idea
priority: p2
owner: unassigned
depends_on: [BIO-05-01]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-05-02 Chlorophyll-a-Regression mit zugeordneten Referenzen

Epic [BIO-05](../epics/BIO-05-gewaesserbeobachtung.md) Gewässerbeobachtung

## Ziel

Regressionsverfahren werden gegen geprüfte Messungen verglichen.

## Umfang

- Robuste lineare Regression, Random Forest, CatBoost und Quantilregression
- Zuordnungstoleranzen vor der Auswertung fixieren

## Nicht enthalten

Es gelten die Grenzen des Leitfadens.

## Abnahme

- [ ] Benachbarte Pixel eines Messpunkts zählen nicht als unabhängig
- [ ] Ganze Messtage oder Gewässer sind zurückgehalten
- [ ] Mit einem See gibt es keine Aussage über andere Gewässer

Zusätzlich gilt die [Definition of done](../definition-of-done.md).

## Tests

- `pixels_of_one_reference_are_one_unit`
- `held_out_day_is_isolated`

## Erwartete Artefakte

- `protocols/`

## Abhängig von

[BIO-05-01](BIO-05-01-datenabdeckung-und-wolkenmasken-fuer-den-yliki-see.md)

## Quelle

[Fachkapitel](../../research/mikroskopie-biodiversitaet-umwelt.md)

## Verlauf

- 2026-12-31: Aus dem Leitfaden abgeleitet. Noch keine Umsetzung und keine Messung.
- 2026-12-31: Es sind noch keine freigegebenen Referenzmessungen benannt.
