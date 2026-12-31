---
id: BIO-01
title: "Blattsegmentierung und Zählung"
status: planned
priority: p0
depends_on: [BIO-00]
created_at: 2026-12-31
updated_at: 2026-12-31
---

# BIO-01 Blattsegmentierung und Zählung

## Ziel

Von Einzelbildern zu belastbaren Messungen. Kleine nachvollziehbare Verfahren werden bei einem Wechsel der Aufnahmebedingungen mit größeren vortrainierten Modellen verglichen.

## Abnahme

B01 zeigt perfekte Flächen-IoU bei falscher Anzahl. Es gibt kein Gruppenleck.

## Abhängig von

[BIO-00](BIO-00-projektgrundlage.md)

## Features

| Feature | Titel | Abhängig von |
|---|---|---|
| [BIO-01-01](../features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md) | Separate foreground agreement from visible instance counting | [BIO-00-03](../features/BIO-00-03-synthetische-cpu-fixtures-aus-den-eingebetteten-beispielen.md) |
| [BIO-01-02](../features/BIO-01-02-datenzulassung-und-gruppierte-splits.md) | Datenzulassung und gruppierte Splits | [BIO-00-02](../features/BIO-00-02-rechtekatalog-und-manifeste.md) |
| [BIO-01-03](../features/BIO-01-03-klassische-baselines-p0-bis-p2.md) | Klassische Baselines P0 bis P2 | [BIO-01-01](../features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md), [BIO-01-02](../features/BIO-01-02-datenzulassung-und-gruppierte-splits.md) |
| [BIO-01-04](../features/BIO-01-04-instanz-matching-und-zaehlmetriken.md) | Instanz-Matching und Zählmetriken | [BIO-01-01](../features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md) |
| [BIO-01-05](../features/BIO-01-05-kalibrierung-und-projektionsflaeche.md) | Kalibrierung und Projektionsfläche | [BIO-01-01](../features/BIO-01-01-separate-foreground-agreement-from-visible-instance-counting.md) |
| [BIO-01-06](../features/BIO-01-06-gelernte-modelle-p3-und-p4.md) | Gelernte Modelle P3 und P4 | [BIO-01-03](../features/BIO-01-03-klassische-baselines-p0-bis-p2.md), [BIO-01-04](../features/BIO-01-04-instanz-matching-und-zaehlmetriken.md) |
| [BIO-01-07](../features/BIO-01-07-vortrainierter-encoder-und-interaktive-spur-p5.md) | Vortrainierter Encoder und interaktive Spur P5 | [BIO-01-06](../features/BIO-01-06-gelernte-modelle-p3-und-p4.md) |
| [BIO-01-08](../features/BIO-01-08-studie-leafcount-01-und-domaenenwechsel.md) | Studie LeafCount-01 und Domänenwechsel | [BIO-01-03](../features/BIO-01-03-klassische-baselines-p0-bis-p2.md), [BIO-01-04](../features/BIO-01-04-instanz-matching-und-zaehlmetriken.md), [BIO-00-05](../features/BIO-00-05-messwerte-predictions-und-laufzustaende-speichern.md) |
| [BIO-01-09](../features/BIO-01-09-vergleichsansicht-plantvision.md) | Vergleichsansicht PlantVision | [BIO-01-04](../features/BIO-01-04-instanz-matching-und-zaehlmetriken.md), [BIO-00-06](../features/BIO-00-06-berichtsvorlage-als-statisches-html.md) |
| [BIO-01-10](../features/BIO-01-10-annotationen-und-inter-annotator-abweichung.md) | Annotationen und Inter-Annotator-Abweichung | [BIO-01-02](../features/BIO-01-02-datenzulassung-und-gruppierte-splits.md) |

## Quelle

[Fachkapitel](../../research/plantvision.md) und Kapitel 10 des [Leitfadens](../../BLUEPRINT.md).
