# 6. Design Front-end

Questo capitolo presenta i mockup delle principali schermate di Treento. I mockup mostrano il comportamento e l'esperienza utente attesi; non entrano nei dettagli tecnici di implementazione. Per ogni mockup sono indicati i requisiti funzionali, gli Use Case e le User Story a cui contribuisce. Dove le immagini da sole non bastano, una breve descrizione spiega gli aspetti meno evidenti.

**Note generali**

- **Dati di esempio.** Nomi di persone, ditte, contratti, importi e indirizzi email sono di fantasia. I nomi di parchi e quartieri richiamano Trento per rendere le schermate realistiche. Le mappe di MU-Fig.3 e MU-Fig.6 usano dati reali di OpenStreetMap (© OpenStreetMap contributors, licenza ODbL), ma l'abbinamento tra zone e parchi, gli stati, le zone proposte e i confini dei lotti sono di esempio.
- **Ruolo dell'utente.** In ogni schermata l'intestazione mostra l'utente e il suo ruolo (DEC, RUP o Amministratore). Il menu laterale contiene solo le funzionalità di quel ruolo (RF-02, US-05):
  - **DEC:** sezioni «Operatività» e «Monitoraggio»;
  - **RUP:** sezioni «Consultazione» e «Competenze del RUP»;
  - **Amministratore:** sezioni «Amministrazione» e «Consultazione».
- **Stato delle zone.** Lo stato non è mai affidato solo al colore: compaiono sempre il colore, un'icona e un testo, e sulla scheda della zona anche il motivo (RNF-05, RNF-06). I quattro stati sono:
  - verde – In ordine;
  - giallo – Richiede attenzione;
  - rosso – Richiede lavori;
  - grigio – Dati insufficienti.

  L'emergenza riguarda un singolo elemento ed è indicata da un simbolo dedicato.
- **Ruolo dell'IA.** Il sistema propone (consigli di intervento, testo dell'ordine, zone proposte); le decisioni restano sempre a una persona. I contenuti generati dal sistema sono riconoscibili da un riquadro viola con l'icona ✦.
- **Requisiti non funzionali.** I mockup rappresentano il comportamento e l'esperienza utente attesi. Da soli non dimostrano il soddisfacimento di requisiti non funzionali come compatibilità, prestazioni, disponibilità o affidabilità.

**Elenco dei mockup**

| Mockup | Schermata | Ruolo | RF principali |
|---|---|---|---|
| MU-Fig.1 | Accesso | Tutti | RF-01, RF-02 |
| MU-Fig.2 | Primo accesso e recupero password | Tutti | RF-01, RF-03 |
| MU-Fig.3 | Mappa delle zone | DEC | RF-07, RF-08, RF-09 |
| MU-Fig.4 | Elenco delle aree verdi | DEC | RF-08, RF-09 |
| MU-Fig.5 | Scheda completa di una zona | DEC | RF-08, RF-09, RF-10, RF-11 |
| MU-Fig.6 | Zone proposte da validare | DEC | RF-04, RF-05 |
| MU-Fig.7 | Segnalazioni dei cittadini | DEC | RF-14, RF-15 |
| MU-Fig.8 | Nuovo intervento | DEC | RF-16, RF-17, RF-22 |
| MU-Fig.9 | Preparazione dell'ordine alla ditta | DEC | RF-18 |
| MU-Fig.10 | Scheda di un intervento | DEC | RF-12, RF-19 |
| MU-Fig.11 | Registrazione di un controllo | DEC | RF-19, RF-20 |
| MU-Fig.12 | Richieste dal DEC | RUP | RF-17 |
| MU-Fig.13 | Dashboard e indicatori | DEC | RF-21 |
| MU-Fig.14 | Calendario della manutenzione | DEC | RF-22, RF-25 |
| MU-Fig.15 | Centro notifiche | DEC | RF-23 |
| MU-Fig.16 | Ditte e contratti | RUP | RF-25 |
| MU-Fig.17 | Account del personale | Amministratore | RF-03 |
| MU-Fig.18 | Configurazione dei parametri | Amministratore | RF-24 |
| MU-Fig.19 | Registro delle azioni | RUP | RF-26 |
| MU-Fig.20 | Storico degli interventi | DEC | RF-12 |
| MU-Fig.21 | Importazione dei dati | Amministratore | RF-04, RF-13 |

---

![](mockup/png/MU-Fig01_accesso.png)

**MU-Fig.1:** schermata di accesso

MU-Fig.1 rappresenta l'accesso con le credenziali fornite dall'amministratore. Non è prevista una registrazione autonoma. L'esempio mostra un tentativo fallito:
- il messaggio non rivela quale dato è sbagliato;
- il messaggio ricorda che dopo 5 tentativi falliti l'account viene bloccato per 30 minuti;
- sono indicati i tentativi rimasti.

Dalla stessa schermata si raggiunge il recupero della password (MU-Fig.2). Dopo l'accesso l'utente vede solo le funzionalità del proprio ruolo.

Collegamenti principali: RF-01, RF-02; UC-01, UC-05; US-01, US-05; RNF-07.

---

![](mockup/png/MU-Fig02_password.png)

**MU-Fig.2:** primo accesso e recupero della password

MU-Fig.2 riunisce due situazioni.

- **Primo accesso (a sinistra).** L'utente deve sostituire la password temporanea ricevuta via email, valida 72 ore, prima di usare l'applicazione. Le regole della nuova password sono verificate mentre la scrive.
- **Password dimenticata (a destra).**
  - L'utente indica la propria email istituzionale e riceve un collegamento valido 10 minuti.
  - Il messaggio di conferma è lo stesso che l'indirizzo esista o no, così non rivela quali account sono registrati.

Collegamenti principali: RF-01, RF-03; UC-02, UC-03; US-02, US-03; RNF-07.

---

![](mockup/png/MU-Fig03_mappa.png)

**MU-Fig.3:** mappa delle zone

MU-Fig.3 è la schermata principale del DEC: la mappa di Trento con tutte le zone colorate in base al loro stato. La base cartografica è quella di OpenStreetMap, in vista inclinata con gli edifici in rilievo e una grafica essenziale, così le zone colorate restano in primo piano. Gli alberi, i giochi e le panchine mostrati sulla zona selezionata sono quelli censiti in OpenStreetMap.

- **Navigazione:**
  - la mappa si ingrandisce, si riduce e si sposta;
  - i confini dei 7 lotti si possono mostrare o nascondere;
  - i filtri restringono le zone per stato, lotto, quartiere, tipo di elemento e lavori in corso.
- **Emergenza:** l'emergenza segnalata su un albero del Giardino di Piazza Venezia ha un marcatore dedicato, visibile sopra lo stato della zona.
- **Zona selezionata:**
  - sulla zona selezionata (Parco Santa Chiara) compaiono i singoli elementi;
  - il pannello laterale mostra la scheda sintetica: stato con motivo, composizione, ultimi interventi e controlli, prossime lavorazioni a corpo, segnalazioni aperte;
  - dal pannello si apre la scheda completa (MU-Fig.5).

Collegamenti principali: RF-07, RF-08, RF-09; UC-24, UC-25, UC-26, UC-27; US-28, US-29, US-30, US-31, US-34, US-65; RNF-05.

---

![](mockup/png/MU-Fig04_aree_verdi.png)

**MU-Fig.4:** elenco delle aree verdi

MU-Fig.4 presenta tutte le zone operative in forma di elenco, alternativa alla mappa. Per ogni zona sono riportati:
- lotto;
- quartiere;
- tipologia;
- stato;
- data dell'ultimo intervento.

L'elenco si ordina per gravità (impostazione predefinita), lotto, quartiere o ultimo intervento, e si può cercare per nome. In alto a destra un riepilogo indica quante zone sono rosse, gialle e grigie. Le zone con dati insufficienti (grigie) si distinguono da quelle in ordine.

Collegamenti principali: RF-08, RF-09; UC-28; US-32, US-34, US-36.

---

![](mockup/png/MU-Fig05_scheda_zona.png)

**MU-Fig.5:** scheda completa di una zona

MU-Fig.5 è la scheda completa di Parco Santa Chiara, una zona in stato rosso.

- **Consigli di intervento.** Il sistema propone, il DEC decide.
  - Per ogni consiglio sono indicati gravità, posizione nel contratto (lavorazione a corpo o a misura) e una motivazione breve.
  - La motivazione completa si apre con un collegamento.
  - Per ogni consiglio ci sono tre decisioni possibili: avviare i lavori, rimandare, dichiararlo non necessario.
  - L'azione di avvio cambia secondo la posizione nel contratto: per una lavorazione a corpo scaduta propone di sollecitare la ditta, per una a misura di creare l'intervento da ordinare.
- **«Perché la zona è rossa».** Mostra il contributo di ciascun fattore al punteggio di criticità e la soglia del rosso. Da qui si apre la storia degli stati.
- **Lotto e contratti.** Riporta il lotto della zona, i contratti attivi e le prossime lavorazioni a corpo.
- **Composizione e storico.** Riassume la composizione della zona e il suo storico.

Collegamenti principali: RF-08, RF-09, RF-10, RF-11, RF-25; UC-29, UC-31, UC-32, UC-33, UC-34, UC-35, UC-36, UC-37, UC-38; US-33, US-38, US-39, US-41, US-42, US-43, US-44, US-45, US-46.

---

![](mockup/png/MU-Fig06_zone_proposte.png)

**MU-Fig.6:** zone proposte da validare

MU-Fig.6 riguarda la costruzione iniziale delle zone. Il sistema ha proposto una suddivisione del Lotto 2, che il DEC esamina sulla mappa (la stessa base OpenStreetMap di MU-Fig.3, con le aree fuori dal lotto attenuate) e corregge:
- unendo zone;
- dividendo una zona;
- modificando un perimetro;
- rinominando e classificando una zona.

L'esempio mostra l'unione di due zone: il sistema aveva diviso in due parti il giardino di Santa Chiara, e il DEC le riunisce in un'unica zona. Durante l'unione:

- il sistema verifica che le zone siano confinanti e dello stesso lotto;
- il nome è proposto dalla zona più estesa;
- il sistema indica quanti elementi, interventi, controlli e segnalazioni confluiranno nella nuova zona.

Le zone pronte si approvano; da quel momento diventano operative ed entrano nel calendario.

Collegamenti principali: RF-04, RF-05, RF-22; UC-12, UC-13, UC-14, UC-15, UC-16, UC-17, UC-18; US-15, US-16, US-17, US-18, US-19, US-20.

---

![](mockup/png/MU-Fig07_segnalazioni.png)

**MU-Fig.7:** segnalazioni dei cittadini

MU-Fig.7 elenca le segnalazioni acquisite dal portale del Comune ogni 2 giorni. Il pulsante «Acquisisci ora» consente un'acquisizione immediata.

- **Emergenza.** Un banner in alto la tiene in evidenza finché non viene gestita.
- **Associazione e classificazione.** Ogni segnalazione è già associata a una zona e a un elemento, e classificata per tipologia e urgenza. Il DEC può correggere la classificazione.
- **Duplicati.** Le segnalazioni duplicate sono raccolte in un gruppo.
- **Lavori già programmati.** Nell'esempio il sistema avvisa che l'erba alta è già coperta da una lavorazione a corpo dello stesso contratto: la programmazione prevale, quindi la segnalazione si collega a quella lavorazione e non apre un nuovo lavoro.
- **Dati del segnalante.** Non vengono acquisiti.

Collegamenti principali: RF-14, RF-15; UC-46, UC-47, UC-48, UC-49, UC-50, UC-51, UC-52, UC-53, UC-54; US-55, US-56, US-57, US-58, US-59, US-60, US-61, US-62, US-63, US-64, US-65, US-66; RNF-09.

---

![](mockup/png/MU-Fig08_nuovo_intervento.png)

**MU-Fig.8:** nuovo intervento

MU-Fig.8 mostra la creazione di un intervento a partire da un consiglio.

- **Dati precompilati:** zona, tipo di lavoro, descrizione, scadenza e origine.
- **Classificazione proposta dal sistema:**
  - lavorazione a misura prevista dal contratto, con indicazione di contratto, ditta e DEC di riferimento;
  - in alternativa, lavoro non previsto, che richiede la decisione del RUP.
- **Correzione della classificazione.** Il DEC può cambiarla indicando il motivo.
- **Avviso di sovrapposizione.** Il sistema segnala che nella stessa zona e nello stesso periodo è già prevista un'altra lavorazione.

Collegamenti principali: RF-16, RF-17, RF-22, RF-25; UC-55, UC-56, UC-58, UC-83; US-67, US-68, US-70, US-98.

---

![](mockup/png/MU-Fig09_ordine.png)

**MU-Fig.9:** preparazione dell'ordine alla ditta

MU-Fig.9 mostra l'ordine di lavoro per un intervento a misura previsto dal contratto.

- **Preparazione:**
  - l'ordine parte dal modello configurato;
  - il sistema compila contratto, ditta, destinatario, voce di lavorazione e termine;
  - il testo delle lavorazioni è una proposta del sistema che il DEC può modificare; restano conservate sia la proposta sia la versione finale.
- **Controlli prima dell'invio:** campi obbligatori, contratto attivo, documenti richiesti dal modello.
- **Invio:**
  - finché manca un documento l'invio è bloccato;
  - l'ordine parte dalla casella di posta istituzionale solo dopo la conferma esplicita del DEC.

Collegamenti principali: RF-18, RF-25; UC-63, UC-64, UC-65, UC-66; US-75, US-76, US-77.

---

![](mockup/png/MU-Fig10_intervento.png)

**MU-Fig.10:** scheda di un intervento

MU-Fig.10 è la scheda di un intervento in corso.

- **Avanzamento.** La linea in alto mostra gli stati: da ordinare, ordine inviato, accettato dalla ditta, in corso, concluso e in attesa di controllo, chiuso.
- **Corrispondenza.** I messaggi scambiati con la ditta sono collegati automaticamente all'intervento.
- **Dati dell'intervento.** Riporta i dati principali, con costo preventivato e costo finale.
- **Allegati.** Si accettano solo file PDF fino a 10 MB.
- **Azioni.** Dalla scheda il DEC aggiorna lo stato, sollecita la ditta o registra il controllo.

Collegamenti principali: RF-12, RF-19, RF-20; UC-41, UC-43, UC-67, UC-68, UC-70, UC-71; US-49, US-51, US-78, US-80, US-81, US-84.

---

![](mockup/png/MU-Fig11_controllo.png)

**MU-Fig.11:** registrazione di un controllo

MU-Fig.11 mostra la registrazione di un controllo su una lavorazione a corpo scaduta.

- **Esiti possibili:** positivo, positivo con riserva, negativo.
- **Esito negativo:**
  - il DEC descrive le carenze e allega fotografie;
  - il sistema prepara il sollecito alla ditta con un nuovo termine; la scadenza originale resta registrata;
  - la lavorazione resta da eseguire e la zona resta rossa.
- **Penale.** Non è ancora registrabile: per questo lavoro non è mai stato inviato un sollecito.

Collegamenti principali: RF-19, RF-20, RF-26; UC-72, UC-73, UC-74, UC-75, UC-76, UC-77; US-85, US-86, US-87, US-88, US-89.

---

![](mockup/png/MU-Fig12_richieste_rup.png)

**MU-Fig.12:** richieste dal DEC (RUP)

MU-Fig.12 è la schermata del RUP per i lavori non previsti dal contratto.

- **Contenuto di ogni richiesta del DEC:**
  - zona;
  - tipo proposto (variante o nuovo affidamento);
  - stima dei costi;
  - motivazione;
  - documenti collegati.
- **Decisione del RUP:**
  - sceglie la modalità di affidamento;
  - accoglie oppure respinge la richiesta; se la respinge, la motivazione è obbligatoria.
- **Fuori da Treento.** Le procedure di affidamento vere e proprie si svolgono altrove: Treento registra richiesta, decisione ed esito.

Collegamenti principali: RF-17, RF-25; UC-59, UC-60, UC-61, UC-62; US-71, US-72, US-73, US-74.

---

![](mockup/png/MU-Fig13_dashboard.png)

**MU-Fig.13:** dashboard e indicatori

MU-Fig.13 riassume l'andamento dei lavori nel periodo scelto.

- **Indicatori principali:**
  - lavori in ritardo;
  - lavori in attesa di controllo;
  - tempo di risposta alle segnalazioni;
  - tempo di risposta delle ditte agli ordini;
  - quota di consigli accettati e ritenuti utili.
- **Lavori che richiedono attenzione.** Una tabella elenca questi lavori con l'azione suggerita (sollecitare, controllare, aprire). Un lavoro in attesa di controllo non è considerato in ritardo.
- **Ditte e lotti.** Per ogni ditta e lotto sono riportati interventi, controlli negativi, solleciti e penali.
- **Stato delle zone.** Una barra mostra la distribuzione delle zone per stato.
- **Spesa.** La spesa su costi finali e quella su costi preventivati sono mostrate separatamente.
- **Strumenti.** Gli indicatori si filtrano per periodo, lotto e ditta, si confrontano e si esportano.

Collegamenti principali: RF-11, RF-19, RF-20, RF-21; UC-78, UC-79, UC-80; US-83, US-90, US-91, US-92, US-93, US-94, US-95.

---

![](mockup/png/MU-Fig14_calendario.png)

**MU-Fig.14:** calendario della manutenzione

MU-Fig.14 riporta le scadenze delle lavorazioni a corpo, generate dai contratti di ciascun lotto, e gli interventi pianificati.

- **Sovrapposizioni.** Il 12 dicembre sono previste due lavorazioni sull'Alberata di Viale Rovereto: il sistema le segnala e propone di ripianificare l'intervento o spostare la scadenza.
- **Spostamento di una scadenza a corpo.** È consentito solo entro il margine previsto dal contratto, ±7 giorni, e richiede una motivazione.
- **Carico e spesa.** Un riquadro riporta il carico di lavoro e la spesa prevista per il mese.

Collegamenti principali: RF-16, RF-21, RF-22, RF-25; UC-81, UC-82, UC-83, UC-84, UC-92; US-96, US-97, US-98, US-99, US-107.

---

![](mockup/png/MU-Fig15_notifiche.png)

**MU-Fig.15:** centro notifiche

MU-Fig.15 raccoglie le notifiche del DEC, ordinate per data e contrassegnate con un livello di priorità (alta, media, bassa).

- **Priorità alta.** Le notifiche ad alta priorità, come l'emergenza o una zona passata al rosso, sono inviate anche per email.
- **Eventi in elenco:**
  - risposte delle ditte;
  - interventi conclusi da controllare;
  - scadenze imminenti, con preavviso di 3 giorni;
  - decisioni del RUP;
  - finestre stagionali.
- **Gestione.** Le notifiche si filtrano e si segnano come lette.

Collegamenti principali: RF-23; UC-85, UC-86, UC-87; US-100, US-101, US-102.

---

![](mockup/png/MU-Fig16_contratti.png)

**MU-Fig.16:** ditte e contratti (RUP)

MU-Fig.16 è l'anagrafica dei contratti, che il RUP inserisce a partire dalla documentazione di gara.

- **Elenco.** Per ogni contratto sono indicati tipo, lotto, ditta, validità e stato.
- **Dettaglio.** Il dettaglio riporta:
  - ditta;
  - DEC di riferimento;
  - zone coperte;
  - varianti;
  - lavorazioni a corpo, con la tempistica del contratto e il margine di spostamento concesso al DEC.
- **Azioni.** Dalla stessa schermata si registrano nuove ditte, nuovi contratti e varianti.

Collegamenti principali: RF-25; UC-93, UC-94, UC-95, UC-96; US-108, US-109, US-110, US-111, US-112, US-113, US-114, US-115.

---

![](mockup/png/MU-Fig17_account.png)

**MU-Fig.17:** account del personale (Amministratore)

MU-Fig.17 mostra la gestione degli account. L'esempio riguarda un account bloccato dopo 5 tentativi falliti.

- **Sblocco.** Il blocco si scioglie da solo dopo 30 minuti; l'amministratore può sbloccare prima con «Sblocca ora».
- **Ruolo non modificabile.** Per assegnare un ruolo diverso si disattiva l'account e se ne crea uno nuovo, anche con la stessa email: un'email può appartenere a un solo account attivo. È il caso di Giulia Pedrotti, con l'account RUP disattivato e un nuovo account DEC.
- **Altre azioni:** modificare i dati, reimpostare la password, disattivare l'account.

Collegamenti principali: RF-03, RF-26; UC-06, UC-07, UC-08, UC-09; US-06, US-07, US-08, US-09; RNF-07.

---

![](mockup/png/MU-Fig18_configurazione.png)

**MU-Fig.18:** configurazione dei parametri (Amministratore)

MU-Fig.18 raccoglie i parametri modificabili senza intervenire sul software.

- **Calcolo dello stato delle zone:**
  - pesi dei fattori, inizialmente uguali;
  - soglie del giallo e del rosso;
  - dopo quanti mesi i dati non sono più aggiornati (12).
- **Segnalazioni:** frequenza di acquisizione (2 giorni, al massimo 7) e periodo entro cui la programmazione prevale (7 giorni).
- **Notifiche:** preavviso delle scadenze (3 giorni) e ritardo da notificare al RUP (15 giorni).
- **Zone ed elementi:** tolleranza dal confine per assegnare gli elementi (2 metri).
- **Altre schede:** tipologie e frequenze, modelli di ordine e di sollecito.
- **Prima di salvare.** La simulazione mostra quante zone cambierebbero stato. Si può ripristinare una configurazione precedente.

Collegamenti principali: RF-09, RF-14, RF-23, RF-24; UC-88, UC-89, UC-90, UC-91; US-103, US-104, US-105, US-106; RNF-10.

---

![](mockup/png/MU-Fig19_registro.png)

**MU-Fig.19:** registro delle azioni (RUP)

MU-Fig.19 è il registro delle azioni significative. Per ognuna sono riportati data e ora, autore e ruolo, azione, oggetto, valori precedenti e nuovi. Le voci non sono modificabili.

- **Accesso tecnico.** Le operazioni svolte dall'amministratore con l'accesso tecnico sono contrassegnate. Nell'esempio, lo sblocco anticipato dell'account mostrato in MU-Fig.17.
- **Filtri ed esportazione.** Il registro si filtra per periodo, autore, tipo di azione e oggetto, e si esporta.

Collegamenti principali: RF-26; UC-97, UC-98; US-116, US-117, US-118, US-119; RNF-08.

---

![](mockup/png/MU-Fig20_storico.png)

**MU-Fig.20:** storico degli interventi

MU-Fig.20 consente di ricercare tutti gli interventi e controlli, compresi quelli importati dal gestionale.

- **Ricerca:** per parola chiave, periodo, zona, lotto, ditta, contratto, tipologia e stato.
- **Riepiloghi:** in alto, numero di risultati, spesa preventivata, spesa finale e controlli negativi.
- **Esportazione:** in tabella o come riepilogo PDF.

Collegamenti principali: RF-12, RF-21; UC-40, UC-41, UC-42; US-48, US-49, US-50, US-93.

---

![](mockup/png/MU-Fig21_importazione.png)

**MU-Fig.21:** importazione dei dati (Amministratore)

MU-Fig.21 mostra la procedura guidata di costruzione iniziale e importazione, nell'ultimo passo: lo storico dei lavori dal gestionale, in formato CSV o Excel.

- **Esito dei record.** Il sistema indica per ogni record se è associato a una zona, incerto, non associato o non valido. I record da verificare si correggono uno alla volta oppure in gruppo (stessa descrizione); in alternativa si scartano con una motivazione.
- **Corrispondenza dei campi.** Un riquadro mostra come le colonne del file corrispondono ai dati di Treento.
- **Consolidamento.** Lo storico non cambia finché l'amministratore non conferma. Se il consolidamento non riesce, l'importazione viene annullata per intero.

Collegamenti principali: RF-04, RF-13; UC-10, UC-11, UC-44, UC-45; US-10, US-11, US-12, US-13, US-14, US-52, US-53, US-54.

---

**Schermate non rappresentate**

I 21 mockup coprono 25 dei 26 requisiti funzionali. Non è stata disegnata una schermata dedicata alla gestione dei singoli elementi del verde (RF-06; UC-19…UC-23; US-21…US-27): inserimento, modifica, dismissione, correzione della zona e anomalie. Queste funzioni seguono lo stesso schema della scheda di una zona (MU-Fig.5) e della mappa (MU-Fig.3), dove gli elementi sono già visibili e selezionabili. Restano escluse anche alcune schermate di dettaglio o secondarie (logout, storia degli stati, finestre di conferma), che non aggiungono informazioni rilevanti all'esperienza utente.