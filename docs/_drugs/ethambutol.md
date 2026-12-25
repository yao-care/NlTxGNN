---
layout: default
title: Ethambutol
parent: Alleen modelvoorspelling (L5)
nav_order: 139
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Ethambutol: voorspelde nieuwe indicatie Epiglottitis (bewijsniveau L5). Oorspronkelijke indicatie: Pulmonale tuberculose"
monitor_inn: "ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
---

# Ethambutol
{: .fs-9 }

Bewijsniveau: **L5** | Voorspelde indicaties: **5** 
{: .fs-6 .fw-300 }

---

## Inhoudsopgave
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Farmaceutisch beoordelingsrapport

</div>

## Ethambutol: Van pulmonale tuberculose naar epiglottitis
{: .text-alpha }

## Samenvatting in één zin

Ethambutol is een antimycobacterieel middel dat oorspronkelijk wordt gebruikt voor de behandeling van **pulmonale tuberculose**. Het TxGNN-model voorspelt dat het mogelijk werkzaam is bij **epiglottitis**, maar hiervoor zijn **geen klinische studies** en slechts **1 publicatie** (een retrospectieve patiëntenreeks over larynxtuberculose) beschikbaar. De voorspelling weerspiegelt waarschijnlijk vooral de bekende rol van ethambutol bij tuberculose van het strottenhoofd, en niet een echt nieuwe indicatie.

---

## Snel overzicht

| Item | Inhoud |
|------|------|
| Oorspronkelijke indicatie | Pulmonale tuberculose |
| Voorspelde nieuwe indicatie | Epiglottitis |
| TxGNN-voorspellingsscore | 0,9990 |
| Bewijsniveau | L5 |
| Marktstatus in Nederland | In de handel (geldige vergunningen: 3 van 3) |
| Aantal vergunningen | 3 (geldig: 3) |
| Aanbevolen beslissing | Hold |

---

## Waarom is deze voorspelling plausibel?

Voor het werkingsmechanisme zijn in de voor dit rapport verzamelde data geen gegevens beschikbaar. Uit de algemene kennis over ethambutol: het remt arabinosyltransferase en daarmee de synthese van arabinogalactan in de celwand van mycobacteriën. Het middel is werkzaam tegen *Mycobacterium tuberculosis* en enkele niet-tuberculeuze mycobacteriën.

De link tussen de oorspronkelijke en de nieuwe indicatie is beperkt. Bij larynxtuberculose zijn de epiglottis en het strottenhoofd vaak aangedaan, en ethambutol maakt dan deel uit van de standaard meervoudige tuberculosebehandeling. Dit ondersteunt het gebruik bij tuberculeuze betrokkenheid van de epiglottis, maar niet bij epiglottitis in het algemeen. Epiglottitis is meestal bacterieel (bijvoorbeeld *Haemophilus influenzae*), en daartegen is ethambutol niet werkzaam. De hoge modelscore berust waarschijnlijk op de associatie met tuberculose, niet op een werkelijke nieuwe toepassing.

---

## Bewijs uit klinische studies

Er zijn momenteel geen gerelateerde klinische studies geregistreerd.

---

## Bewijs uit de literatuur

| PMID | Jaar | Type | Tijdschrift | Belangrijkste bevindingen |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Patiëntenreeks (retrospectief) | The European Respiratory Journal | 41 gevallen van larynxtuberculose (1975–1985). Alle patiënten hadden huidige of eerdere pulmonale tuberculose. De epiglottis was na de ware stembanden de meest aangedane plaats. Behandeling met isoniazide, rifampicine en ethambutol. |

---

## Informatie over de Nederlandse markt

<!-- licenses:begin -->

| Registratienummer | Productnaam | Werkzame stof(fen) | Farmaceutische vorm | Registratiehouder | Status |
|------|------|------|------|------|------|
| RVG 06445 | Myambutol, tabletten 400 mg | ETHAMBUTOLDIHYDROCHLORIDE | Filmomhulde tablet | Teofarma Srl | Geldig |
| RVG 117584//06445 | Myambutol 400 mg, filmomhulde tabletten | ETHAMBUTOLDIHYDROCHLORIDE | Filmomhulde tablet | – | Geldig |
| RVG 122891//06445 | Myambutol 400 mg filmomhulde tabletten | ETHAMBUTOLDIHYDROCHLORIDE | Filmomhulde tablet | Medcor Pharmaceuticals B.V. | Geldig |

Bron: CBG-MEB – Geneesmiddeleninformatiebank (metadata.csv); productnaam, werkzame stoffen, farmaceutische vorm en registratiehouder in de oorspronkelijke Nederlandse bewoording van het CBG. „Niet geregistreerd”: het registratienummer komt niet voor in de actuele Geneesmiddeleninformatiebank.

<!-- licenses:end -->

Het product Myambutol 400 mg, filmomhulde tabletten (RVG 117584//06445) is op de markt.

<!-- review:begin nl-lic-20261112-ethambutol-1 -->

> **Controlecorrectie (2026-11-24)**: Oorspronkelijk stond er: “Het enige geregistreerde product is op de markt. Er is momenteel 1 geldige vergunning van de 1 vergunning voor ethambutol als enkelvoudig middel in de gegevens van het CBG-MEB die voor dit rapport zijn samengesteld.” Verwijderd: het aantal of de status van de vergunningen kwam niet overeen met de registratiegegevens van het CBG (2026-11-12). Actuele aantallen en de status per registratie staan in het snelle overzicht en in de vergunningstabel bij de marktinformatie. Bron: [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/).

<!-- review:end nl-lic-20261112-ethambutol-1 -->

---

## Overwegingen met betrekking tot veiligheid

- **Contra-indicaties uit de kennisgraaf (geen productteksten):** nierziekte, pyoureter, jicht, diabetische retinopathie, diabetisch cataract en neuritis optica. Deze komen uit de TxGNN-kennisgraaf en niet uit de SmPC; ze moeten aan de officiële productinformatie worden getoetst.
- **Geneesmiddelinteracties:** er zijn 134 interacties gevonden. Matige interacties zijn onder meer met metronidazol, picosulfaat, naltrexon, rosuvastatine, simvastatine, tinidazol en aluminiumhydroxide. Daarnaast zijn er interacties met onbekend niveau, onder meer met omeprazol, pantoprazol, lansoprazol, prednison, prednisolon en hydrocortison.

Raadpleeg voor de volledige waarschuwingen en contra-indicaties de SmPC (Samenvatting van de Productkenmerken) en de bijsluiter.

---

<!-- review:begin nl-lsmpc-20261225-ethambutol-1 -->

## Goedgekeurde indicaties in Nederland

De onderstaande tekst is letterlijk overgenomen uit rubriek 4.1 Therapeutische indicaties van de Nederlandse samenvatting van de productkenmerken (SmPC) van Myambutol, tabletten 400 mg (registratienummer RVG 06445), zoals gepubliceerd door het CBG-MEB (Geneesmiddeleninformatiebank). Het gaat om de in Nederland goedgekeurde indicatie van dit geneesmiddel zelf — niet om een voorspelling op deze pagina. Andere producten met dezelfde werkzame stof kunnen een andere goedgekeurde indicatie hebben.

> Ethambutol dihydrochloride is geïndiceerd voor de initiële behandeling van tuberculose volgens de Guidelines van de World Health Organisation.
> Tevens dient er aandacht geschonken te worden aan andere officiële richtlijnen voor de behandeling van tuberculose.

Bron: [Myambutol, tabletten 400 mg — SmPC (CBG-MEB)](https://www.geneesmiddeleninformatiebank.nl/smpc/h06445_smpc.pdf), rubriek 4.1 Therapeutische indicaties; registratienummer RVG 06445; SmPC bijgewerkt op 17-JUL-24; geraadpleegd op 2026-12-25.

<!-- review:end nl-lsmpc-20261225-ethambutol-1 -->

## Conclusie en vervolgstappen

**Beslissing: Hold**

**Onderbouwing:**
- Het bewijs bestaat uit één retrospectieve patiëntenreeks over larynxtuberculose; dit is gebruik van ethambutol bij tuberculose op een andere anatomische plaats, geen echte herpositionering. Epiglottitis door gangbare bacteriële verwekkers wordt niet door ethambutol gedekt.

<!-- review:begin nl-lic-20261106-ethambutol-1 -->

> **Controlecorrectie (2026-11-06)**: Oorspronkelijk stond er: “Epiglottitis door gangbare bacteriële verwekkers wordt niet door ethambutol gedekt. / Daarnaast is de Nederlandse vergunning ingetrokken en ontbreken gegevens over waarschuwingen en contra-indicaties, waardoor veiligheidsscreening niet kan worden afgerond.” Verwijderd: de vermelding dat de vergunningen zijn doorgehaald of dat er geen geldige vergunning is, kwam niet overeen met de registratiegegevens van het CBG (2026-11-06). Actuele aantallen en de status per registratie staan in het snelle overzicht en in de vergunningstabel bij de marktinformatie. Bron: [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/).

<!-- review:end nl-lic-20261106-ethambutol-1 -->

**Om verder te gaan is nodig:**
- De SmPC/bijsluiter van het CBG-MEB ophalen en de waarschuwingen en contra-indicaties analyseren.
- Gegevens over het werkingsmechanisme aanvullen (bijvoorbeeld via DrugBank).
- Vaststellen of de beoogde indicatie beperkt blijft tot tuberculeuze epiglottis/larynx (reeds onder standaard tuberculosebehandeling) of daadwerkelijk epiglottitis betreft.

<!-- review:begin nl-lic-20261106-ethambutol-2 -->

> **Controlecorrectie (2026-11-06)**: Oorspronkelijk stond er: “Vaststellen of de beoogde indicatie beperkt blijft tot tuberculeuze epiglottis/larynx (reeds onder standaard tuberculosebehandeling) of daadwerkelijk epiglottitis betreft. / Beoordelen of een nieuwe handelsvergunning of een alternatieve toegangsroute nodig is, gezien de ingetrokken vergunning.” Verwijderd: de vermelding dat de vergunningen zijn doorgehaald of dat er geen geldige vergunning is, kwam niet overeen met de registratiegegevens van het CBG (2026-11-06). Actuele aantallen en de status per registratie staan in het snelle overzicht en in de vergunningstabel bij de marktinformatie. Bron: [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/).

<!-- review:end nl-lic-20261106-ethambutol-2 -->

<!-- review:begin log -->

## Controlelogboek

Hieronder staat het controlelogboek van deze pagina: gegevens gecontroleerd aan de hand van de registratiegegevens van het CBG (College ter Beoordeling van Geneesmiddelen). Correcties betreffen alleen feitelijke basisgegevens; modelvoorspellingen, bewijsniveaus en conclusies zijn niet herschreven.

| Controledatum | Onderdeel | Actie | Bron |
|------|------|------|------|
| 2026-11-06 | Verwijderd: “Daarnaast is de Nederlandse vergunning ingetrokken en ontbreken gegevens over waarschuwingen en contra-indicaties, waardoor veiligheidsscree” | Gecorrigeerd (herzien op 2026-11-24; eerdere versie bewaard in het record) | [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/) |
| 2026-11-06 | Verwijderd: “Beoordelen of een nieuwe handelsvergunning of een alternatieve toegangsroute nodig is, gezien de ingetrokken vergunning” | Gecorrigeerd (herzien op 2026-11-24; eerdere versie bewaard in het record) | [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/) |
| 2026-11-24 | Verwijderd: “Er is momenteel 1 geldige vergunning van de 1 vergunning voor ethambutol als enkelvoudig middel in de gegevens van het CBG-MEB die voor dit ” | Gecorrigeerd (herzien op 2026-11-24; eerdere versie bewaard in het record) | [CBG-MEB – Geneesmiddeleninformatiebank (metadata)](https://www.geneesmiddeleninformatiebank.nl/metadata.csv); [Geneesmiddeleninformatiebank](https://www.geneesmiddeleninformatiebank.nl/) |
| 2026-12-25 | Rubriek 4.1 Therapeutische indicaties van de Nederlandse SmPC van Myambutol, tabletten 400 mg als citaat toegevoegd | Sectie met bronnen toegevoegd | [Myambutol, tabletten 400 mg — SmPC (CBG-MEB)](https://www.geneesmiddeleninformatiebank.nl/smpc/h06445_smpc.pdf) |

<!-- review:end log -->

## Disclaimer

Deze inhoud is uitsluitend bedoeld voor onderzoeksdoeleinden en vormt geen medisch advies.
Klinische validatie is vereist vóór elke klinische toepassing.

---

