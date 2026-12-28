# Dati iniziali (seed) di Treento

Dati di partenza per lo sviluppo, i test manuali e la demo. Sostituiscono le User Story fuori perimetro che li produrrebbero (costruzione delle zone US-10…20, anagrafiche US-110…112: vedi `docs/backlog.md`).

> **Dati di esempio.** Le zone e gli elementi derivano da OpenStreetMap, quindi sono luoghi reali di Trento. I lotti, le ditte, i contratti, i prezzi e gli account sono **inventati** e non corrispondono ai veri appalti del Comune.

## File

| File | Contenuto | Quantità |
|---|---|---|
| `lotti.json` | Lotti con codice (`L1`…`L7`), nome e confine (GeoJSON) | 7 |
| `zone.json` | Zone con codice (`Z-001`…), nome, tipologia, lotto, quartiere, area in m², perimetro (GeoJSON), stato iniziale | 253 |
| `elementi.json` | Elementi con codice (`E-00001`…), zona, categoria, tipologia, specie, posizione (GeoJSON Point) | 5.619 |
| `ditte.json` | Ditte con ragione sociale, partita IVA, email, competenze | 9 |
| `contratti.json` | Contratti con ditta, tipo, lotti, validità, DEC di riferimento, lavorazioni a corpo e a misura | 9 |
| `utenti.json` | Account di prova, uno o più per ruolo, **senza password** | 4 |
| `configurazione.json` | Valori iniziali dei parametri (RF-24, CLAR-12), tipologie, tipi di lavoro, modelli di ordine | — |
| `anteprima.geojson` | Lotti e zone insieme, solo per vederli su una mappa: GitHub lo mostra aprendo il file | — |

Composizione:
- **Zone per tipologia:** 134 viali alberati, 52 giardini, 40 aree verdi, 20 parchi, 4 aree gioco, 3 aree cani.
- **Elementi per categoria:** 4.749 alberi, 724 panchine, 69 fontane, 58 giochi, 19 aiuole.

## Come sono stati costruiti

Le regole sono quelle del D1. Lo script è in `tools/seed/build_zone.py`.

1. **Zone dalle aree cartografate (RF-04).** Sono candidate:
   - parchi, giardini pubblici, aree gioco e aree cani;
   - prati di almeno 1.500 m², dopo aver unito i pezzi a contatto;
   - aiuole.

   Le aree private sono escluse. Una candidata che ricade per oltre il 30% in una zona già presa viene scartata, così le zone non si sovrappongono.
2. **Viali alberati (RF-04).** Gli alberi fuori dalle zone sono raggruppati per via (la via con nome più vicina, entro 30 m). Ogni via con almeno 8 alberi diventa una zona «viale alberato», separata per lotto.
3. **Lotti (RF-05).** Sono 7 settori ottenuti dalla distribuzione geografica delle zone. Ogni zona appartiene a un solo lotto e il confine del lotto la contiene interamente. Il nome del lotto è il quartiere con più zone.
4. **Nomi delle zone (RF-04).** Si usa il nome OSM del parco o giardino. In mancanza, si usa la tipologia seguita dalla via più vicina («Giardino di Via …», «Alberata di Via …»). I nomi ripetuti sono numerati.
5. **Elementi (RF-06).** Ogni elemento va nella zona nel cui perimetro ricade. Se è fuori, va nella zona entro la tolleranza di 2 m dal confine (CLAR-12). A parità vince la zona con il centro più vicino. Gli elementi fuori da ogni zona non sono inclusi.
6. **Stato iniziale.** Tutte le zone partono `grigio`, perché non ci sono ancora dati su interventi e controlli (RF-04, CLAR-05). Sono marcate `approvata: true`, perché l'approvazione da parte del DEC (RF-05) è fuori perimetro.

Le zone senza elementi hanno una `composizioneDichiarata` sintetica (RF-04).

Le specie sono riportate solo quando OSM le indica. Altrimenti la tipologia dell'albero è `latifoglia` o `conifera`, oppure non è indicata.

## Account di prova

Gli account sono `admin`, `rup`, `dec1` e `dec2`. Gli indirizzi email usano il dominio riservato `example.org`, quindi nessuna email di prova può arrivare a una persona reale. Gli account sono già attivati: niente password temporanea al primo accesso.

**La password non è nel repository.** Lo script di seed la legge dalla variabile d'ambiente `SEED_PASSWORD`, che sta solo nel file `.env` di ciascuno e nelle impostazioni di Render.

## Cosa manca

Storico di interventi e controlli, segnalazioni e anomalie degli elementi servono a dare alle zone stati diversi dal grigio. Si aggiungono quando servono, cioè nello Sprint 2 con il calcolo dello stato (US-34).

Lo script che carica questi file in MongoDB nasce con la prima User Story che usa ciascun modello, insieme al modello Mongoose definito nella sua spec. I campi dei file possono quindi essere rinominati o adattati in quella spec.

## Rigenerare i dati

I dati sono riproducibili: con lo stesso estratto OSM gli script producono file identici. Servono Python 3 e le librerie in `tools/seed/requirements.txt`.

```bash
pip install -r tools/seed/requirements.txt
# estratto OSM del centro di Trento (bbox 46.04697,11.11078,46.0796,11.1428), da Overpass API:
#   (nwr(46.04697,11.11078,46.0796,11.1428);>;);out meta;
# salvato come tools/seed/map.osm (escluso da git: pesa circa 40 MB)
python tools/seed/parse_osm.py tools/seed/map.osm tools/seed/osm.pkl
python tools/seed/build_zone.py
python tools/seed/build_anagrafiche.py
```

L'estratto usato è del 28/11/2026.

## Licenza dei dati cartografici

Zone ed elementi derivano da dati © contributori di OpenStreetMap, disponibili con licenza [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/). La fonte va citata ovunque i dati vengano mostrati, compresa la mappa dell'applicazione.
