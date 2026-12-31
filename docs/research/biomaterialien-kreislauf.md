# Biobasierte Materialien und Kreislaufwirtschaft

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 223 bis 272. Stand der Quelle: 31. Dezember 2026.

## BIO-06 · Werkstoffdaten und Übertragbarkeit

Der [Zenodo-Datensatz zu europäischem Buchenfurnier](https://zenodo.org/records/17208606) umfasst 402 Dateien in 20 Prüfserien für Zug-, Druck- und Scherversuche. Eine Datei ist nicht automatisch eine unabhängige Probe. Vor der Auswertung Zuordnung von Serie, Proben-ID, Geometrie, Belastungsart, Feuchtezustand und Messkanälen prüfen. Die Daten betreffen Furnier. Aus den Messwerten keine Eigenschaften eines vollständigen Verbundprodukts behaupten.

| Arbeitsschritt | Verfahren | Prüfung |
|---|---|---|
| Parser | einheitliche Kanalnamen, SI-Konvertierung, dokumentierte Vorzeichen | unbekannte Einheit blockiert Berechnung |
| Referenz | robuste lineare Regression auf vorab definiertem Bereich | plausibler Achsenmaßstab und Residuen |
| Merkmale | Steigung, Maximum, Flächenintegral mit Trapezregel | unterschiedliche Belastungsarten getrennt |
| Modell | Ridge, Random Forest, CatBoost, Gaussian Process | ganze Prüfserie zurückhalten |
| Transfer | Lernkurven bei 1, 3 und mehreren Serien | Datenmenge und Streuung je Serie angeben |

Für einen axialen Zugversuch mit ausreichenden Metadaten gelten technische Spannung $\sigma=F/A_0$ und Dehnung $\epsilon=\Delta L/L_0$. Bei $F$ in N und Querschnitt in mm² ergibt sich MPa. Eine Steigung $E=\Delta\sigma/\Delta\epsilon$ ist nur im geeigneten elastischen Bereich und bei belastbarer Dehnungsmessung als Elastizitätsmodul interpretierbar. Fehlende Geometrie begrenzt die Aussage auf Kraft und Weg. Bei Scherung getrennte fachliche Definitionen verwenden.

**Leakage-Test.** Bei Vorhersage des späteren Maximalkraftwerts nur ein vorab festgelegtes frühes Kurvenfenster zulassen. Gesamtdauer, finale Punktzahl oder Dateiname können das spätere Ergebnis verraten. Dieselbe Auswertung einmal mit Dummy-Eingabe und einmal mit Metadaten allein wiederholen.

## BIO-07 · Welches Material erfüllt dieselbe Funktion mit geringerer Belastung?

Eine biobasierte Herkunft beschreibt die Rohstoffquelle. Biologische Abbaubarkeit und Kompostierbarkeit sind separate Eigenschaften mit konkreten Umgebungsbedingungen. Die [EU-Kommission](https://environment.ec.europa.eu/topics/plastics/bio-based-biodegradable-and-compostable-plastics_en) behandelt diese Unterscheidung ausdrücklich.

Die Demo vergleicht zwei fiktive Behälter für 1.000 gleichwertige Nutzungen. Funktionseinheit, Last, Haltbarkeit, Ausschuss, Strommix, Reinigung und Lebensende vor der Auswertung festlegen. [openLCA](https://www.openlca.org/) eignet sich für die Modellierung. Die Softwarelizenz gilt nicht automatisch für Inventardatenbanken. [JRC DataM Bioeconomy](https://datam.jrc.ec.europa.eu/datam/area/BIOECONOMY) liefert aggregierten Kontext zu Biomasseströmen, jedoch keine produktspezifische Umweltbilanz.

Für $N$ Nutzungen, $r$ verlässlich erreichte Nutzungen je Gegenstand, einmalige Belastung $p$, laufende Belastung $u$ und Belastung am Lebensende $e$ lautet das vereinfachte Szenario

$$
I(N)=\lceil N/r\rceil(p+e)+Nu.
$$

Mit einheitlicher Wirkungskategorie rechnen, etwa kg CO₂e. Wasser, Fläche und Abfall als separate Achsen ausweisen. Keine Addition heterogener Einheiten. Die folgende Rechnung ist eine Sensitivitätsanalyse ohne empirische Produktbehauptung.

```python
from math import ceil, isclose

def impact(n, life, production, use, end):
    if type(n) is not int or type(life) is not int or n < 0 or life < 1:
        raise ValueError("invalid count")
    return ceil(n / life) * (production + end) + n * use

a = impact(1000, 1, 0.045, 0, 0.005)
b = impact(1000, 25, 0.65, 0.01, 0.10)
short = impact(1000, 10, 0.65, 0.01, 0.10)
assert all(isclose(v, t) for v, t in zip((a, b, short), (50, 40, 85)))
assert a > b and a < short
print(a, b, short)
```

Bei 25 Nutzungen liegt B mit 40 unter A mit 50. Bei zehn Nutzungen steigt B auf 85. Dadurch kehrt sich die Rangfolge um. Für unvollständige Lebenszyklen berücksichtigt dieses Modell die komplette Herstellung auch des letzten Exemplars. Als Erweiterung Nutzungsdauer und Reinigungsaufwand gemeinsam variieren, Verteilungen begründen, Monte-Carlo-Seeds fixieren und das Ergebnis als Anteil der Szenarien mit Vorteil berichten. Keine Kausalität aus einer beliebig gewählten Eingangsverteilung ableiten.
