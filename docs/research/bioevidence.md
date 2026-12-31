# BioEvidence und kontroverse Themen

> Unveränderter Auszug aus dem [Leitfaden](../BLUEPRINT.md), Zeilen 273 bis 336. Stand der Quelle: 31. Dezember 2026.

## BIO-08 · Was ist belegt, was ist umstritten?

Der Benutzer wählt eine Behauptung, beispielsweise „Ein biobasierter Behälter verursacht weniger Emissionen“. Das System fragt nach Vergleichsprodukt, Funktionseinheit, Zeitraum und Systemgrenze. Es zeigt Primärquellen, Methodenunterschiede, Gegenbelege und offene Fragen. Die oben berechnete Umkehr der Rangfolge wird als Annahmeeffekt hervorgehoben.

```mermaid
flowchart TD
    Q["Behauptung mit Geltungsbereich"] --> F["Fehlende Vergleichsmerkmale"]
    F --> S["Quellen und Versionen"]
    S --> T["Studienfamilien und Endpunkte"]
    T --> V{"Vergleichbar?"}
    V -->|Ja| R["Effekt und Unsicherheit"]
    V -->|Nein| N["Getrennte Befunde mit Gründen"]
    R --> P["Prüfung der Aussagen"]
    N --> P
    P --> D["Dossier mit Einwänden und Prüfdatum"]
```

**Quellenadapter.** [BioStudies](https://www.ebi.ac.uk/biostudies/) für Beschreibungen und Verknüpfungen wissenschaftlicher Studien, [ClinicalTrials.gov](https://www.clinicaltrials.gov/data-about-studies/learn-about-api) für öffentlich dokumentierte Studienfelder und [OpenAlex](https://help.openalex.org/data/works/attributes/) für bibliografische Merkmale und bekannte Rückzüge. Nur erforderliche Metadaten, zulässige Texte und aggregierte Ergebnisse verarbeiten. Eine Studienregistrierung ist kein Wirksamkeitsnachweis. Ein fehlender Rückzugsvermerk beweist keine Fehlerfreiheit.

**Verfahren.** BM25 als Referenz, Dense Retrieval mit multilingual-e5 oder BGE-M3, Reciprocal Rank Fusion, Cross-Encoder und experimenteller Evidenzgraph. Kanten für „berichtet über“, „verwendet dieselbe Kohorte“, „korrigiert“, „widerspricht“ und „bestätigt unter Bedingung“. GraphRAGLab als Ausgangspunkt für den Vergleich. Die Existenz einer Fundstelle und die inhaltliche Tragfähigkeit der Aussage separat bewerten. Dasselbe Paper als Preprint und Journalartikel nur einmal als unabhängige Evidenz werten.

**Statistik.** Bei tatsächlich vergleichbaren unabhängigen Schätzern $y_i$ gleicher Zielgröße mit bekanntem Standardfehler $s_i>0$ ist ein einfaches Modell gemeinsamer Effekte

$$
w_i=1/s_i^2,\qquad \hat\theta=\frac{\sum_iw_iy_i}{\sum_iw_i},\qquad SE(\hat\theta)=1/\sqrt{\sum_iw_i}.
$$

Nur bei begründeter Annahme eines gemeinsamen Effekts verwenden. Bei Heterogenität nach Population, Endpunkt und Design stratifizieren. Random-Effects-Modelle als fachlich geprüfte Erweiterung mit dokumentierter Varianzschätzung. Keine Aggregation abhängiger Schätzungen ohne Abhängigkeitsmodell. Unterschiedliche ethische Positionen lassen sich nicht durch diese Formel zusammenführen.

## Dossierkatalog

| Kontroverse | Forschungsauftrag für die Software | Grenze der Aussage |
|---|---|---|
| Keimbahneingriffe und menschliche Genomeditierung | Aufsicht, Einwilligung, Verteilung von Risiken und Nutzen anhand der [WHO](https://www.who.int/teams/health-ethics-governance/emerging-technologies/human-genome-editing/) einordnen | ethische Bewertung und Rechtslage getrennt |
| Embryomodelle, Organoide und Stammzellen | Kategorien und Überprüfung nach den [ISSCR-Leitlinien](https://www.isscr.org/resources/guidelines-for-stem-cell-research) vergleichen | Leitlinien sind keine pauschale nationale Erlaubnis |
| Tierversuche, Organ-on-Chip und Ersatzmethoden | [NIH-Überblick zu Alternativen](https://www.grants.nih.gov/policy-and-compliance/policy-topics/animal-welfare/compliance-topics/alternatives-nams), Validierung nach Endpunkt und Einsatzkontext | eine validierte Teilaufgabe ersetzt keine gesamte Evidenzkette |
| Kultivierte Lebensmittel, alternative Proteine und Präzisionsfermentation | Nachhaltigkeits-, Kosten- und Sicherheitsargumente getrennt erfassen, [FAO/WHO-Überblick](https://www.fao.org/north-america/resources/publications/food-safety-aspects-of-cell-based-food/en) | weder allgemeine Unbedenklichkeit noch generellen Umweltvorteil behaupten |
| Biosimilars, Patente und Zugang | öffentliche [EMA-Einordnung](https://www.ema.europa.eu/en/human-regulatory-overview/biosimilar-medicines-overview), Vergleichbarkeit, Erstattung und Zugang als verschiedene Fragen | keine individuelle Arzneimittelentscheidung |
| Digitale Sequenzinformationen und Vorteilsausgleich | Herkunft, Repräsentation und Nutzenverteilung in der [CBD-Debatte zum Cali Fund](https://www.cbd.int/califund/cali%20fund%20faq.pdf) dokumentieren | keine Rohsequenzen erforderlich, Rechtsstatus mit Datum erfassen |
| Genetische Privatsphäre und kommerzielle Abstammungstests | Einwilligung, Familienbezug, Datenweitergabe und Löschbarkeit anhand öffentlicher Policies vergleichen | keine Individualprofile oder Reidentifikation |
| Neurotechnologie und mentale Privatsphäre | [UNESCO-Empfehlung](https://www.unesco.org/en/legal-affairs/recommendation-ethics-neurotechnology), Freiwilligkeit und asymmetrische Machtverhältnisse | keine individuelle Ableitung psychischer Eigenschaften |
| Gene Drives, De-Extinction und Wiederansiedlung | Argumente zu Reversibilität, Ökosystemunsicherheit, Beteiligung und Alternativkosten katalogisieren | rein gesellschaftliche und ökologische Evidenzbewertung |
| Agrarbiotechnologie und Saatgutrechte | Ertrag, Ressourceneinsatz, Marktstruktur, Landwirte und Verbraucher getrennt betrachten | Beobachtungsstudie und kausale Behauptung unterscheiden |
| Langlebigkeit und kommerzielle Anti-Aging-Versprechen | Surrogatmarker, Lebensqualität, Sterblichkeit und Interessenkonflikte auseinanderhalten | keine Therapie- oder Dosierungsempfehlungen |
| KI in der Biologie und offene Wissenschaft | Reproduzierbarkeit, Datenrechte, Veröffentlichungstiefe und verantwortliche Aufsicht dokumentieren | Softwarelizenz gewährt keine Rechte an allen Eingabedaten |

**Reviewregel.** Ein Dossier führt empirische Behauptung, normative Position, Rechtsraum und verbleibende Unsicherheit in eigenen Feldern. Gegenpositionen nach methodischer Qualität und Relevanz gewichten. Keine künstliche 50:50-Verteilung. Fehlende Evidenz ausdrücklich kennzeichnen. Ergebnisse mit Quellenstand und Änderungsverlauf anzeigen.

## BIO-09 · Reproduzierbarkeit in Omics und medizinischer Forschung

Für Genomik, Transkriptomik, Proteomik, Metabolomik, Einzelzell- und räumliche Studien nur das Studiendesign und publizierte Aggregatmerkmale vergleichend auswerten. Fragen sind etwa, ob unabhängige Stichprobeneinheiten erkennbar sind, ob technische Replikate von unabhängigen Proben getrennt wurden und ob externe Validierung dokumentiert ist. Die Software extrahiert weder biologische Zielsequenzen noch experimentelle Herstellungsanleitungen.

| Prüfpunkt | Mögliches Signal | Metrik |
|---|---|---|
| Replikation | unabhängige Einheiten und technische Wiederholungen getrennt beschrieben | Anteil mit eindeutiger Einheit |
| Batch Effects | Herkunft und Messserie dokumentiert | Rate nicht beurteilbarer Studien |
| Multiple Tests | Korrekturverfahren und Zahl der Tests angegeben | Vollständigkeit des Methodenberichts |
| Externe Validierung | Evaluationskohorte vom Training getrennt | Anteil unabhängiger Evaluationen |
| Publikationsstatus | Preprint, korrigierte Fassung oder Rückzug verknüpft | korrekt aufgelöste Studienfamilien |

Vorgehen für den ersten Test ist eine überschaubare Sammlung manuell geprüfter Metadatenausschnitte. Pro Feld `reported`, `not_reported`, `not_applicable` und `unclear` unterscheiden. Als Baseline exakte Feldsuche, danach regelbasierte Extraktion und lokales Sprachmodell mit strengem JSON-Schema. Pro Feld Macro-F1 und belegte Extraktionen messen. Fehlende Angaben im Text sind kein Beleg dafür, dass ein Verfahren nicht durchgeführt wurde.
