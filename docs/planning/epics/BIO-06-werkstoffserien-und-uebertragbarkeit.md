---
id: BIO-06
title: "Werkstoffserien und Übertragbarkeit"
status: planned
priority: p2
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-06 Werkstoffserien und Übertragbarkeit

## Ziel

Geprüft wird, wie gut sich Struktur-Eigenschafts-Modelle auf andere Prüfserien übertragen.

## Abnahme

Ungültige Einheiten und fehlende Geometrie werden kontrolliert behandelt.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-06-01](../features/BIO-06-01-parser-fuer-pruefserien-von-buchenfurnier.md) | Parser für Prüfserien von Buchenfurnier | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) |
| [BIO-06-02](../features/BIO-06-02-merkmale-und-referenzregression.md) | Merkmale und Referenzregression | [BIO-06-01](../features/BIO-06-01-parser-fuer-pruefserien-von-buchenfurnier.md) |
| [BIO-06-03](../features/BIO-06-03-transfermodelle-und-lernkurven.md) | Transfermodelle und Lernkurven | [BIO-06-02](../features/BIO-06-02-merkmale-und-referenzregression.md) |
| [BIO-06-04](../features/BIO-06-04-leakage-test-fuer-die-fruehprognose.md) | Leakage-Test für die Frühprognose | [BIO-06-03](../features/BIO-06-03-transfermodelle-und-lernkurven.md) |

## Quelle

[Fachkapitel](../../research/biomaterialien-kreislauf.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
