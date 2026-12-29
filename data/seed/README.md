# Dati iniziali (seed) di Treento

Dati di partenza per lo sviluppo, i test manuali e la demo. Sostituiscono le User Story fuori perimetro che li produrrebbero (costruzione delle zone US-10…20, anagrafiche US-110…112: vedi `docs/backlog.md`).

> **Dati di esempio.** Le zone e gli elementi derivano da OpenStreetMap, quindi sono luoghi reali di Trento. I lotti, le ditte, i contratti, i prezzi e gli account sono **inventati** e non corrispondono ai veri appalti del Comune.

## File

| File | Contenuto | Quantità |
|---|---|---|
| `lotti.json` | Lotti con codice (`L1`…`L7`), nome e confine (GeoJSON) | 7 |
| `zone.json` | Zone con codice (`Z-001`…), nome, tipologia, lotto, quartiere, area in m², perimetro (GeoJSON), stato iniziale e storia degli stati | 249 |
| `elementi.json` | Elementi con codice (`E-00001`…), zona, categoria, tipologia, specie, posizione (GeoJSON Point) | 5.659 |
| `ditte.json` | Ditte con ragione sociale, partita IVA, email, competenze | 9 |
| `contratti.json` | Contratti con ditta, tipo, lotti, validità, DEC di riferimento, lavorazioni a corpo e a misura | 9 |
| `utenti.json` | Account di prova, uno o più per ruolo, **senza password** | 4 |
| `configurazione.json` | Valori iniziali dei parametri (RF-24, CLAR-12), tipologie, tipi di lavoro, modelli di ordine | — |
| `anteprima.geojson` | Lotti e zone insieme, solo per vederli su una mappa: GitHub lo mostra aprendo il file | — |

Composizione:
- **Zone per tipologia:** 136 viali alberati, 47 giardini, 40 aree verdi, 19 parchi, 4 aree gioco, 3 aree cani.
- **Elementi per categoria:** 4.788 alberi, 725 panchine, 69 fontane, 58 giochi, 19 aiuole.

## Come sono stati costruiti

Le regole sono quelle del D1. Lo script è in `tools/seed/build_zone.py`.

1. **Zone dalle aree cartografate (RF-04).** Sono candidate:
   - parchi, giardini pubblici, aree gioco e aree cani;
   - prati di almeno 1.500 m², dopo aver unito i pezzi a contatto.

   Le aree private sono escluse. Le aiuole non diventano zone ma elementi della zona in cui si trovano. Una candidata che ricade per oltre il 30% in una zona già presa viene scartata, così le zone non si sovrappongono.
2. **Viali alberati (RF-04).** Gli alberi fuori dalle zone sono raggruppati per via (la via con nome più vicina, entro 30 m). Ogni via con almeno 8 alberi diventa una zona «viale alberato», separata per lotto. Il viale non invade le zone già presenti (parchi, giardini, altri viali).
3. **Lotti (RF-05).** Sono 7 settori ottenuti dalla distribuzione geografica delle zone. Ogni zona appartiene a un solo lotto. Il confine del lotto la contiene interamente, anche quando la zona esce dall'area dell'estratto OSM. I lotti non si sovrappongono e sono in un unico pezzo. Il nome del lotto è il quartiere con più zone.
4. **Nomi delle zone (RF-04).** Si usa il nome OSM del parco o giardino. In mancanza, si usa la tipologia seguita dalla via più vicina («Giardino di Via …», «Alberata di Via …»). I nomi ripetuti sono numerati.
5. **Elementi (RF-06).** Ogni elemento va nella zona nel cui perimetro ricade. Se è fuori, va nella zona entro la tolleranza di 2 m dal confine (CLAR-12). A parità vince la zona con il centro più vicino. Gli elementi fuori da ogni zona non sono inclusi.
6. **Precisione.** Le coordinate sono arrotondate a 7 decimali (circa 1 cm). Tutte le operazioni tra zone e lotti avvengono su questa griglia. Tra zone vicine, e tra una zona e i lotti confinanti, resta una fessura di pochi centimetri invece di una sovrapposizione dovuta agli arrotondamenti.
7. **Stato iniziale.** Tutte le zone partono `grigio`, perché non ci sono ancora dati su interventi e controlli (RF-04, CLAR-05). Sono marcate `approvata: true`, perché l'approvazione da parte del DEC (RF-05) è fuori perimetro.

Le zone senza elementi hanno una `composizioneDichiarata` sintetica (RF-04).

**Semplificazioni rispetto al D1, valide solo per il seed:**
- **Assegnazione degli elementi (RF-06).** Per gli elementi entro la tolleranza ma fuori da ogni perimetro, il seed salta i criteri (2) stessa via o stesso lotto e (3) elementi simili vicini, e passa direttamente al (4) centro più vicino. L'algoritmo completo riguarda l'inserimento di nuovi elementi da parte del DEC, che è fuori perimetro.
- **Zone coperte dai contratti (RF-25).** I contratti indicano i lotti e non l'elenco delle zone: le zone coperte sono tutte quelle dei lotti indicati. Così l'elenco non va aggiornato a mano quando cambiano le zone.
- **Partite IVA.** Sono volutamente non valide (`00000000001`…), così non possono coincidere con quelle di aziende reali. Una validazione con il codice di controllo andrà disattivata per i dati di prova o le partite IVA andranno sostituite.
- **Margini delle scadenze (CLAR-03).** Ogni lavorazione a corpo con una scadenza modificabile ha un `margine` con i giorni e la direzione: `anticipo`, `posticipo` o `entrambe`. Dove il margine è `null`, la scadenza non è modificabile.

Le specie sono riportate solo quando OSM le indica. Altrimenti la tipologia dell'albero è `latifoglia` o `conifera`, oppure non è indicata.

## Account di prova

Gli account sono `admin` (ruolo `amministratore`), `rup` (ruolo `rup`), `dec1` e `dec2` (ruolo `dec`). Gli indirizzi email usano il dominio riservato `example.org`, quindi nessuna email di prova può arrivare a una persona reale. Gli account sono già attivati: niente password temporanea al primo accesso.

**La password non è nel repository.** Lo script di seed la legge dalla variabile d'ambiente `SEED_PASSWORD`, che sta solo nel file `.env` di ciascuno e nelle impostazioni di Render.

## Cosa manca

Storico di interventi e controlli, segnalazioni e anomalie degli elementi servono a dare alle zone stati diversi dal grigio. Si aggiungono quando servono, cioè nello Sprint 2 con il calcolo dello stato (US-34).

Lo script che carica questi file in MongoDB nasce con la prima User Story che usa ciascun modello, insieme al modello Mongoose definito nella sua spec. I campi dei file possono quindi essere rinominati o adattati in quella spec. Con lo script arriva anche la variabile `SEED_PASSWORD` in `.env.example`.

Nelle finestre stagionali, una finestra con `dal` successivo ad `al` scavalca la fine dell'anno (es. potatura dei viali dal 15/11 al 15/03): il calcolo delle scadenze (RF-22) dovrà tenerne conto.

## Rigenerare i dati

I dati sono riproducibili: con lo stesso estratto OSM gli script producono file identici. Servono Python 3 e le librerie in `tools/seed/requirements.txt`.

```bash
pip install -r tools/seed/requirements.txt
# estratto OSM del centro di Trento (bbox 46.04697,11.11078,46.0796,11.1428), da Overpass API:
#   (nwr(46.04697,11.11078,46.0796,11.1428);>;);out meta;
# salvato come tools/seed/map.osm (escluso da git: pesa circa 40 MB)
python -X utf8 tools/seed/parse_osm.py tools/seed/map.osm tools/seed/osm.pkl
python -X utf8 tools/seed/build_zone.py
python -X utf8 tools/seed/build_anagrafiche.py
```

L'estratto usato è del 28/11/2026: uno scaricato oggi può dare piccole differenze, perché OpenStreetMap viene aggiornato di continuo. L'opzione `-X utf8` serve su Windows.

## Licenza dei dati cartografici

Zone ed elementi derivano da dati © contributori di OpenStreetMap, disponibili con licenza [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/). La fonte va citata ovunque i dati vengano mostrati, compresa la mappa dell'applicazione.
