---
id: BIO-08
title: "Kontroversen und Evidenzgraph"
status: planned
priority: p1
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-08 Kontroversen und Evidenzgraph

## Ziel

Geprüft wird, was belegt und was umstritten ist. Quellen, Methodenunterschiede, Gegenbelege und offene Fragen werden sichtbar.

## Abnahme

Jede überprüfbare Aussage hat eine Quelle oder ist ausdrücklich als ungeklärt markiert.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-08-01](../features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) | Datenmodell für Behauptungen und Studienfamilien | [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-08-02](../features/BIO-08-02-quellenadapter-fuer-studienmetadaten.md) | Quellenadapter für Studienmetadaten | [BIO-08-01](../features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) |
| [BIO-08-03](../features/BIO-08-03-erstes-dossier-zu-biobasierten-verpackungen.md) | Erstes Dossier zu biobasierten Verpackungen | [BIO-07-01](../features/BIO-07-01-szenariomodell-mit-referenzbeispiel.md), [BIO-08-01](../features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) |
| [BIO-08-04](../features/BIO-08-04-retrieval-vergleich.md) | Retrieval-Vergleich | [BIO-08-02](../features/BIO-08-02-quellenadapter-fuer-studienmetadaten.md) |
| [BIO-08-05](../features/BIO-08-05-zusammenfassung-vergleichbarer-schaetzer.md) | Zusammenfassung vergleichbarer Schätzer | [BIO-08-01](../features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) |
| [BIO-08-06](../features/BIO-08-06-weitere-dossiers-aus-dem-katalog.md) | Weitere Dossiers aus dem Katalog | [BIO-08-03](../features/BIO-08-03-erstes-dossier-zu-biobasierten-verpackungen.md) |
| [BIO-08-07](../features/BIO-08-07-ansicht-evidence-explorer.md) | Ansicht Evidence Explorer | [BIO-08-03](../features/BIO-08-03-erstes-dossier-zu-biobasierten-verpackungen.md), [BIO-11-03](../features/BIO-11-03-web-oberflaeche-als-grundgeruest.md) |
| [BIO-08-08](../features/BIO-08-08-historischer-zeitstrahl.md) | Historischer Zeitstrahl | [BIO-08-01](../features/BIO-08-01-datenmodell-fuer-behauptungen-und-studienfamilien.md) |
| [BIO-08-09](../features/BIO-08-09-evidenzmatrix-und-studienueberblicke-aus-der-fachlandkarte.md) | Evidenzmatrix und Studienüberblicke aus der Fachlandkarte | [BIO-08-03](../features/BIO-08-03-erstes-dossier-zu-biobasierten-verpackungen.md) |

## Quelle

[Fachkapitel](../../research/bioevidence.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
