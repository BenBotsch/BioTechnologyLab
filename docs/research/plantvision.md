# PlantVision und digitale Morphometrie

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 77 bis 180. Stand der Quelle: 31. Dezember 2026.

## BIO-01 · Von Einzelbildern zu belastbaren Messungen

**Datengrundlage.** [PlantCV](https://plantcv.org/about) ist eine modulare Open-Source-Referenz für Pflanzenphänotypisierung. [MIAPPE](https://www.miappe.org/overview/) ist eine Grundlage für Versuchsmetadaten. Die [CVPPP-Challenge](https://www.plant-phenotyping.org/CVPPP2014-dataset) beschreibt Blattsegmentierung und verweist beim alten Download auf die Datensatzseite. Daher keinen stillen Download vom historischen Link in die CI einbauen. Datenzugang und erlaubte Weitergabe vor jeder Aufnahme in ein Release dokumentieren.

Zwei aktuelle Forschungsrichtungen liefern gezielte Gegenproben. [ReLeaf, Mai 2026](https://arxiv.org/abs/2605.03784) untersucht Arten- und Domänenwechsel und beschreibt Blattmasken für 23 Pflanzenarten. [LeafInst, März 2026](https://arxiv.org/abs/2603.03616) behandelt Blätter von Jungbäumen in Freilandaufnahmen. Die publizierten Ergebnisse sind keine eigenen Messwerte. Für einen direkten Vergleich jeweils Labeldefinition, tatsächliche Verfügbarkeit, Splits und Originalmetrik übernehmen. Sonst die eigene Studie gesondert kennzeichnen.

| Variante | Implementierung | Zu prüfende Annahme |
|---|---|---|
| P0 | Median der Trainingszählungen und immer leerer Maskenprädiktor als Negativkontrollen | Mehrwert gegenüber Häufigkeiten |
| P1 | Farbindex, Otsu, Morphologie, verbundene Komponenten | reicht Kontrast bei kontrollierter Beleuchtung? |
| P2 | Distanztransformation, lokale Maxima und markerbasiertes Watershed | verbessert Trennung überlappender Blätter die Zählung? |
| P3 | U-Net oder DeepLabV3+ mit festem Instanz-Nachschritt | verbessert räumlicher Kontext die Vordergrundmaske? |
| P4 | Mask R-CNN oder Mask2Former | lohnt die direkte Instanzvorhersage? |
| P5 | eingefrorener visueller Encoder und kleiner Decoder, optional SAM-basierte Interaktion | wie viel annotierte Fläche oder menschliche Hilfe wird benötigt? |

**Faire Bedingungen.** Ein manuell gesetzter Punkt pro Blatt verrät bereits die Anzahl. Promptbasierte Ansätze daher in eigenen Spuren für vollautomatische Eingaben, feste Klickbudgets und interaktive Korrektur testen. Kein Referenzrechteck als automatische Eingabe deklarieren. Für den 8-GB-Rechner zunächst P1, P2 und ein kleines U-Net mit 256er oder 512er Ausschnitten testen. GPU-Speicher messen. Niemals aus einem erfolgreichen kleinen Batch die Machbarkeit des gesamten Modells ableiten.

```mermaid
flowchart TD
    A["Original und Pflanzen-ID"] --> B["Gruppen und Aufnahmeorte aufteilen"]
    B --> C["Training und Validierung"]
    C --> D["Schwellen und Gewichte einfrieren"]
    D --> E["Test mit bekannter Kamera"]
    D --> F["Test mit neuer Kamera"]
    D --> G["Test mit neuer Art"]
    E --> H["Fehler pro Pflanze und Umgebung"]
    F --> H
    G --> H
```

**Splits.** Alle Zeitpunkte, Bildausschnitte und augmentierten Varianten derselben Pflanze gehören in dieselbe Partition, wenn die Generalisierung auf neue Pflanzen bewertet wird. Eine separate Prognoseaufgabe darf frühere Zeitpunkte derselben Pflanze sehen. Ein neuer Kameratyp und eine neue Art sind zwei verschiedene Verteilungswechsel. Sind beide vollständig gekoppelt, nur den kombinierten Wechsel behaupten.

## Formeln und Fehlerklassen

Für RGB-Kanäle auf vergleichbarer Skala dient $ExG=2G-R-B$ als einfache Grünbetonung. Die Schwelle auf Development-Daten festlegen. Farbkarte, Weißabgleich und Hintergrund dokumentieren. Eine grüne Fläche ist kein Nachweis biologischer Gesundheit.

Für vorhergesagte Vordergrundpixel $P$ und Referenz $G$:

$$
IoU=\frac{|P\cap G|}{|P\cup G|},\qquad
Dice=\frac{2|P\cap G|}{|P|+|G|}.
$$

Zwei leere Masken separat als korrekt leer zählen und für die hier gewählte Vordergrund-IoU aus dem Mittel ausschließen. Bei nur einer leeren Maske ist IoU null. Metriken pro Bild berechnen, dann pro Pflanze mitteln. Für Instanzen über maximale zulässige eindeutige Paarung mit vorab fixierter IoU-Schwelle auswerten. Im Fall weniger überlappender Objekte Hungarian Matching mit expliziten Dummy-Zuordnungen und priorisierter Trefferzahl. Splits, Verschmelzungen, Auslassungen und falsche Instanzen einzeln zählen.

$$
MAE_{count}=\frac{1}{n}\sum_i |\hat c_i-c_i|,\qquad
Bias_{count}=\frac{1}{n}\sum_i(\hat c_i-c_i).
$$

Ein Bias von null kann durch gleich häufige Über- und Unterzählungen entstehen. Primär den Zähl-MAE pro Pflanze zeigen. Bei kalibrierter orthogonaler Projektion ist $A=N_{px}s_xs_y$. Ohne Maßstab nur Pixelwerte ausgeben. Projektionsfläche ist weder Blattoberfläche noch Biomasse. Bei Perspektive zuerst Ebenenkalibrierung oder geometrisch passende Referenz verlangen.

## Ausführbare CPU-Demo A

Als `plant_demo.py` speichern und mit `python plant_demo.py` unter Python 3.12 ausführen. Die kleinen Masken sind rein geometrisch. Sie demonstrieren den Unterschied zwischen Flächen- und Instanzfehler.

```python
from math import isclose, isfinite

def measure(truth, pred, sx, sy):
    if not all(isfinite(v) and v > 0 for v in (sx, sy)):
        raise ValueError("invalid calibration")
    def merge(instances):
        pixels = set()
        for mask in instances:
            if not mask or pixels & mask:
                raise ValueError("expected nonempty disjoint visible masks")
            pixels.update(mask)
        return pixels
    a, b = merge(truth), merge(pred)
    return {
        "iou": len(a & b) / len(a | b) if a | b else None,
        "count_error": len(pred) - len(truth),
        "area_mm2": len(b) * sx * sy,
    }

gold = [{(0, 0), (0, 1)}, {(1, 0), (1, 1)}]
merged = [gold[0] | gold[1]]
result = measure(gold, merged, 0.2, 0.25)
assert result["iou"] == 1 and result["count_error"] == -1
assert isclose(result["area_mm2"], 0.2)
assert measure([], [], 1, 1)["iou"] is None
assert measure(gold, [], 1, 1)["iou"] == 0
print(result)
```

Erwartet werden perfekte Vordergrund-IoU, ein übersehenes Blatt und 0,2 mm² Projektionsfläche. Das Ergebnis erklärt, weshalb die Demo zwei Metriken und eine Instanzansicht braucht.

## BIO-02 · Zeitverläufe und 3D-Punktwolken

Der Datensatz [Arabidopsis 3D+T](https://zenodo.org/records/5205562) enthält wiederholte Punktwolken von fünf Pflanzen sowie für einen Teil der Aufnahmen Skelettgraphen. Er eignet sich für eine Machbarkeitsstudie, nicht für belastbare Aussagen über ganze Arten. Einen Durchlauf pro zurückgehaltener Pflanze zeigen. Einheit und räumliche Skalierung vor metrischen Größen prüfen.

Für eine positive Projektionsfläche ist die mittlere logarithmische Änderungsrate zwischen zwei Messzeitpunkten

$$
r=\frac{\ln(A_2/A_1)}{t_2-t_1}.
$$

Bei 40 und 50 cm² im Abstand von zwei Tagen ergibt sich rund $0{,}1116$ pro Tag. Änderungen durch Blattstellung oder Kamerabewegung als alternative Erklärung sichtbar machen. Bei fehlendem oder nicht positivem Wert keine Rate berechnen. Persistenz und lineare Extrapolation gegen Splines, robuste Zustandsmodelle und Gaußprozesse testen. Für Prognosen nur frühere Beobachtungen verwenden. Glättung mit späteren Werten ist eine retrospektive Analyse.

**3D-Experiment.** Mit Open3D oder PCL Punktwolken im dokumentierten Koordinatensystem anzeigen. Pro Zeitpunkt Bounding Box, Projektion und Anzahl zusammenhängender Komponenten bestimmen. Messstabilität bei veränderter Punktdichte testen. Für eine 3D-Ansicht und einen 2D-Vergleich desselben Objekts ausschließlich tatsächlich gekoppelte Aufnahmen nutzen. Das gemeinsame DynamicsKit kann die Zeitbasis und numerische Filter liefern.
