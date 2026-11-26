# 4. Use Case – derivazione dai requisiti funzionali

Per ogni requisito funzionale si individuano gli attori coinvolti, gli obiettivi che ciascun attore vuole raggiungere e gli Use Case che li realizzano. Gli identificatori UC-XX sono stabili e indipendenti dagli RF: uno stesso Use Case può contribuire a più requisiti (in quel caso è riportato con il rimando «vedi RF-XX»).

## Attori

| Attore | Tipo | Descrizione |
|---|---|---|
| Utente non autenticato | Umano | Membro del personale che non ha ancora effettuato l'accesso. |
| Personale comunale | Umano (astratto) | Generalizza DEC, RUP e Amministratore: rappresenta qualsiasi utente autenticato. |
| DEC | Umano | Direttore dell'esecuzione del contratto o suo assistente (stessi permessi). Gestisce zone, elementi, segnalazioni, interventi, ordini, controlli, solleciti e penali su tutti i lotti. |
| RUP | Umano | Responsabile unico del progetto. Inserisce e aggiorna ditte e contratti, decide sulle richieste relative a lavori non previsti dal contratto e per il resto consulta in sola lettura informazioni e indicatori. |
| Amministratore | Umano | Gruppo di tecnici informatici che gestisce l'applicazione: account, configurazione e importazioni, con accesso tecnico a tutto il sistema per manutenzione e assistenza. |
| Portale segnalazioni | Sistema esterno | Portale del Comune già in uso da cui provengono le segnalazioni dei cittadini. |
| Posta elettronica istituzionale | Sistema esterno | Casella del Comune usata per inviare ordini e solleciti, ricevere le risposte delle ditte e inviare le email al personale. |
| Servizio meteorologico | Sistema esterno | Fornisce i dati meteo storici e le allerte su Trento. |
| Servizio cartografico | Sistema esterno | Fornisce la cartografia comunale (aree cartografate e censimento del verde) e le basi cartografiche aperte. |

Non sono attori il modulo di assistenza basato su IA, il database e il registro delle azioni, perché sono componenti interni del sistema. Le ditte non sono attori: non interagiscono con Treento, ma con la posta elettronica istituzionale. Il software gestionale interno del Comune non è un attore: i suoi dati vengono esportati dal Comune e caricati dall'amministratore come file (UC-10, UC-44), senza interazione diretta tra i due sistemi. Per le funzionalità periodiche (acquisizione segnalazioni, aggiornamento dello stato, notifiche) l'attore principale è chi beneficia dell'operazione, cioè il DEC, come indicato nelle linee guida del corso; il «Tempo» non è modellato come attore.

---

## RF-01 – Accesso al sistema

**Attori:** Utente non autenticato (principale); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- Utente non autenticato: accedere alle funzionalità del proprio ruolo; sostituire la password temporanea con una personale; recuperare l'accesso in caso di password dimenticata.
- Personale comunale: uscire dal sistema in modo sicuro.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-01 | Effettuare il login | Utente non autenticato | – | Accedere alle funzionalità del proprio ruolo |
| UC-02 | Cambiare la password temporanea («extend» UC-01) | Utente non autenticato | – | Impostare una password personale al primo accesso |
| UC-03 | Recuperare la password («extend» UC-01) | Utente non autenticato | Posta elettronica istituzionale | Ripristinare l'accesso dopo aver dimenticato la password |
| UC-04 | Effettuare il logout | Personale comunale | – | Chiudere la sessione di lavoro |

## RF-02 – Funzionalità disponibili per ruolo

**Attori:** Personale comunale (principale) e, per specializzazione, DEC, RUP, Amministratore.

**Obiettivi:**
- Personale comunale: trovare all'accesso solo le funzioni del proprio ruolo.
- RUP: consultare tutte le informazioni operative senza poterle modificare, salvo ditte e contratti.
- Amministratore: disporre di un accesso tecnico completo per manutenzione, assistenza e correzione di errori.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-05 | Visualizzare le funzionalità del proprio ruolo («include» da UC-01) | Personale comunale | – | Avere a disposizione le funzioni previste per il ruolo |

Nota: RF-02 è un requisito trasversale; i permessi sono realizzati dall'insieme degli Use Case associati a ciascun attore (in particolare, per il RUP, dagli Use Case di sola consultazione di RF-07, RF-08, RF-12, RF-15, RF-19, RF-21, RF-22 e dagli Use Case di gestione di ditte e contratti di RF-25). L'accesso tecnico completo dell'amministratore non è modellato come insieme di Use Case operativi: serve a manutenzione, assistenza e correzione di errori, non sostituisce le decisioni di DEC e RUP ed è sempre registrato (RF-26).

## RF-03 – Gestione degli account del personale

**Attori:** Amministratore (principale); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- Amministratore: dare accesso a un nuovo membro del personale; mantenere aggiornati i dati degli account (il ruolo non è modificabile); togliere, restituire o sbloccare l'accesso.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-06 | Consultare gli account del personale | Amministratore | – | Avere l'elenco degli utenti con ruolo e stato |
| UC-07 | Creare un account | Amministratore | Posta elettronica istituzionale | Abilitare un nuovo utente con un ruolo |
| UC-08 | Modificare un account | Amministratore | Posta elettronica istituzionale | Aggiornare i dati di un utente (il ruolo non è modificabile) |
| UC-09 | Disattivare o riattivare un account | Amministratore | Posta elettronica istituzionale | Togliere, restituire o sbloccare l'accesso mantenendo lo storico |

## RF-04 – Costruzione iniziale delle zone

**Attori:** Amministratore (principale); Servizio cartografico (secondario); DEC.

**Obiettivi:**
- Amministratore: ottenere una prima proposta di zone a partire dalla cartografia comunale, dal censimento, dai lotti e dai dati del gestionale.
- DEC: esaminare le zone proposte prima di validarle.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-10 | Caricare le fonti dei dati iniziali | Amministratore | Servizio cartografico | Rendere disponibili censimento, aree cartografate, perimetri dei lotti e dati del gestionale |
| UC-11 | Generare la proposta di suddivisione in zone («include» UC-10) | Amministratore | Servizio cartografico | Ottenere zone candidate con perimetro, nome e lotto |
| UC-12 | Consultare le zone proposte | DEC | Servizio cartografico | Esaminare la bozza di suddivisione |

## RF-05 – Validazione e modifica delle zone

**Attori:** DEC (principale); Servizio cartografico (secondario).

**Obiettivi:**
- DEC: ottenere una suddivisione in zone corretta, coerente con i lotti e con l'organizzazione dei lavori, e renderla operativa.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-13 | Modificare una zona (Use Case generale) | DEC | Servizio cartografico | Correggere la suddivisione nel rispetto dei lotti |
| UC-14 | Unire zone (specializza UC-13) | DEC | Servizio cartografico | Accorpare zone troppo piccole dello stesso lotto |
| UC-15 | Dividere una zona (specializza UC-13) | DEC | Servizio cartografico | Separare zone troppo grandi |
| UC-16 | Modificare il perimetro di una zona (specializza UC-13) | DEC | Servizio cartografico | Spostare un confine senza uscire dal lotto |
| UC-17 | Rinominare e classificare una zona (specializza UC-13) | DEC | – | Assegnare nome e tipologia |
| UC-18 | Approvare una zona | DEC | – | Rendere la zona operativa |

## RF-06 – Gestione degli elementi e assegnazione alle zone

**Attori:** DEC (principale).

**Obiettivi:**
- DEC: mantenere aggiornato l'inventario degli elementi; avere ogni elemento nella zona giusta; segnalare i problemi dei singoli elementi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-19 | Inserire un elemento | DEC | – | Aggiungere un elemento al patrimonio verde |
| UC-20 | Assegnare automaticamente un elemento a una zona («include» da UC-19) | DEC | – | Ottenere l'assegnazione secondo la regola a priorità |
| UC-21 | Modificare o rimuovere un elemento | DEC | – | Aggiornare dati, posizione o dismettere un elemento |
| UC-22 | Correggere l'assegnazione di un elemento («extend» UC-19) | DEC | – | Spostare manualmente l'elemento in un'altra zona |
| UC-23 | Registrare un'anomalia su un elemento | DEC | – | Segnalare un problema (es. fontana guasta) |

## RF-07 – Mappa delle zone

**Attori:** DEC, RUP (principali); Servizio cartografico (secondario).

**Obiettivi:**
- DEC e RUP: avere una visione d'insieme dello stato del verde e dei lotti; individuare rapidamente le zone critiche e le emergenze; vedere in sintesi la situazione di una zona.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-24 | Visualizzare la mappa delle zone | DEC, RUP | Servizio cartografico | Vedere zone, stati e lotti su Trento |
| UC-25 | Filtrare la mappa («extend» UC-24) | DEC, RUP | – | Restringere per stato, lotto, quartiere, elemento, lavoro |
| UC-26 | Visualizzare gli elementi di una zona sulla mappa («extend» UC-24) | DEC, RUP | Servizio cartografico | Vedere i singoli elementi aumentando il dettaglio |
| UC-27 | Visualizzare la scheda sintetica di una zona («extend» UC-24) | DEC, RUP | – | Leggere lotto, composizione, stato, ultimi interventi e controlli, segnalazioni |

## RF-08 – Consultazione delle aree verdi

**Attori:** DEC, RUP (principali).

**Obiettivi:**
- DEC e RUP: trovare le zone per gravità, lotto, quartiere o data dell'ultimo intervento; consultare tutte le informazioni di una zona, compresi i contratti attivi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-28 | Consultare l'elenco delle zone | DEC, RUP | – | Avere l'elenco ordinabile delle zone |
| UC-29 | Consultare la scheda completa di una zona | DEC, RUP | – | Vedere consigli, contratti, composizione, storico, controlli e segnalazioni della zona |

## RF-09 – Calcolo dello stato delle zone

**Attori:** DEC (principale, beneficiario); Servizio meteorologico (secondario); RUP.

**Obiettivi:**
- DEC: avere uno stato delle zone sempre aggiornato e affidabile; capire perché una zona ha un certo stato.
- RUP: conoscere l'evoluzione dello stato delle zone nel tempo.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-30 | Aggiornare lo stato delle zone | DEC | Servizio meteorologico | Ricalcolare lo stato in base ai fattori, comprese le tempistiche contrattuali |
| UC-31 | Consultare i fattori dello stato di una zona («extend» UC-29) | DEC, RUP | – | Capire perché la zona ha quello stato |
| UC-32 | Consultare la storia degli stati di una zona («extend» UC-29) | DEC, RUP | – | Vedere come è cambiata la zona nel tempo |

## RF-10 – Consigli di intervento

**Attori:** DEC (principale); Servizio meteorologico (secondario); RUP.

**Obiettivi:**
- DEC: sapere quali lavori fare, entro quando e con quale priorità, e se sono già previsti dal contratto; capire su quali dati si basa il consiglio per fidarsi o contraddirlo.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-33 | Consultare i consigli di intervento di una zona | DEC, RUP | Servizio meteorologico | Conoscere lavori, scadenza, gravità e collocazione contrattuale proposti |
| UC-34 | Consultare la motivazione di un consiglio («extend» UC-33) | DEC, RUP | – | Vedere motivazione e dati di supporto |

## RF-11 – Decisione sui consigli

**Attori:** DEC (principale).

**Obiettivi:**
- DEC: decidere in modo consapevole se e quando intervenire; lasciare traccia della decisione; contribuire a migliorare i consigli.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-35 | Decidere su un consiglio (Use Case generale) | DEC | – | Registrare una decisione sulla proposta |
| UC-36 | Avviare i lavori da un consiglio (specializza UC-35) | DEC | – | Dare seguito al consiglio secondo la sua collocazione contrattuale |
| UC-37 | Rimandare un consiglio (specializza UC-35) | DEC | – | Posticipare con motivazione e data di riesame |
| UC-38 | Dichiarare non necessario un intervento (specializza UC-35) | DEC | – | Scartare il consiglio con motivazione |
| UC-39 | Valutare l'utilità di un consiglio («extend» UC-35) | DEC | – | Esprimere un giudizio sul consiglio |

## RF-12 – Storico degli interventi

**Attori:** DEC, RUP (principali).

**Obiettivi:**
- DEC e RUP: ritrovare rapidamente gli interventi passati, i controlli e i relativi costi; produrre riepiloghi.
- DEC: completare la documentazione di un intervento.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-40 | Ricercare gli interventi nello storico | DEC, RUP | – | Trovare interventi per zona, lotto, ditta, contratto, periodo, tipologia con totali |
| UC-41 | Consultare il dettaglio di un intervento | DEC, RUP | – | Vedere dati, contratto, costi, controlli, solleciti, penali, foto e documenti |
| UC-42 | Esportare lo storico («extend» UC-40) | DEC, RUP | – | Ottenere i risultati in forma tabellare o come documento |
| UC-43 | Allegare documenti e fotografie a un intervento | DEC | – | Completare la documentazione (preventivi, fatture, foto) |

## RF-13 – Importazione dei dati storici

**Attori:** Amministratore (principale).

**Obiettivi:**
- Amministratore: portare nel sistema i lavori e i controlli già registrati nel gestionale del Comune, se utili, correttamente associati a zone ed elementi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-44 | Importare i dati storici | Amministratore | – | Caricare i lavori e i controlli passati nel formato dello storico |
| UC-45 | Correggere i record non associati («extend» UC-44) | Amministratore | – | Associare o normalizzare i record problematici |

## RF-14 – Acquisizione delle segnalazioni

**Attori:** DEC (principale, beneficiario); Portale segnalazioni (secondario).

**Obiettivi:**
- DEC: avere a disposizione le segnalazioni sul verde senza inserirle a mano; poter aggiornare subito le segnalazioni quando serve.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-46 | Acquisire le segnalazioni | DEC | Portale segnalazioni | Ricevere ogni 2 giorni le segnalazioni sul verde |
| UC-47 | Richiedere un'acquisizione immediata («include» UC-46) | DEC | Portale segnalazioni | Aggiornare le segnalazioni fuori dal ciclo |

## RF-15 – Gestione e classificazione delle segnalazioni

**Attori:** DEC (principale); RUP (consultazione).

**Obiettivi:**
- DEC: sapere quali problemi segnalano i cittadini e dove; non gestire più volte lo stesso problema; collegare le segnalazioni ai lavori che le risolvono; reagire subito alle emergenze.
- RUP: consultare le segnalazioni e il loro esito.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-48 | Consultare le segnalazioni | DEC, RUP | – | Vedere segnalazioni per zona, stato, tipologia, urgenza |
| UC-49 | Prendere in carico una segnalazione | DEC | – | Indicare che la segnalazione è in gestione |
| UC-50 | Correggere la classificazione di una segnalazione | DEC | – | Modificare zona, tipologia o urgenza stimate |
| UC-51 | Gestire un gruppo di segnalazioni duplicate | DEC | – | Confermare, separare o unire segnalazioni sullo stesso problema |
| UC-52 | Collegare una segnalazione a un intervento | DEC | – | Associare la segnalazione al lavoro o alla lavorazione a corpo che la risolve |
| UC-53 | Chiudere una segnalazione | DEC | – | Concludere la gestione della segnalazione |
| UC-54 | Gestire un'emergenza | DEC | – | Valutare l'emergenza e decidere come intervenire |

## RF-16 – Creazione di un intervento

**Attori:** DEC (principale).

**Obiettivi:**
- DEC: disporre un lavoro su una zona o su elementi specifici, sapendo subito se e con quale contratto può essere affidato.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-55 | Creare un intervento (Use Case generale) | DEC | – | Registrare un nuovo lavoro con contratto, classificazione, scadenza e stato |
| UC-56 | Creare un intervento manualmente (specializza UC-55) | DEC | – | Disporre un lavoro non proposto dal sistema |
| UC-57 | Creare un intervento urgente da un'emergenza (specializza UC-55; «extend» UC-54) | DEC | – | Intervenire subito su un'emergenza |
| UC-36 | Avviare i lavori da un consiglio (vedi RF-11; «include» UC-55) | DEC | – | Trasformare un consiglio in intervento |

## RF-17 – Lavori non previsti dal contratto

**Attori:** DEC, RUP (principali).

**Obiettivi:**
- DEC: ottenere dal RUP la decisione necessaria per affidare un lavoro non previsto dal contratto e, se accolta, collegare l'intervento al contratto con cui viene affidato.
- RUP: valutare le richieste di variante o di nuovo affidamento.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-58 | Inoltrare una richiesta di variante o di nuovo affidamento («extend» UC-55) | DEC | – | Sottoporre al RUP un lavoro non previsto dal contratto |
| UC-59 | Consultare le richieste in attesa di decisione | RUP | – | Sapere su quali richieste deve decidere |
| UC-60 | Accogliere una richiesta | RUP | – | Consentire l'affidamento del lavoro |
| UC-61 | Respingere una richiesta | RUP | – | Bloccare l'affidamento indicando la motivazione |
| UC-62 | Associare il contratto di affidamento a un intervento | DEC | – | Collegare l'intervento alla variante o al nuovo contratto registrati dal RUP |

## RF-18 – Preparazione e invio dell'ordine alla ditta

**Attori:** DEC (principale); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- DEC: preparare rapidamente un ordine completo e conforme al modello; rivolgersi alla ditta titolare del contratto; inviarlo dal canale ufficiale.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-63 | Preparare un ordine di lavoro | DEC | – | Ottenere un ordine precompilato e completo |
| UC-64 | Individuare contratto e ditta («include» da UC-63) | DEC | – | Confermare il contratto e la ditta titolare per zona e lavorazione |
| UC-65 | Compilare l'ordine con il supporto del sistema («include» da UC-63) | DEC | – | Verificare e modificare voci, lavorazioni e descrizione proposte |
| UC-66 | Inviare l'ordine alla ditta | DEC | Posta elettronica istituzionale | Trasmettere l'ordine confermato |

## RF-19 – Corrispondenza e avanzamento dell'intervento

**Attori:** DEC (principale); Posta elettronica istituzionale (principale per la ricezione, secondario per l'invio); RUP (consultazione).

**Obiettivi:**
- DEC: avere in un unico punto tutta la corrispondenza di un lavoro; sapere a che punto è ogni intervento e lavorazione a corpo; sollecitare le ditte in ritardo.
- Posta elettronica istituzionale: consegnare al sistema le risposte delle ditte.
- RUP: conoscere l'avanzamento dei lavori.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-67 | Ricevere una risposta della ditta | Posta elettronica istituzionale | – | Collegare la risposta all'intervento corrispondente |
| UC-68 | Consultare la corrispondenza di un intervento | DEC, RUP | – | Leggere ordini, solleciti e risposte di un lavoro |
| UC-69 | Associare manualmente una risposta a un intervento («extend» UC-67) | DEC | – | Collegare le risposte non riconosciute |
| UC-70 | Aggiornare lo stato di un intervento | DEC | – | Registrare accettazione, inizio, conclusione |
| UC-71 | Sollecitare una ditta («extend» UC-68) | DEC | Posta elettronica istituzionale | Sollecitare un lavoro in ritardo o con esito negativo del controllo |

## RF-20 – Controlli sui lavori e penali

**Attori:** DEC (principale); Posta elettronica istituzionale (secondario, per il sollecito).

**Obiettivi:**
- DEC: documentare ogni controllo eseguito sui lavori; considerare chiusi solo i lavori controllati positivamente; far eseguire i lavori non svolti, sollecitando la ditta e registrando l'eventuale penale.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-72 | Consultare i lavori da controllare | DEC | – | Sapere quali interventi conclusi e lavorazioni a corpo scadute controllare |
| UC-73 | Registrare un controllo (Use Case generale) | DEC | – | Documentare un controllo con data, oggetto, esito, note e foto |
| UC-74 | Registrare un controllo con esito positivo (specializza UC-73) | DEC | – | Chiudere il lavoro e aggiornare lo stato della zona |
| UC-75 | Registrare un controllo con esito positivo con riserva (specializza UC-73) | DEC | – | Chiudere il lavoro annotando la riserva |
| UC-76 | Registrare un controllo con esito negativo (specializza UC-73; «include» UC-71) | DEC | Posta elettronica istituzionale | Mantenere aperto il lavoro e sollecitare la ditta |
| UC-77 | Registrare una penale («extend» UC-76) | DEC | – | Documentare la penale per un lavoro non eseguito dopo il sollecito |

## RF-21 – Dashboard lavori e indicatori

**Attori:** DEC, RUP (principali).

**Obiettivi:**
- DEC: avere sotto controllo i lavori, soprattutto quelli in ritardo e da controllare.
- RUP: disporre di indicatori affidabili su ditte, lotti, spese, solleciti e penali; valutare la qualità dei consigli del sistema.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-78 | Consultare la dashboard lavori | DEC, RUP | – | Vedere interventi e lavorazioni a corpo, ritardi e controlli in attesa |
| UC-79 | Consultare gli indicatori | DEC, RUP | – | Leggere tempi, spese, controlli negativi, solleciti, penali, stati, qualità dei consigli |
| UC-80 | Filtrare gli indicatori («extend» UC-79) | DEC, RUP | – | Restringere per periodo, lotto, zona e ditta |

## RF-22 – Calendario della manutenzione

**Attori:** DEC (principale); RUP (consultazione).

**Obiettivi:**
- DEC: avere sotto controllo le scadenze delle lavorazioni a corpo previste dai contratti; pianificare i lavori; evitare sovrapposizioni.
- RUP: conoscere il carico di lavoro e la spesa prevista per periodo e per lotto.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-81 | Consultare il calendario della manutenzione | DEC, RUP | – | Vedere lavorazioni a corpo e interventi programmati |
| UC-82 | Pianificare un intervento nel calendario | DEC | – | Fissare il periodo di esecuzione di un lavoro |
| UC-83 | Consultare le sovrapposizioni («extend» UC-81) | DEC | – | Individuare lavori in conflitto nella stessa zona |
| UC-84 | Consultare carico di lavoro e spesa prevista («extend» UC-81) | DEC, RUP | – | Valutare il lavoro e la spesa di un periodo e di un lotto |

## RF-23 – Notifiche e scadenze

**Attori:** DEC, RUP (principali); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- DEC e RUP: essere avvisati di ciò che richiede attenzione, distinguendo ciò che è urgente da ciò che non lo è.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-85 | Ricevere una notifica | DEC, RUP | Posta elettronica istituzionale | Essere avvisato di un evento (in app e, se alta priorità, per email) |
| UC-86 | Consultare il centro notifiche | DEC, RUP | – | Rivedere tutte le notifiche ricevute |
| UC-87 | Aprire l'oggetto di una notifica («extend» UC-86) | DEC, RUP | – | Raggiungere direttamente zona, intervento, segnalazione o richiesta |

## RF-24 – Configurazione dei parametri

**Attori:** Amministratore (principale); DEC.

**Obiettivi:**
- Amministratore: adattare il sistema alle regole concordate con il Comune.
- DEC: spostare una scadenza di una lavorazione a corpo, solo quando il contratto lo consente.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-88 | Configurare il calcolo dello stato delle zone | Amministratore | – | Impostare pesi, soglie e limite dei dati non aggiornati |
| UC-89 | Configurare tipologie, frequenze e finestre stagionali | Amministratore | – | Definire le manutenzioni attese in assenza di tempistiche contrattuali e la tolleranza di assegnazione degli elementi |
| UC-90 | Configurare i modelli di ordine | Amministratore | – | Definire campi e allegati degli ordini per tipologia di lavoro |
| UC-91 | Configurare acquisizione segnalazioni e notifiche | Amministratore | Portale segnalazioni | Impostare periodo, intervallo di prevalenza, livelli di notifica, preavviso delle scadenze e soglia di ritardo |
| UC-92 | Spostare la scadenza di una lavorazione a corpo | DEC | – | Modificare una scadenza, solo se il contratto lo consente ed entro il margine previsto, con motivazione |

## RF-25 – Anagrafica delle ditte e dei contratti

**Attori:** RUP (principale); DEC, Amministratore (consultazione).

**Obiettivi:**
- RUP: mantenere aggiornati ditte e contratti a partire dalla documentazione di gara del Comune, registrando anche le varianti.
- DEC e Amministratore: conoscere le ditte, i contratti attivi e le lavorazioni comprese.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-93 | Consultare ditte e contratti | RUP, DEC, Amministratore | – | Vedere ditte, contatti, contratti, lotti e lavorazioni |
| UC-94 | Inserire o modificare una ditta | RUP | – | Registrare dati, contatti e competenze |
| UC-95 | Gestire i contratti | RUP | – | Registrare contratto, lotto, zone, periodo, DEC, lavorazioni a corpo (con tempistiche e margine di modifica) e a misura, varianti |
| UC-96 | Disattivare una ditta o un contratto | RUP | – | Escluderli dai nuovi interventi mantenendo lo storico |

## RF-26 – Registro delle azioni

**Attori:** RUP, Amministratore (principali).

**Obiettivi:**
- RUP e Amministratore: sapere chi ha fatto cosa e quando, per trasparenza e in caso di contestazioni con le ditte.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-97 | Consultare il registro delle azioni | RUP, Amministratore | – | Ricostruire le azioni svolte |
| UC-98 | Filtrare il registro («extend» UC-97) | RUP, Amministratore | – | Restringere per autore, periodo, tipo di azione, oggetto |

---

# 4. Descrizione testuale degli Use Case – Parte 1 (RF-01 … RF-08)

Convenzioni: nel flusso principale «Sistema» indica Treento. I flussi alternativi (A) descrivono scenari validi diversi da quello principale; le eccezioni (E) descrivono errori o condizioni che impediscono di completare lo Use Case. Gli Use Case inclusi/estesi senza identificatore sono sotto-funzionalità che verranno rappresentate nei relativi Use Case Diagram.

---

# RF-01 – Accesso al sistema

## UC-01 – Effettuare il login
**Attore principale:** Utente non autenticato · **Attori secondari:** – · **RF collegati:** RF-01, RF-02

| | |
|---|---|
| **Obiettivo** | Accedere a Treento e alle funzionalità previste per il proprio ruolo. |
| **Precondizioni** | L'utente possiede un account attivo creato dall'amministratore e non è autenticato. |
| **Postcondizioni** | L'utente è autenticato, la sessione è avviata e il sistema rende disponibili le funzionalità del suo ruolo. L'accesso è registrato nel registro delle azioni. |
| **Use Case inclusi** | Verificare le credenziali; Verificare lo stato dell'account; UC-05 Visualizzare le funzionalità del proprio ruolo. |
| **Use Case estesi** | UC-02 Cambiare la password temporanea; UC-03 Recuperare la password. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre l'indirizzo di Treento dal browser. |
| 2 | Sistema | Richiede nome utente e password e offre la possibilità di recuperare la password dimenticata. |
| 3 | Utente | Inserisce nome utente e password e chiede di accedere. |
| 4 | Sistema | Verifica che le credenziali siano corrette. |
| 5 | Sistema | Verifica che l'account sia attivo e non bloccato. |
| 6 | Sistema | Riconosce il ruolo associato all'account e avvia la sessione. |
| 7 | Sistema | Rende disponibili le funzionalità previste per il ruolo (UC-05). |

**Flussi alternativi**
- **A1 – Primo accesso con password temporanea.** Al passo 6, se la password utilizzata è temporanea, il sistema avvia UC-02; al termine prosegue dal passo 7.
- **A2 – Password dimenticata.** Al passo 3 l'utente indica di aver dimenticato la password; si avvia UC-03 e lo Use Case termina.

**Eccezioni**
- **E1 – Credenziali errate.** Al passo 4, se nome utente o password non sono corretti, il sistema mostra un messaggio di errore generico (senza indicare quale dato è errato), registra il tentativo fallito e torna al passo 2.
- **E2 – Account bloccato per troppi tentativi.** Al passo 4, se si raggiunge il numero massimo di tentativi consecutivi falliti (RNF-07), il sistema blocca l'account per 30 minuti (RNF-07) e informa l'utente; trascorso questo tempo l'account torna utilizzabile automaticamente, oppure può essere sbloccato prima dall'amministratore (UC-09). Lo Use Case termina.
- **E3 – Account disattivato.** Al passo 5, se l'account è disattivato, il sistema nega l'accesso e informa l'utente di rivolgersi all'amministratore. Lo Use Case termina.
- **E4 – Account bloccato.** Al passo 5, se l'account è ancora bloccato per tentativi falliti, il sistema nega l'accesso e indica che potrà riprovare allo scadere del blocco. Lo Use Case termina.

---

## UC-02 – Cambiare la password temporanea
**Attore principale:** Utente non autenticato · **Attori secondari:** – · **RF collegati:** RF-01, RF-03

| | |
|---|---|
| **Obiettivo** | Sostituire la password temporanea ricevuta all'attivazione dell'account con una password personale. |
| **Precondizioni** | L'utente ha inserito credenziali corrette e la password utilizzata è temporanea (UC-01). |
| **Postcondizioni** | La password temporanea è sostituita da quella personale e non è più valida; l'utente prosegue l'accesso. |
| **Use Case inclusi** | Verificare i requisiti della password. |
| **Use Case estesi** | – (estende UC-01). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Informa l'utente che deve definire una nuova password e mostra i requisiti richiesti. |
| 2 | Utente | Inserisce la nuova password e la conferma. |
| 3 | Sistema | Verifica che la password rispetti i requisiti (RNF-07), che le due password coincidano e che sia diversa da quella temporanea. |
| 4 | Sistema | Salva la nuova password, invalida quella temporanea e conferma l'operazione. |
| 5 | Sistema | Restituisce il controllo a UC-01, che prosegue rendendo disponibili le funzionalità del ruolo. |

**Flussi alternativi**
- **A1 – Interruzione.** Se l'utente abbandona l'operazione senza completare il cambio, l'accesso non viene completato; al successivo login il sistema richiede di nuovo il cambio password.

**Eccezioni**
- **E1 – Password non conforme.** Al passo 3, se la password non rispetta i requisiti o le due password non coincidono, il sistema indica il motivo e torna al passo 2.
- **E2 – Errore di salvataggio.** Al passo 4, se il sistema non riesce a salvare la password, mostra un messaggio di errore e la password temporanea resta valida.
- **E3 – Password temporanea scaduta.** Al passo 1, se sono trascorse più di 72 ore dall'invio della password temporanea (RNF-07), il sistema non consente l'accesso e invita l'utente a chiedere all'amministratore una nuova password temporanea (UC-08 A1). Lo Use Case termina.

---

## UC-03 – Recuperare la password
**Attore principale:** Utente non autenticato · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-01

| | |
|---|---|
| **Obiettivo** | Ripristinare l'accesso dopo aver dimenticato la password. |
| **Precondizioni** | L'utente non è autenticato e possiede un account associato a un indirizzo email istituzionale. |
| **Postcondizioni** | L'utente ha definito una nuova password valida; il collegamento di ripristino non è più utilizzabile. |
| **Use Case inclusi** | Inviare il collegamento di ripristino; Verificare i requisiti della password. |
| **Use Case estesi** | – (estende UC-01). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Dichiara di aver dimenticato la password. |
| 2 | Sistema | Chiede l'indirizzo email associato all'account. |
| 3 | Utente | Inserisce l'indirizzo email e conferma. |
| 4 | Sistema | Se l'indirizzo corrisponde a un account attivo, invia tramite la posta elettronica istituzionale un collegamento di ripristino valido 10 minuti (RNF-07). |
| 5 | Sistema | Mostra un messaggio che conferma l'invio, senza rivelare se l'indirizzo è registrato. |
| 6 | Utente | Apre il collegamento ricevuto. |
| 7 | Sistema | Richiede la nuova password. |
| 8 | Utente | Inserisce e conferma la nuova password. |
| 9 | Sistema | Verifica i requisiti, salva la nuova password, invalida il collegamento e consente all'utente di accedere con la nuova password. |

**Flussi alternativi**
- **A1 – Indirizzo non registrato o account disattivato.** Al passo 4 il sistema non invia nulla ma, per sicurezza, mostra comunque il messaggio del passo 5. Lo Use Case termina.

**Eccezioni**
- **E1 – Collegamento scaduto o già usato.** Al passo 7, se il collegamento non è più valido, il sistema lo segnala e propone di ripetere la richiesta (passo 2).
- **E2 – Password non conforme.** Al passo 9, se la password non rispetta i requisiti, il sistema indica il motivo e torna al passo 8.
- **E3 – Invio email non riuscito.** Al passo 4, se l'invio non riesce, il sistema mostra un messaggio di errore e invita a riprovare più tardi.

---

## UC-04 – Effettuare il logout
**Attore principale:** Personale comunale · **Attori secondari:** – · **RF collegati:** RF-01

| | |
|---|---|
| **Obiettivo** | Chiudere in modo sicuro la propria sessione di lavoro. |
| **Precondizioni** | L'utente è autenticato. |
| **Postcondizioni** | La sessione è chiusa; per usare di nuovo il sistema è necessario un nuovo login. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede di uscire dal sistema. |
| 2 | Sistema | Se ci sono modifiche non salvate, chiede conferma. |
| 3 | Utente | Conferma l'uscita. |
| 4 | Sistema | Chiude la sessione. |

**Flussi alternativi**
- **A1 – Uscita annullata.** Al passo 3 l'utente annulla; il sistema mantiene la sessione aperta.
- **A2 – Scadenza per inattività.** Se l'utente resta inattivo oltre il limite previsto (RNF-07), il sistema chiude automaticamente la sessione e alla successiva azione richiede un nuovo accesso, informando l'utente.

**Eccezioni**
- – 

---

# RF-02 – Funzionalità disponibili per ruolo

## UC-05 – Visualizzare le funzionalità del proprio ruolo
**Attore principale:** Personale comunale (DEC, RUP, Amministratore) · **Attori secondari:** – · **RF collegati:** RF-02, RF-07

| | |
|---|---|
| **Obiettivo** | Avere a disposizione, dopo l'accesso, solo le funzionalità previste per il proprio ruolo. |
| **Precondizioni** | L'utente si è autenticato con successo (UC-01). |
| **Postcondizioni** | All'utente sono disponibili soltanto le funzionalità consentite dal suo ruolo. |
| **Use Case inclusi** | Determinare i permessi del ruolo. |
| **Use Case estesi** | – (incluso in UC-01). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Determina i permessi associati al ruolo dell'utente. |
| 2 | Sistema | Rende disponibili all'utente le sole funzionalità consentite. |
| 3 | Sistema | Presenta il punto di partenza del ruolo: per DEC e RUP la mappa delle zone (UC-24) con il riepilogo delle notifiche e delle scadenze; per l'Amministratore le funzioni di amministrazione. |
| 4 | Utente | Sceglie la funzionalità da utilizzare. |

**Flussi alternativi**
- **A1 – RUP.** Al passo 2, per il RUP il sistema rende disponibili le funzionalità operative in sola consultazione, senza possibilità di creare, modificare o inviare; in più rende disponibili la decisione sulle richieste di variante o di nuovo affidamento, la gestione dell'anagrafica di ditte e contratti e la consultazione del registro delle azioni.
- **A2 – Notifiche ad alta priorità in attesa.** Al passo 3, se sono presenti notifiche ad alta priorità non lette, il sistema le mette in evidenza in apertura.

**Eccezioni**
- **E1 – Accesso a una funzione non consentita.** Se l'utente tenta di raggiungere direttamente una funzionalità non prevista per il suo ruolo, il sistema nega l'accesso, mostra un messaggio e registra il tentativo.

---

# RF-03 – Gestione degli account del personale

## UC-06 – Consultare gli account del personale
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-03

| | |
|---|---|
| **Obiettivo** | Avere l'elenco degli utenti con ruolo e stato dell'account. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | È visualizzato l'elenco degli account richiesto; nessun dato è modificato. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare gli account; UC-07 Creare un account; UC-08 Modificare un account; UC-09 Disattivare o riattivare un account. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede all'elenco degli account del personale. |
| 2 | Sistema | Mostra l'elenco degli account con nome, cognome, email, ruolo, stato (attivo, disattivato, bloccato) e data dell'ultimo accesso. |
| 3 | Amministratore | Seleziona un account. |
| 4 | Sistema | Mostra il dettaglio dell'account con le operazioni disponibili. |

**Flussi alternativi**
- **A1 – Ricerca e filtri.** Al passo 2 l'amministratore filtra per ruolo o stato o cerca per nome o email; il sistema aggiorna l'elenco.
- **A2 – Nessun risultato.** Se nessun account soddisfa i criteri, il sistema mostra un messaggio informativo.

**Eccezioni**
- **E1 – Errore di caricamento.** Se il sistema non riesce a recuperare gli account, mostra un messaggio di errore e propone di riprovare.

---

## UC-07 – Creare un account
**Attore principale:** Amministratore · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-03, RF-01

| | |
|---|---|
| **Obiettivo** | Abilitare un nuovo membro del personale all'uso del sistema con un ruolo. |
| **Precondizioni** | L'amministratore è autenticato; la persona non possiede già un account attivo. |
| **Postcondizioni** | L'account è creato e attivo con il ruolo assegnato; all'indirizzo email è stata inviata la password temporanea; l'operazione è registrata. |
| **Use Case inclusi** | Verificare l'unicità dell'email; Generare e inviare la password temporanea. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la creazione di un nuovo account. |
| 2 | Sistema | Richiede nome, cognome, email istituzionale e ruolo (DEC, RUP, Amministratore). |
| 3 | Amministratore | Compila i campi e conferma. |
| 4 | Sistema | Verifica che i campi obbligatori siano compilati e che l'email non sia già associata a un altro account attivo. |
| 5 | Sistema | Crea l'account, genera una password temporanea valida 72 ore (RNF-07) e la invia all'indirizzo indicato tramite la posta elettronica istituzionale. |
| 6 | Sistema | Registra l'operazione e conferma la creazione mostrando l'account nell'elenco. |

**Flussi alternativi**
- **A1 – Annullamento.** Al passo 3 l'amministratore annulla; nessun account viene creato.

**Eccezioni**
- **E1 – Campi mancanti o non validi.** Al passo 4 il sistema evidenzia i campi da correggere e torna al passo 3.
- **E2 – Email già registrata.** Al passo 4 il sistema segnala che esiste già un account attivo con quell'email e non lo crea; l'email di un account disattivato può invece essere usata per un nuovo account (RF-03).
- **E3 – Invio della password non riuscito.** Al passo 5, se l'email non può essere inviata, l'account viene creato ma il sistema lo segnala e consente di ripetere l'invio dal dettaglio dell'account.

---

## UC-08 – Modificare un account
**Attore principale:** Amministratore · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-03

| | |
|---|---|
| **Obiettivo** | Aggiornare i dati di un utente (nome, cognome, email); il ruolo non è modificabile (RF-03). |
| **Precondizioni** | L'amministratore è autenticato e ha selezionato un account (UC-06). |
| **Postcondizioni** | I dati dell'account sono aggiornati; l'operazione è registrata con i valori precedenti. |
| **Use Case inclusi** | Verificare l'unicità dell'email. |
| **Use Case estesi** | Reimpostare la password temporanea. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la modifica dell'account selezionato. |
| 2 | Sistema | Mostra i dati modificabili (nome, cognome, email); il ruolo è visibile ma non modificabile. |
| 3 | Amministratore | Modifica i dati e conferma. |
| 4 | Sistema | Verifica i dati e che l'email non sia associata a un altro account attivo. |
| 5 | Sistema | Salva le modifiche, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Reimpostazione della password.** Al passo 1 l'amministratore richiede la reimpostazione della password; il sistema genera una nuova password temporanea valida 72 ore (RNF-07), la invia all'utente e invalida quella precedente.
- **A2 – Cambio di ruolo.** Se a una persona deve essere assegnato un ruolo diverso, il sistema indica che il ruolo non è modificabile: l'amministratore disattiva l'account (UC-09) e ne crea uno nuovo con il nuovo ruolo (UC-07), anche con lo stesso indirizzo email (CLAR-11).

**Eccezioni**
- **E1 – Dati non validi o email già in uso da un altro account attivo.** Al passo 4 il sistema evidenzia l'errore e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 5 il sistema mostra un messaggio di errore; i dati restano invariati.

---

## UC-09 – Disattivare o riattivare un account
**Attore principale:** Amministratore · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-03, RF-26

| | |
|---|---|
| **Obiettivo** | Togliere, restituire o sbloccare l'accesso a un utente mantenendo la storia delle sue azioni. |
| **Precondizioni** | L'amministratore è autenticato e ha selezionato un account (UC-06). |
| **Postcondizioni** | L'account è disattivato (l'utente non può più accedere e le sessioni aperte sono chiuse), riattivato o sbloccato; le azioni registrate in precedenza restano consultabili; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la disattivazione di un account attivo. |
| 2 | Sistema | Chiede conferma e la motivazione della disattivazione. |
| 3 | Amministratore | Inserisce la motivazione e conferma. |
| 4 | Sistema | Disattiva l'account, chiude le eventuali sessioni aperte, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Riattivazione.** Al passo 1, per un account disattivato, l'amministratore ne richiede la riattivazione; il sistema verifica che l'email non sia nel frattempo associata a un altro account attivo, riattiva l'account, gli assegna una nuova password temporanea valida 72 ore e la invia all'utente.
- **A2 – DEC di riferimento.** Al passo 2, se l'utente è indicato come DEC di riferimento di contratti attivi o ha disposto interventi aperti, il sistema lo segnala, affinché il RUP aggiorni il DEC di riferimento dei contratti (UC-95) e gli interventi vengano presi in carico da un altro DEC.
- **A3 – Sblocco anticipato.** Al passo 1, per un account bloccato dopo troppi tentativi di accesso falliti, l'amministratore ne richiede lo sblocco; il sistema sblocca l'account prima che siano trascorsi i 30 minuti (RNF-07) e registra l'operazione.

**Eccezioni**
- **E1 – Ultimo amministratore.** Se l'account è l'unico amministratore attivo, il sistema impedisce la disattivazione.
- **E2 – Errore di salvataggio.** Al passo 4 il sistema mostra un messaggio di errore e lo stato dell'account resta invariato.
- **E3 – Email già in uso.** Nell'A1, se l'email dell'account è associata a un altro account attivo, il sistema non riattiva l'account e lo segnala.

---

# RF-04 – Costruzione iniziale delle zone

## UC-10 – Caricare le fonti dei dati iniziali
**Attore principale:** Amministratore · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04, RF-13

| | |
|---|---|
| **Obiettivo** | Rendere disponibili al sistema le fonti necessarie per proporre le zone: aree cartografate e censimento del verde della cartografia comunale, perimetri dei lotti, dati esportati dal software gestionale interno. |
| **Precondizioni** | L'amministratore è autenticato; i contratti con i relativi lotti sono stati registrati (UC-95) oppure sono disponibili i perimetri dei lotti; sono disponibili i file esportati dal gestionale, se utili (CLAR-06, CLAR-10). |
| **Postcondizioni** | Le fonti sono caricate e validate; il sistema indica quali fonti sono disponibili e con quale completezza. |
| **Use Case inclusi** | Acquisire la cartografia comunale e il censimento; Verificare il formato delle fonti. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede il caricamento delle fonti per la costruzione delle zone. |
| 2 | Sistema | Acquisisce dal servizio cartografico le aree cartografate e gli elementi del censimento del verde pubblicati nella cartografia comunale, insieme alle basi cartografiche aperte (strade, piazze, toponimi). |
| 3 | Sistema | Mostra i perimetri dei lotti già registrati con i contratti. |
| 4 | Amministratore | Carica, se utili, i file esportati dal software gestionale con gli elementi (es. giochi e alberi); il loro storico sarà importato dopo l'approvazione delle zone (UC-44). |
| 5 | Sistema | Verifica il formato e il contenuto minimo di ciascun file. |
| 6 | Sistema | Mostra un riepilogo delle fonti disponibili con numero di aree, numero di elementi per categoria e lotti coperti. |

**Flussi alternativi**
- **A1 – Perimetri dei lotti non registrati.** Al passo 3, se i lotti non sono ancora stati registrati, l'amministratore carica i perimetri dei lotti come file cartografico; il sistema li associa ai contratti appena questi vengono registrati.
- **A2 – Dati del gestionale non utili.** Al passo 4 l'amministratore non carica alcun file del gestionale; il sistema prosegue con le sole fonti cartografiche.

**Eccezioni**
- **E1 – Servizio cartografico non raggiungibile.** Al passo 2 il sistema segnala l'errore e consente di ripetere l'acquisizione in un secondo momento.
- **E2 – File non valido.** Al passo 5, se un file ha un formato non riconosciuto o è privo dei dati minimi, il sistema lo scarta indicandone il motivo; le altre fonti restano caricate.

---

## UC-11 – Generare la proposta di suddivisione in zone
**Attore principale:** Amministratore · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04, RF-06

| | |
|---|---|
| **Obiettivo** | Ottenere una prima suddivisione del verde in zone candidate, ciascuna con perimetro, nome, lotto e composizione. |
| **Precondizioni** | Le fonti sono state caricate (UC-10); sono disponibili almeno le aree cartografate e i perimetri dei lotti. |
| **Postcondizioni** | Esiste un insieme di zone in stato «proposta», non ancora operative, ciascuna appartenente a un solo lotto e consultabile dal DEC; l'operazione è registrata. |
| **Use Case inclusi** | UC-10 Caricare le fonti dei dati iniziali; Individuare le aree cartografate; Raggruppare gli elementi puntuali; Assegnare il lotto; Proporre il nome delle zone; UC-20 Assegnare automaticamente un elemento a una zona. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la generazione della proposta di zone. |
| 2 | Sistema | Trasforma le aree verdi cartografate in zone candidate con il loro perimetro. |
| 3 | Sistema | Raggruppa gli elementi puntuali non compresi in un'area (es. alberate) per prossimità e per appartenenza alla stessa via o piazza, creando ulteriori zone candidate. |
| 4 | Sistema | Assegna ogni zona candidata al lotto in cui ricade; se una zona candidata attraversa il confine tra due lotti, la divide lungo il confine. |
| 5 | Sistema | Propone per ogni zona un nome derivato dal toponimo della via, del parco o della piazza. |
| 6 | Sistema | Assegna alle zone gli elementi del censimento e quelli caricati dal gestionale secondo la regola a priorità (UC-20). |
| 7 | Sistema | Mostra il riepilogo della proposta (numero di zone per lotto, elementi assegnati, zone senza elementi) e la rende consultabile al DEC. |
| 8 | Sistema | Notifica al DEC che la proposta è pronta per la validazione. |

**Flussi alternativi**
- **A1 – Area senza elementi censiti.** Al passo 6, se un'area non contiene elementi censiti, il sistema crea la zona con il solo perimetro e una composizione sintetica, segnalandola come da completare.
- **A2 – Proposta già esistente.** Al passo 1, se esiste una proposta non ancora validata, il sistema chiede se sostituirla; le zone già approvate non vengono modificate.

**Eccezioni**
- **E1 – Fonti insufficienti.** Al passo 2, se mancano le aree cartografate o i perimetri dei lotti, il sistema non genera la proposta e indica le fonti mancanti.
- **E2 – Errore di elaborazione.** Se l'elaborazione si interrompe, il sistema annulla la proposta parziale e mostra un messaggio di errore.

---

## UC-12 – Consultare le zone proposte
**Attore principale:** DEC · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04, RF-05

| | |
|---|---|
| **Obiettivo** | Esaminare la bozza di suddivisione prima di validarla. |
| **Precondizioni** | Il DEC è autenticato; esiste almeno una zona in stato «proposta». |
| **Postcondizioni** | Il DEC ha visualizzato le zone proposte; nessun dato è modificato. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-13 Modificare una zona; UC-18 Approvare una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Accede alle zone in attesa di validazione. |
| 2 | Sistema | Mostra la mappa con i confini dei lotti e le zone proposte, distinte da quelle già approvate, e il relativo elenco. |
| 3 | DEC | Seleziona una zona proposta. |
| 4 | Sistema | Mostra perimetro, nome proposto, lotto, elementi assegnati o composizione sintetica e fonti da cui deriva. |

**Flussi alternativi**
- **A1 – Filtro.** Al passo 2 il DEC filtra per lotto o mostra solo le zone con composizione sintetica o senza elementi; il sistema aggiorna mappa ed elenco.

**Eccezioni**
- **E1 – Nessuna zona da validare.** Al passo 2, se non ci sono zone proposte, il sistema lo comunica.
- **E2 – Cartografia non disponibile.** Se la base cartografica non può essere caricata, il sistema mostra l'elenco delle zone senza mappa e segnala il problema.

---

# RF-05 – Validazione e modifica delle zone

## UC-13 – Modificare una zona
**Attore principale:** DEC · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-26

Use Case generale, specializzato da UC-14, UC-15, UC-16 e UC-17, che ne ereditano precondizioni, postcondizioni ed eccezioni.

| | |
|---|---|
| **Obiettivo** | Correggere la suddivisione in zone affinché rispecchi l'organizzazione reale della manutenzione, nel rispetto dei lotti. |
| **Precondizioni** | Il DEC è autenticato e ha selezionato una zona (proposta o approvata). |
| **Postcondizioni** | La zona risulta modificata e appartiene sempre a un solo lotto; gli elementi coinvolti sono riassegnati; per una zona già approvata lo stato viene ricalcolato; la modifica è registrata con autore, data e valori precedenti. |
| **Use Case inclusi** | Verificare l'appartenenza al lotto; Registrare la modifica della zona; UC-20 Assegnare automaticamente un elemento a una zona (per gli elementi interessati). |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una zona e ne richiede la modifica. |
| 2 | Sistema | Presenta i tipi di modifica possibili: unire, dividere, modificare il perimetro, rinominare e classificare. |
| 3 | DEC | Sceglie il tipo di modifica ed esegue l'operazione (vedi UC-14…UC-17). |
| 4 | Sistema | Verifica che la zona risultante resti all'interno di un solo lotto e mostra gli effetti della modifica (elementi spostati, interventi, controlli e segnalazioni collegati). |
| 5 | DEC | Conferma. |
| 6 | Sistema | Applica la modifica, riassegna gli elementi, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Annullamento.** Ai passi 3–5 il DEC annulla; la zona resta invariata.

**Eccezioni**
- **E1 – Zona fuori dal lotto.** Al passo 4, se la zona risultante supererebbe il confine del proprio lotto, il sistema respinge la modifica, lo segnala e torna al passo 3.
- **E2 – Geometria non valida.** Al passo 4, se il perimetro risultante si sovrappone a un'altra zona o non è chiuso, il sistema lo segnala e torna al passo 3.
- **E3 – Errore di salvataggio.** Al passo 6 il sistema mostra un messaggio di errore e annulla l'intera modifica.

---

## UC-14 – Unire zone
**Attore principale:** DEC · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05

| | |
|---|---|
| **Obiettivo** | Accorpare due o più zone confinanti dello stesso lotto, troppo piccole, in un'unica zona. |
| **Precondizioni** | Quelle di UC-13; sono selezionate almeno due zone confinanti. |
| **Postcondizioni** | Esiste una sola zona con perimetro unito, elementi, storico, controlli e segnalazioni di tutte le zone di origine; le zone di origine sono archiviate e la loro storia resta consultabile. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona due o più zone confinanti e ne richiede l'unione. |
| 2 | Sistema | Verifica che le zone appartengano allo stesso lotto, calcola il perimetro unito e chiede nome e tipologia della nuova zona, proponendo quelli della zona più estesa. |
| 3 | DEC | Conferma o modifica nome e tipologia. |
| 4 | Sistema | Mostra elementi, interventi, controlli e segnalazioni che confluiranno nella nuova zona. |
| 5 | DEC | Conferma l'unione. |
| 6 | Sistema | Crea la zona unita, sposta elementi e collegamenti, archivia le zone di origine e registra l'operazione. |

**Flussi alternativi**
- **A1 – Tipologie diverse.** Al passo 2, se le zone hanno tipologie diverse, il sistema lo segnala e chiede di scegliere la tipologia della zona risultante.

**Eccezioni**
- **E1 – Zone non confinanti.** Al passo 2 il sistema segnala che le zone non sono confinanti e non procede.
- **E2 – Lotti diversi.** Al passo 2, se le zone appartengono a lotti diversi, il sistema impedisce l'unione e lo segnala.

---

## UC-15 – Dividere una zona
**Attore principale:** DEC · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Separare una zona troppo grande in due o più zone. |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Esistono le nuove zone, nello stesso lotto della zona originaria, con i rispettivi perimetri ed elementi; lo storico della zona originaria resta associato a essa (archiviata) e consultabile dalle nuove zone. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una zona e ne richiede la divisione. |
| 2 | Sistema | Permette di tracciare sulla mappa una o più linee di divisione. |
| 3 | DEC | Traccia le linee di divisione. |
| 4 | Sistema | Calcola le nuove zone, assegna a ciascuna gli elementi che vi ricadono (UC-20) e propone un nome per ognuna. |
| 5 | DEC | Verifica e modifica nomi e tipologie, poi conferma. |
| 6 | Sistema | Crea le nuove zone, archivia quella originaria, redistribuisce le segnalazioni aperte in base alla posizione e registra l'operazione. |

**Flussi alternativi**
- **A1 – Interventi aperti sulla zona.** Al passo 4, se sulla zona ci sono interventi non conclusi, il sistema chiede a quale nuova zona associarli.

**Eccezioni**
- **E1 – Linea di divisione non valida.** Al passo 4, se la linea non divide la zona in parti chiuse, il sistema lo segnala e torna al passo 3.

---

## UC-16 – Modificare il perimetro di una zona
**Attore principale:** DEC · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Spostare un confine per far coincidere la zona con l'area effettivamente gestita, senza uscire dal lotto. |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Il perimetro è aggiornato e interno al lotto; gli elementi entrati o usciti dal perimetro sono riassegnati; le zone confinanti interessate sono aggiornate; nessuna area appartiene a due zone. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una zona e ne richiede la modifica del perimetro. |
| 2 | Sistema | Mostra il perimetro con i punti modificabili e il confine del lotto. |
| 3 | DEC | Sposta, aggiunge o rimuove punti del perimetro. |
| 4 | Sistema | Verifica che il perimetro resti nel lotto, individua le eventuali sovrapposizioni con zone vicine e mostra gli elementi che cambierebbero zona. |
| 5 | DEC | Conferma. |
| 6 | Sistema | Salva il nuovo perimetro, riassegna gli elementi (UC-20) e registra l'operazione. |

**Flussi alternativi**
- **A1 – Sovrapposizione con una zona vicina.** Al passo 4, se il nuovo perimetro si sovrappone a una zona vicina, il sistema mostra la parte sovrapposta e propone di toglierla alla zona vicina, riassegnando gli elementi interessati (UC-20); se il DEC accetta, al passo 6 il sistema aggiorna anche il perimetro della zona vicina.

**Eccezioni**
- **E1 – Perimetro fuori dal lotto.** Al passo 4, se il nuovo perimetro supera il confine del lotto, il sistema lo segnala e torna al passo 3.
- **E2 – Sovrapposizione non risolta.** Al passo 5, se il DEC non accetta di ridurre la zona vicina, la modifica non viene salvata, perché nessuna area può appartenere a due zone, e il sistema torna al passo 3.

---

## UC-17 – Rinominare e classificare una zona
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-05, RF-09, RF-22

| | |
|---|---|
| **Obiettivo** | Assegnare alla zona un nome chiaro e la tipologia (es. parco, viale alberato, piazza). |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Nome, tipologia e quartiere della zona sono aggiornati; se la tipologia è cambiata e la zona non è coperta da tempistiche contrattuali, le scadenze attese nel calendario e lo stato della zona sono ricalcolati. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una zona e ne richiede la modifica di nome e classificazione. |
| 2 | Sistema | Mostra nome, tipologia, quartiere e lotto correnti (il lotto non è modificabile da qui). |
| 3 | DEC | Modifica nome, tipologia o quartiere e conferma. |
| 4 | Sistema | Verifica che il nome non sia già usato da un'altra zona. |
| 5 | Sistema | Salva i dati; se la tipologia è cambiata ricalcola le scadenze attese non coperte dal contratto e lo stato della zona; registra l'operazione. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nome già esistente.** Al passo 4 il sistema segnala il conflitto e torna al passo 3.

---

## UC-18 – Approvare una zona
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-04, RF-05, RF-09, RF-22

| | |
|---|---|
| **Obiettivo** | Rendere operativa una zona proposta. |
| **Precondizioni** | Il DEC è autenticato; la zona è in stato «proposta» e ha nome, perimetro, tipologia e lotto. |
| **Postcondizioni** | La zona è operativa: compare nella mappa e nelle aree verdi, il sistema ne calcola lo stato e genera nel calendario le scadenze delle lavorazioni a corpo previste dai contratti del lotto; l'approvazione è registrata. |
| **Use Case inclusi** | Verificare la completezza della zona; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Approvare più zone insieme. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una zona proposta e ne richiede l'approvazione. |
| 2 | Sistema | Verifica che la zona abbia nome, perimetro, tipologia e lotto. |
| 3 | Sistema | Chiede conferma mostrando un riepilogo della zona con i contratti attivi sul lotto. |
| 4 | DEC | Conferma. |
| 5 | Sistema | Rende la zona operativa, ne calcola lo stato (UC-30), genera nel calendario le scadenze previste dai contratti e registra l'approvazione. |

**Flussi alternativi**
- **A1 – Approvazione multipla.** Al passo 1 il DEC seleziona più zone proposte; il sistema esegue i passi 2–5 per ciascuna e mostra quali sono state approvate e quali no.
- **A2 – Composizione sintetica.** Al passo 2, se la zona ha solo una composizione sintetica, il sistema lo segnala ma consente l'approvazione; lo stato potrà risultare grigio finché i dati non vengono completati.
- **A3 – Nessun contratto attivo sul lotto.** Al passo 3, se sul lotto non ci sono contratti attivi, il sistema lo segnala; le scadenze attese vengono generate dalle frequenze configurate per la tipologia (UC-89).

**Eccezioni**
- **E1 – Zona incompleta.** Al passo 2, se mancano nome, perimetro, tipologia o lotto, il sistema indica cosa manca e non approva la zona.

---

# RF-06 – Gestione degli elementi e assegnazione alle zone

## UC-19 – Inserire un elemento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-06

| | |
|---|---|
| **Obiettivo** | Aggiungere un nuovo elemento al patrimonio verde (es. un albero piantato, una nuova fontana). |
| **Precondizioni** | Il DEC è autenticato; esiste almeno una zona operativa. |
| **Postcondizioni** | L'elemento è registrato con i suoi dati e assegnato a una sola zona; la composizione della zona è aggiornata; l'operazione è registrata. |
| **Use Case inclusi** | UC-20 Assegnare automaticamente un elemento a una zona. |
| **Use Case estesi** | UC-22 Correggere l'assegnazione di un elemento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede l'inserimento di un nuovo elemento, a partire dalla mappa o da una zona. |
| 2 | Sistema | Richiede categoria (albero, fontana, aiuola, panchina, gioco…), specie o tipologia, posizione e note. |
| 3 | DEC | Compila i dati e indica la posizione sulla mappa. |
| 4 | Sistema | Verifica i campi obbligatori. |
| 5 | Sistema | Assegna l'elemento a una zona secondo la regola a priorità (UC-20) e mostra la zona assegnata con il criterio utilizzato. |
| 6 | DEC | Conferma l'inserimento. |
| 7 | Sistema | Salva l'elemento, aggiorna la composizione della zona e registra l'operazione. |

**Flussi alternativi**
- **A1 – Assegnazione non condivisa.** Al passo 6 il DEC non condivide la zona proposta e avvia UC-22.
- **A2 – Inserimento dalla scheda di una zona.** Al passo 1, se l'inserimento parte dalla scheda di una zona e la posizione ricade in essa, il sistema propone direttamente quella zona.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 4 il sistema evidenzia i campi mancanti e torna al passo 3.
- **E2 – Posizione fuori dal territorio comunale.** Al passo 5, se la posizione non ricade in nessuna zona né in prossimità di una zona, il sistema lo segnala e chiede di correggere la posizione.

---

## UC-20 – Assegnare automaticamente un elemento a una zona
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-06

| | |
|---|---|
| **Obiettivo** | Ottenere l'assegnazione dell'elemento alla zona corretta secondo la regola a priorità decrescente, senza ambiguità. |
| **Precondizioni** | È disponibile la posizione dell'elemento; esistono zone. È incluso in UC-19, UC-11, UC-13…UC-16. |
| **Postcondizioni** | L'elemento è associato a una sola zona e il sistema conserva il criterio utilizzato. |
| **Use Case inclusi** | Verificare l'appartenenza geometrica; Confrontare via, parco e lotto; Confrontare gli elementi simili vicini; Calcolare la zona con il centro più vicino. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Verifica in quali perimetri di zona ricade la posizione dell'elemento. |
| 2 | Sistema | Se ricade nel perimetro di una sola zona, assegna l'elemento a quella zona (criterio 1). |
| 3 | Sistema | Restituisce zona e criterio allo Use Case chiamante. |

**Flussi alternativi**
- **A1 – Elemento sul confine o entro la tolleranza.** Al passo 2, se l'elemento è sul confine di più zone o entro la tolleranza configurata (inizialmente 2 metri, RF-24), il sistema sceglie la zona con cui condivide il nome della via o del parco oppure il lotto di appartenenza (criterio 2).
- **A2 – Criterio 2 non decisivo.** Se A1 non individua una sola zona, il sistema sceglie la zona che nelle vicinanze contiene più elementi simili per tipologia e specie (criterio 3).
- **A3 – Parità.** Se anche A2 non individua una sola zona, il sistema sceglie la zona con il centro geometrico più vicino (criterio 4).

**Eccezioni**
- **E1 – Nessuna zona vicina.** Al passo 1, se l'elemento non ricade in alcuna zona né entro la tolleranza, il sistema non assegna l'elemento e lo segnala allo Use Case chiamante.

---

## UC-21 – Modificare o rimuovere un elemento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-06, RF-26

| | |
|---|---|
| **Obiettivo** | Aggiornare i dati di un elemento o dismetterlo (es. albero abbattuto, gioco rimosso). |
| **Precondizioni** | Il DEC è autenticato e ha selezionato un elemento. |
| **Postcondizioni** | I dati dell'elemento sono aggiornati oppure l'elemento è dismesso (non più conteggiato nella zona ma presente nello storico); l'operazione è registrata. |
| **Use Case inclusi** | Registrare la modifica dell'elemento. |
| **Use Case estesi** | UC-20 Assegnare automaticamente un elemento a una zona (se cambia la posizione). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona un elemento e ne richiede la modifica. |
| 2 | Sistema | Mostra i dati dell'elemento. |
| 3 | DEC | Modifica i dati e conferma. |
| 4 | Sistema | Verifica i dati; se la posizione è cambiata riesegue l'assegnazione alla zona (UC-20). |
| 5 | Sistema | Salva le modifiche, aggiorna la composizione delle zone interessate e registra l'operazione. |

**Flussi alternativi**
- **A1 – Dismissione.** Al passo 1 il DEC richiede la dismissione dell'elemento e indica motivo e data (es. abbattimento con riferimento all'intervento); il sistema marca l'elemento come dismesso e aggiorna la composizione della zona.

**Eccezioni**
- **E1 – Dati non validi.** Al passo 4 il sistema evidenzia l'errore e torna al passo 3.
- **E2 – Interventi aperti sull'elemento.** Nell'A1, se l'elemento è coinvolto in interventi non conclusi, il sistema lo segnala e chiede conferma.

---

## UC-22 – Correggere l'assegnazione di un elemento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-06, RF-26

| | |
|---|---|
| **Obiettivo** | Spostare manualmente un elemento nella zona corretta quando l'assegnazione automatica non è adeguata. |
| **Precondizioni** | Il DEC è autenticato e ha selezionato un elemento assegnato a una zona. |
| **Postcondizioni** | L'elemento appartiene alla nuova zona; l'assegnazione manuale è registrata con la motivazione e non viene più modificata automaticamente; le composizioni delle due zone sono aggiornate. |
| **Use Case inclusi** | Registrare la modifica dell'elemento. |
| **Use Case estesi** | – (estende UC-19). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di cambiare la zona di appartenenza dell'elemento. |
| 2 | Sistema | Mostra la zona corrente con il criterio usato e l'elenco delle zone vicine. |
| 3 | DEC | Sceglie la nuova zona e inserisce una motivazione. |
| 4 | Sistema | Sposta l'elemento, aggiorna le composizioni delle zone e registra l'operazione. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

## UC-23 – Registrare un'anomalia su un elemento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-06, RF-09

| | |
|---|---|
| **Obiettivo** | Segnalare un problema su un singolo elemento (es. fontana guasta, controllo di stabilità scaduto) affinché concorra allo stato della zona. |
| **Precondizioni** | Il DEC è autenticato e ha selezionato un elemento. |
| **Postcondizioni** | L'anomalia è registrata sull'elemento ed è visibile in mappa e nella scheda zona; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Risolvere un'anomalia; UC-56 Creare un intervento manualmente. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona un elemento e richiede di registrare un'anomalia. |
| 2 | Sistema | Richiede tipo di anomalia, gravità, descrizione ed eventuali fotografie. |
| 3 | DEC | Compila e conferma. |
| 4 | Sistema | Registra l'anomalia, aggiorna lo stato della zona (UC-30) e conferma. |

**Flussi alternativi**
- **A1 – Risoluzione dell'anomalia.** Per un elemento con anomalia aperta il DEC dichiara risolta l'anomalia, indicando l'eventuale intervento che l'ha risolta; il sistema chiude l'anomalia e ricalcola lo stato.
- **A2 – Creazione immediata di un intervento.** Al termine il DEC richiede di creare un intervento; si avvia UC-56 con elemento e anomalia precompilati.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 3, se mancano tipo o gravità, il sistema lo segnala e non registra l'anomalia.

---

# RF-07 – Mappa delle zone

## UC-24 – Visualizzare la mappa delle zone
**Attore principale:** DEC, RUP · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Avere una visione d'insieme dello stato del verde di Trento. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP; esiste almeno una zona operativa. |
| **Postcondizioni** | È visualizzata la mappa con le zone colorate per stato e le eventuali emergenze; nessun dato è modificato. |
| **Use Case inclusi** | Caricare la base cartografica; Rappresentare lo stato delle zone. |
| **Use Case estesi** | UC-25 Filtrare la mappa; UC-26 Visualizzare gli elementi di una zona sulla mappa; UC-27 Visualizzare la scheda sintetica di una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla mappa delle zone. |
| 2 | Sistema | Carica la base cartografica di Trento dal servizio cartografico. |
| 3 | Sistema | Rappresenta ogni zona con il suo nome e con colore, icona e motivo del suo stato (verde, giallo, rosso, grigio). |
| 4 | Sistema | Evidenzia in rosso, con il simbolo di emergenza, gli elementi o le posizioni in emergenza. |
| 5 | Sistema | Mostra la legenda degli stati e dei simboli. |
| 6 | Utente | Sposta e ingrandisce la mappa per esplorarla. |

**Flussi alternativi**
- **A1 – Controllo in corso.** Al passo 3, le zone con un intervento concluso in attesa di controllo mostrano anche l'indicatore di controllo in corso.
- **A2 – Visualizzazione dei lotti.** Al passo 6 l'utente richiede di visualizzare i lotti; il sistema mostra i confini dei 7 lotti con il loro nome.

**Eccezioni**
- **E1 – Cartografia non disponibile.** Al passo 2, se il servizio cartografico non risponde, il sistema mostra un messaggio e propone l'elenco delle zone (UC-28).
- **E2 – Nessuna zona operativa.** Al passo 3 il sistema comunica che non ci sono zone approvate.

---

## UC-25 – Filtrare la mappa
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Restringere la mappa alle zone e agli elementi di interesse. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | La mappa mostra solo zone ed elementi che soddisfano i filtri, compresi gli elementi in emergenza; i filtri attivi sono indicati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-24). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede di filtrare la mappa. |
| 2 | Sistema | Propone i criteri di filtro: stato, lotto, quartiere, tipo di elemento, tipo di lavoro in corso. |
| 3 | Utente | Seleziona uno o più valori. |
| 4 | Sistema | Aggiorna la mappa mostrando solo zone ed elementi corrispondenti, compresi gli elementi in emergenza (RF-07), e indica i filtri attivi. |

**Flussi alternativi**
- **A1 – Rimozione dei filtri.** L'utente rimuove i filtri; il sistema torna a mostrare tutte le zone e tutti gli elementi in emergenza.

**Eccezioni**
- **E1 – Nessun risultato.** Al passo 4, se nessuna zona corrisponde, il sistema mostra un messaggio e propone di modificare i filtri.

---

## UC-26 – Visualizzare gli elementi di una zona sulla mappa
**Attore principale:** DEC, RUP · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Vedere i singoli elementi aumentando il livello di dettaglio. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | Sono visualizzati gli elementi dell'area inquadrata con simboli per categoria. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Visualizzare il dettaglio di un elemento; (estende UC-24). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Ingrandisce la mappa su un'area. |
| 2 | Sistema | Superato il livello di dettaglio previsto, mostra i singoli elementi con simboli e colori diversi per categoria (alberi, fontane, aiuole, giochi…). |
| 3 | Utente | Seleziona un elemento. |
| 4 | Sistema | Mostra categoria, specie, zona di appartenenza, anomalie ed eventuale emergenza. |

**Flussi alternativi**
- **A1 – Zona con composizione sintetica.** Al passo 2, se la zona non ha elementi censiti, il sistema mostra la composizione sintetica nella zona.

**Eccezioni**
- **E1 – Errore di caricamento.** Se gli elementi non possono essere caricati, il sistema mostra solo le zone e un messaggio.

---

## UC-27 – Visualizzare la scheda sintetica di una zona
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-07, RF-08

| | |
|---|---|
| **Obiettivo** | Leggere in sintesi la situazione di una zona direttamente dalla mappa. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | È visualizzata la scheda sintetica della zona. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-29 Consultare la scheda completa di una zona; (estende UC-24). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona una zona sulla mappa. |
| 2 | Sistema | Mostra la scheda sintetica: nome, tipologia, lotto, stato con motivazione breve, composizione, ultimi interventi e controlli, prossime lavorazioni a corpo previste, segnalazioni aperte ed eventuali emergenze. |
| 3 | Utente | Richiede la scheda completa della zona. |
| 4 | Sistema | Avvia UC-29. |

**Flussi alternativi**
- **A1 – Chiusura.** Al passo 3 l'utente chiude la scheda e torna alla mappa.

**Eccezioni**
- **E1 – Dati non disponibili.** Se i dati della zona non possono essere caricati, il sistema mostra un messaggio di errore.

---

# RF-08 – Consultazione delle aree verdi

## UC-28 – Consultare l'elenco delle zone
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-08

| | |
|---|---|
| **Obiettivo** | Trovare le zone ordinandole per gravità, lotto, quartiere o data dell'ultimo intervento. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | È visualizzato l'elenco delle zone nell'ordine scelto. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Ordinare l'elenco; Cercare una zona per nome; UC-29 Consultare la scheda completa di una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede all'elenco delle aree verdi. |
| 2 | Sistema | Mostra l'elenco delle zone con nome, lotto, quartiere, tipologia, stato (colore e icona) e data dell'ultimo intervento, ordinato per gravità. |
| 3 | Utente | Sceglie un diverso ordinamento (lotto, quartiere, data dell'ultimo intervento) o cerca una zona per nome. |
| 4 | Sistema | Aggiorna l'elenco. |
| 5 | Utente | Seleziona una zona; si avvia UC-29. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna zona trovata.** Al passo 4 il sistema mostra un messaggio informativo.
- **E2 – Errore di caricamento.** Il sistema mostra un messaggio e propone di riprovare.

---

## UC-29 – Consultare la scheda completa di una zona
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-08, RF-09, RF-10, RF-25

| | |
|---|---|
| **Obiettivo** | Disporre di tutte le informazioni necessarie per decidere su una zona. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP e ha selezionato una zona. |
| **Postcondizioni** | È visualizzata la scheda completa della zona; nessun dato è modificato. |
| **Use Case inclusi** | UC-33 Consultare i consigli di intervento di una zona. |
| **Use Case estesi** | UC-31 Consultare i fattori dello stato; UC-32 Consultare la storia degli stati; UC-35 Decidere su un consiglio (solo DEC); UC-41 Consultare il dettaglio di un intervento; UC-93 Consultare ditte e contratti. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre la scheda di una zona dall'elenco o dalla mappa. |
| 2 | Sistema | Mostra in apertura stato, gravità e consigli di intervento correnti con la loro motivazione (UC-33). |
| 3 | Sistema | Per il DEC, rende disponibili accanto ai consigli le decisioni possibili: avviare i lavori, rimandarli o dichiararli non necessari. |
| 4 | Sistema | Mostra il lotto e i contratti attivi sulla zona con le lavorazioni a corpo previste e le relative scadenze, la composizione completa con specie e quantità, lo storico degli interventi e dei controlli della zona, le segnalazioni della zona e gli altri elementi presenti. |
| 5 | Utente | Consulta le informazioni di interesse. |

**Flussi alternativi**
- **A1 – RUP.** Al passo 3, per il RUP le decisioni sui consigli non sono disponibili.
- **A2 – Nessun consiglio attivo.** Al passo 2 il sistema indica che per la zona non ci sono interventi consigliati.
- **A3 – Stato grigio.** Al passo 2, se la zona è grigia, il sistema indica quali dati mancano o non sono aggiornati.

**Eccezioni**
- **E1 – Errore di caricamento.** Se la scheda non può essere caricata, il sistema mostra un messaggio di errore.

---

# 4. Descrizione testuale degli Use Case – Parte 2 (RF-09 … RF-15)

---

# RF-09 – Calcolo dello stato delle zone

## UC-30 – Aggiornare lo stato delle zone
**Attore principale:** DEC (beneficiario) · **Attori secondari:** Servizio meteorologico · **RF collegati:** RF-09, RF-22, RF-23

L'aggiornamento è avviato dal sistema con la periodicità configurata o al verificarsi di un evento rilevante (acquisizione di segnalazioni, cambio di stato di un intervento, registrazione di un controllo o di un'anomalia, scadenza di una lavorazione a corpo, approvazione o modifica di una zona); il DEC è l'attore che beneficia del risultato.

| | |
|---|---|
| **Obiettivo** | Avere per ogni zona uno stato aggiornato e coerente con i dati disponibili. |
| **Precondizioni** | Esiste almeno una zona operativa; pesi e soglie sono configurati (RF-24). |
| **Postcondizioni** | Ogni zona interessata ha uno stato (verde, giallo, rosso, grigio) e un punteggio di criticità aggiornati con i fattori che li determinano; ogni cambio di stato è conservato nella storia della zona; i passaggi allo stato rosso sono notificati. |
| **Use Case inclusi** | Acquisire i dati meteorologici; Calcolare il punteggio di criticità; Registrare il cambio di stato. |
| **Use Case estesi** | UC-85 Ricevere una notifica (zona passata al rosso). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Avvia l'aggiornamento allo scadere del periodo configurato o al verificarsi di un evento rilevante. |
| 2 | Sistema | Acquisisce dal servizio meteorologico i dati recenti su Trento (piogge, siccità, nevicate, allerte per vento o temporali). |
| 3 | Sistema | Per ogni zona interessata calcola il tempo trascorso dall'ultimo intervento con controllo positivo rispetto alle tempistiche previste dal contratto per la zona o, in assenza, alla frequenza configurata per la tipologia e il periodo dell'anno. |
| 4 | Sistema | Considera le lavorazioni a corpo scadute e non risultate eseguite, gli esiti negativi dei controlli non ancora risolti, le segnalazioni aperte per numero, gravità e anzianità e le anomalie sugli elementi. |
| 5 | Sistema | Combina i fattori con i pesi configurati in un punteggio di criticità e lo traduce in stato tramite le soglie. |
| 6 | Sistema | Se lo stato è cambiato, lo registra nella storia della zona insieme ai fattori che lo hanno determinato. |
| 7 | Sistema | Aggiorna mappa, elenco delle zone e dashboard; notifica al DEC le zone passate al rosso (UC-85). |

**Flussi alternativi**
- **A1 – Dati insufficienti.** Al passo 5, se i dati della zona sono insufficienti o non aggiornati oltre il limite configurato, il sistema assegna lo stato grigio indicando i dati mancanti; se i dati ci sono ma non sono aggiornati, il DEC può chiedere di usarli comunque (A6).
- **A2 – Controllo in corso.** Al passo 5, se nella zona c'è un intervento concluso in attesa di controllo, il sistema mantiene lo stato precedente con l'indicatore di controllo in corso.
- **A3 – Programmazione prevale.** Al passo 4, le segnalazioni collegate a un intervento programmato o a una lavorazione a corpo prevista entro l'intervallo configurato non concorrono al peggioramento dello stato (RF-15).
- **A4 – Emergenze.** Le emergenze su singoli elementi non modificano lo stato della zona (RF-15); restano evidenziate in mappa.
- **A5 – Aggiornamento richiesto manualmente.** Il DEC richiede il ricalcolo dalla scheda di una zona; il sistema esegue i passi 2–7 per quella zona.
- **A6 – Uso dei dati non aggiornati.** Per una zona grigia perché i dati non sono aggiornati oltre il limite configurato (inizialmente 12 mesi), il DEC chiede di calcolarne comunque lo stato; il sistema esegue i passi 3–7 con gli ultimi dati disponibili e indica che lo stato si basa su dati non aggiornati.

**Eccezioni**
- **E1 – Servizio meteorologico non disponibile.** Al passo 2 il sistema usa gli ultimi dati meteo disponibili, segnala nella motivazione che non sono aggiornati e registra l'anomalia; se i dati superano il limite di aggiornamento, il fattore meteo viene escluso e segnalato.
- **E2 – Errore di calcolo.** Se il calcolo non può essere completato per una zona, il sistema mantiene lo stato precedente, lo segnala come non aggiornato e registra l'errore.

---

## UC-31 – Consultare i fattori dello stato di una zona
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-09

| | |
|---|---|
| **Obiettivo** | Capire perché una zona si trova in un determinato stato. |
| **Precondizioni** | L'utente è autenticato e sta consultando la scheda di una zona (UC-29). |
| **Postcondizioni** | Sono visualizzati punteggio, fattori e soglie che determinano lo stato; nessun dato è modificato. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-29). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Durante la consultazione di una zona chiede perché la zona si trova in quello stato. |
| 2 | Sistema | Mostra il punteggio di criticità, la soglia raggiunta e il contributo di ciascun fattore (tempo dall'ultimo intervento rispetto alle tempistiche del contratto o alla frequenza configurata, lavorazioni a corpo scadute, controlli negativi, segnalazioni, meteo, anomalie) espresso in linguaggio comune. |
| 3 | Sistema | Indica la data dell'ultimo aggiornamento dello stato. |

**Flussi alternativi**
- **A1 – Stato grigio.** Al passo 2 il sistema elenca i dati mancanti o non aggiornati.

**Eccezioni**
- **E1 – Dati non disponibili.** Il sistema mostra un messaggio di errore.

---

## UC-32 – Consultare la storia degli stati di una zona
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-09

| | |
|---|---|
| **Obiettivo** | Vedere come lo stato di una zona è cambiato nel tempo. |
| **Precondizioni** | L'utente sta consultando la scheda di una zona (UC-29). |
| **Postcondizioni** | È visualizzata la sequenza degli stati della zona nel periodo scelto. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare per periodo; (estende UC-29). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Durante la consultazione di una zona chiede la storia dei suoi stati. |
| 2 | Sistema | Mostra in ordine cronologico i cambi di stato con data, stato precedente, nuovo stato e causa principale (es. controllo positivo di un intervento, lavorazione a corpo scaduta, nuove segnalazioni). |
| 3 | Utente | Seleziona un periodo. |
| 4 | Sistema | Aggiorna la visualizzazione per il periodo scelto. |

**Flussi alternativi**
- **A1 – Nessun cambio di stato.** Al passo 2 il sistema indica che lo stato non è mai cambiato dal momento dell'approvazione della zona.

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

# RF-10 – Consigli di intervento

## UC-33 – Consultare i consigli di intervento di una zona
**Attore principale:** DEC, RUP · **Attori secondari:** Servizio meteorologico · **RF collegati:** RF-10

| | |
|---|---|
| **Obiettivo** | Sapere quali lavori il sistema consiglia per una zona, entro quando e con quale gravità. |
| **Precondizioni** | L'utente è autenticato e sta consultando la scheda di una zona (UC-29). |
| **Postcondizioni** | Sono visualizzati i consigli attivi della zona con motivazione; nessuna azione è avviata. |
| **Use Case inclusi** | Generare i consigli della zona. |
| **Use Case estesi** | UC-34 Consultare la motivazione di un consiglio; UC-35 Decidere su un consiglio (solo DEC). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre la scheda di una zona. |
| 2 | Sistema | Recupera i consigli attivi della zona; se non sono aggiornati, li rigenera sulla base di meteo dei mesi precedenti, ultimi interventi e controlli, lavorazioni previste dal contratto, segnalazioni, tipologia e composizione della zona. |
| 3 | Sistema | Mostra per ogni consiglio: lavori da eseguire, data entro cui eseguirli, livello di gravità, collocazione contrattuale (lavorazione a corpo prevista, lavorazione a misura, lavoro non previsto dal contratto) e una motivazione breve in linguaggio comune. |
| 4 | Utente | Seleziona un consiglio per leggerne la motivazione completa (UC-34) o, se DEC, per decidere (UC-35). |

**Flussi alternativi**
- **A1 – Nessun consiglio.** Al passo 3 il sistema comunica che al momento non ci sono interventi consigliati e indica la prossima scadenza attesa dal calendario.
- **A2 – Consiglio rimandato.** Al passo 3, i consigli rimandati sono mostrati separatamente con la data di riesame e la motivazione del rinvio.

**Eccezioni**
- **E1 – Consigli non disponibili.** Al passo 2, se il sistema non riesce a generare i consigli (es. assistenza non disponibile), mostra lo stato della zona e un messaggio che indica che i consigli non sono al momento disponibili; le altre funzioni della scheda restano utilizzabili.

---

## UC-34 – Consultare la motivazione di un consiglio
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-10

| | |
|---|---|
| **Obiettivo** | Capire su quali dati si basa un consiglio, per fidarsi o contraddirlo con cognizione di causa. |
| **Precondizioni** | È visualizzato almeno un consiglio (UC-33). |
| **Postcondizioni** | Sono visualizzati motivazione completa e dati di supporto del consiglio. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-33). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Chiede la motivazione di un consiglio. |
| 2 | Sistema | Mostra la motivazione completa (es. «l'ultimo sfalcio risale a oltre due mesi fa, sono pervenute 3 segnalazioni di erba alta, il periodo è stato molto piovoso»). |
| 3 | Sistema | Mostra i dati di supporto con i collegamenti: ultimi interventi e controlli, segnalazioni considerate, dati meteo del periodo, tempistiche del contratto o frequenza configurata, voce contrattuale di riferimento. |
| 4 | Utente | Apre uno dei dati collegati o torna al consiglio. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Dato di supporto non più disponibile.** Se un dato collegato è stato modificato o archiviato, il sistema lo indica.

---

# RF-11 – Decisione sui consigli

## UC-35 – Decidere su un consiglio
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-11, RF-26

Use Case generale, specializzato da UC-36, UC-37 e UC-38.

| | |
|---|---|
| **Obiettivo** | Registrare una decisione consapevole su una proposta del sistema. |
| **Precondizioni** | Il DEC è autenticato; è visualizzato un consiglio attivo (UC-33). |
| **Postcondizioni** | Il consiglio non è più in attesa di decisione; il sistema conserva proposta e decisione con autore, data e motivazione. |
| **Use Case inclusi** | Registrare proposta e decisione. |
| **Use Case estesi** | UC-39 Valutare l'utilità di un consiglio. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona un consiglio nella scheda della zona. |
| 2 | Sistema | Presenta le decisioni possibili: avviare i lavori, rimandarli o dichiararli non necessari. |
| 3 | DEC | Sceglie la decisione (vedi UC-36, UC-37, UC-38). |
| 4 | Sistema | Registra la proposta originaria e la decisione presa, anche se si discosta dalla proposta. |
| 5 | Sistema | Propone di esprimere un giudizio sull'utilità del consiglio (UC-39). |

**Flussi alternativi**
- **A1 – Annullamento.** Al passo 3 il DEC annulla; il consiglio resta in attesa di decisione.

**Eccezioni**
- **E1 – Consiglio superato.** Al passo 3, se nel frattempo il consiglio è stato aggiornato o è già stata presa una decisione, il sistema lo segnala e mostra il consiglio aggiornato.
- **E2 – Errore di registrazione.** Al passo 4, se la decisione non può essere registrata, il sistema mostra un messaggio di errore e non esegue alcuna azione conseguente.

---

## UC-36 – Avviare i lavori da un consiglio
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-11, RF-16, RF-17

| | |
|---|---|
| **Obiettivo** | Dare seguito a un consiglio nel modo previsto dalla sua collocazione contrattuale. |
| **Precondizioni** | Quelle di UC-35. |
| **Postcondizioni** | Per una lavorazione a misura è creato un intervento «da ordinare»; per un lavoro non previsto dal contratto è creato un intervento «in attesa di decisione del RUP» con la relativa richiesta; per una lavorazione a corpo non viene creato un intervento, ma è registrato un controllo o inviato un sollecito sulla lavorazione prevista. In tutti i casi la decisione «avviato» è registrata e collegata al consiglio. |
| **Use Case inclusi** | UC-55 Creare un intervento (lavorazioni a misura e lavori non previsti dal contratto). |
| **Use Case estesi** | UC-63 Preparare un ordine di lavoro; UC-58 Inoltrare una richiesta di variante o di nuovo affidamento; UC-71 Sollecitare una ditta; UC-73 Registrare un controllo. |

**Flusso principale** (lavorazione a misura prevista dal contratto)

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Decide di avviare i lavori su un consiglio classificato come lavorazione a misura. |
| 2 | Sistema | Crea la bozza dell'intervento con zona, elementi, lavori, scadenza, segnalazioni, contratto e ditta individuati (UC-55). |
| 3 | DEC | Verifica ed eventualmente modifica i dati dell'intervento, poi conferma. |
| 4 | Sistema | Salva l'intervento nello stato «da ordinare», collega le segnalazioni, registra la decisione e chiede se preparare subito l'ordine alla ditta. |
| 5 | DEC | Decide di preparare subito l'ordine; si avvia UC-63. |

**Flussi alternativi**
- **A1 – Lavoro non previsto dal contratto.** Al passo 1, se il consiglio è classificato come lavoro non previsto dal contratto, il sistema crea l'intervento (UC-55) e avvia UC-58 per inoltrare al RUP la richiesta di variante o di nuovo affidamento; l'ordine potrà essere preparato solo dopo l'accoglimento.
- **A2 – Lavorazione a corpo.** Al passo 1, se il consiglio riguarda una lavorazione a corpo già prevista dal contratto (es. sfalcio in ritardo), il sistema non crea un nuovo intervento ma mostra la lavorazione prevista con la sua scadenza; il DEC sceglie se registrare un controllo (UC-73) o sollecitare la ditta (UC-71).
- **A3 – Ordine preparato in seguito.** Al passo 5 il DEC decide di rinviare la preparazione dell'ordine; l'intervento resta «da ordinare» e compare nella dashboard.

**Eccezioni**
- **E1 – Intervento simile già aperto.** Al passo 2, se esiste già un intervento aperto dello stesso tipo sulla zona, il sistema lo segnala e propone di collegare il consiglio a quell'intervento.
- **E2 – Nessun contratto attivo.** Al passo 2, se nessun contratto attivo comprende la lavorazione, il sistema la classifica come non prevista dal contratto e prosegue come in A1.

---

## UC-37 – Rimandare un consiglio
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-11

| | |
|---|---|
| **Obiettivo** | Posticipare un intervento consigliato indicando perché e quando riesaminarlo. |
| **Precondizioni** | Quelle di UC-35. |
| **Postcondizioni** | Il consiglio è «rimandato» con motivazione e data di riesame; alla data di riesame il sistema lo ripropone. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Decide di rimandare un consiglio. |
| 2 | Sistema | Chiede motivazione e data di riesame, proponendo una data coerente con la scadenza consigliata. |
| 3 | DEC | Inserisce motivazione e data e conferma. |
| 4 | Sistema | Registra la decisione e pianifica la riproposizione del consiglio alla data indicata. |

**Flussi alternativi**
- **A1 – Data oltre la scadenza consigliata.** Al passo 3, se la data di riesame supera la scadenza consigliata, il sistema lo segnala e chiede conferma.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 3, se mancano motivazione o data, il sistema non registra la decisione.

---

## UC-38 – Dichiarare non necessario un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-11

| | |
|---|---|
| **Obiettivo** | Scartare un consiglio ritenuto non necessario, lasciandone traccia. |
| **Precondizioni** | Quelle di UC-35. |
| **Postcondizioni** | Il consiglio è «non necessario» con motivazione; non viene più proposto finché i dati della zona non cambiano in modo significativo. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Decide di dichiarare non necessario l'intervento consigliato. |
| 2 | Sistema | Chiede la motivazione (es. lavoro già eseguito fuori sistema, situazione verificata sul posto). |
| 3 | DEC | Inserisce la motivazione e conferma. |
| 4 | Sistema | Registra la decisione e rimuove il consiglio da quelli attivi. |

**Flussi alternativi**
- **A1 – Lavoro già eseguito.** Al passo 2 il DEC indica che il lavoro è già stato eseguito; il sistema propone di registrarlo nello storico con la relativa data.

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

## UC-39 – Valutare l'utilità di un consiglio
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-11, RF-21

| | |
|---|---|
| **Obiettivo** | Esprimere un giudizio sul consiglio ricevuto, per valutare e migliorare nel tempo la qualità dei consigli. |
| **Precondizioni** | Il DEC ha preso una decisione su un consiglio (UC-35). |
| **Postcondizioni** | Il giudizio è registrato ed è utilizzato per l'indicatore di qualità dei consigli. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-35). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Chiede se il consiglio è stato utile (utile / poco utile / non utile) con un commento facoltativo. |
| 2 | DEC | Seleziona il giudizio ed eventualmente scrive un commento. |
| 3 | Sistema | Registra il giudizio associandolo al consiglio. |

**Flussi alternativi**
- **A1 – Giudizio non espresso.** Al passo 2 il DEC salta la valutazione; il consiglio resta valutabile in seguito dallo storico delle decisioni.

**Eccezioni**
- – 

---

# RF-12 – Storico degli interventi

## UC-40 – Ricercare gli interventi nello storico
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-12

| | |
|---|---|
| **Obiettivo** | Trovare gli interventi passati e conoscerne i costi complessivi. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | È visualizzato l'elenco degli interventi che soddisfano i criteri, con i totali di spesa. |
| **Use Case inclusi** | Calcolare i totali di spesa. |
| **Use Case estesi** | UC-41 Consultare il dettaglio di un intervento; UC-42 Esportare lo storico. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede allo storico degli interventi. |
| 2 | Sistema | Mostra gli interventi più recenti e i criteri di ricerca: zona, lotto, ditta, contratto, periodo, tipologia di lavoro, stato. |
| 3 | Utente | Imposta uno o più filtri e avvia la ricerca. |
| 4 | Sistema | Mostra gli interventi corrispondenti con zona, lotto, tipo, contratto e modalità (a corpo, a misura, non previsto), ditta, date, costo preventivato e finale quando applicabile, stato. |
| 5 | Sistema | Mostra i totali di spesa (preventivata e finale) dei risultati. |

**Flussi alternativi**
- **A1 – Ricerca testuale.** Al passo 3 l'utente cerca per parola chiave nelle note e descrizioni; il sistema combina il testo con gli altri filtri.

**Eccezioni**
- **E1 – Nessun risultato.** Al passo 4 il sistema mostra un messaggio e propone di modificare i filtri.
- **E2 – Errore di ricerca.** Il sistema mostra un messaggio di errore.

---

## UC-41 – Consultare il dettaglio di un intervento
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-12, RF-19

| | |
|---|---|
| **Obiettivo** | Vedere tutte le informazioni di un intervento. |
| **Precondizioni** | L'utente ha selezionato un intervento (dallo storico, dalla dashboard, dalla scheda zona o da una notifica). |
| **Postcondizioni** | È visualizzata la scheda dell'intervento. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-68 Consultare la corrispondenza di un intervento; UC-43 Allegare documenti e fotografie (solo DEC). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona un intervento. |
| 2 | Sistema | Mostra zona ed elementi coinvolti, tipo di lavoro, contratto e modalità, ditta, date di inizio e fine, scadenza, costo preventivato e finale quando applicabile, stato di avanzamento e relativa cronologia. |
| 3 | Sistema | Mostra i controlli eseguiti con il loro esito, i solleciti e le penali, fotografie prima e dopo, documenti allegati, note, segnalazioni e consiglio collegati, DEC che ha disposto il lavoro ed eventuale decisione del RUP. |
| 4 | Utente | Apre un documento, una fotografia o la corrispondenza. |

**Flussi alternativi**
- **A1 – Intervento importato.** Al passo 2, per gli interventi importati dallo storico (RF-13) il sistema indica l'origine dei dati e i campi non disponibili.

**Eccezioni**
- **E1 – Allegato non disponibile.** Al passo 4, se un allegato non può essere aperto, il sistema lo segnala.

---

## UC-42 – Esportare lo storico
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-12

| | |
|---|---|
| **Obiettivo** | Ottenere i risultati di una ricerca in forma tabellare o come documento, per esempio per un riepilogo destinato al RUP o per la rendicontazione dei contratti. |
| **Precondizioni** | È visualizzato l'elenco dei risultati di una ricerca (UC-40). |
| **Postcondizioni** | L'utente dispone di un file con gli interventi selezionati e i totali; l'esportazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-40). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede l'esportazione dei risultati. |
| 2 | Sistema | Chiede la forma di esportazione: tabella oppure documento di riepilogo. |
| 3 | Utente | Sceglie la forma e conferma. |
| 4 | Sistema | Genera il file con gli interventi filtrati, i filtri applicati e i totali di spesa, e lo rende disponibile all'utente. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessun intervento da esportare.** Al passo 1, se l'elenco è vuoto, il sistema non genera il file e lo segnala.
- **E2 – Errore di generazione.** Al passo 4 il sistema mostra un messaggio di errore.

---

## UC-43 – Allegare documenti e fotografie a un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-12, RF-20

| | |
|---|---|
| **Obiettivo** | Completare la documentazione di un intervento (preventivi, fatture, fotografie prima e dopo). |
| **Precondizioni** | Il DEC è autenticato ed è visualizzato il dettaglio di un intervento (UC-41). |
| **Postcondizioni** | I file sono associati all'intervento con tipo, data e autore del caricamento. |
| **Use Case inclusi** | Verificare il tipo di file. |
| **Use Case estesi** | Aggiornare il costo finale. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di allegare un documento o una fotografia all'intervento. |
| 2 | Sistema | Chiede il tipo di allegato (preventivo, fattura, foto prima, foto dopo, altro documento) e il file. |
| 3 | DEC | Seleziona tipo e file e conferma. |
| 4 | Sistema | Verifica che il file sia in formato PDF e non superi i 10 MB (CLAR-12), lo associa all'intervento e registra l'operazione. |

**Flussi alternativi**
- **A1 – Fattura con costo finale.** Al passo 3, se l'allegato è una fattura, il sistema propone di aggiornare il costo finale dell'intervento.

**Eccezioni**
- **E1 – File non accettato.** Al passo 4, se il file non è in formato PDF o supera i 10 MB, il sistema lo rifiuta indicandone il motivo.

---

# RF-13 – Importazione dei dati storici

## UC-44 – Importare i dati storici
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-13, RF-12

| | |
|---|---|
| **Obiettivo** | Portare nel sistema i lavori e i controlli già registrati nel gestionale del Comune, se utili, associati a zone ed elementi. |
| **Precondizioni** | L'amministratore è autenticato; le zone sono state approvate (almeno in parte); è disponibile il file esportato dal software gestionale con lo storico di controlli e interventi (es. giochi e alberi) ed è stato valutato utile alla gestione delle zone (CLAR-06, CLAR-10). |
| **Postcondizioni** | I lavori e i controlli importati sono presenti nello storico e associati alle zone e, quando possibile, agli elementi; i record non associabili sono in attesa di correzione; lo stato delle zone è ricalcolato; l'importazione è registrata. |
| **Use Case inclusi** | Verificare il formato del file; Normalizzare i record; Associare i record a zone ed elementi; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | UC-45 Correggere i record non associati. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede l'importazione dei dati storici e fornisce il file esportato dal gestionale. |
| 2 | Sistema | Verifica il formato e mostra la corrispondenza proposta tra le colonne del file esportato e i campi dello storico (interventi e controlli). |
| 3 | Amministratore | Conferma o corregge la corrispondenza dei campi. |
| 4 | Sistema | Normalizza i record (date, importi, tipologie di lavoro, nomi delle ditte). |
| 5 | Sistema | Propone per ogni record la zona e, quando possibile, l'elemento, sulla base della posizione dell'elemento cartografico o delle indicazioni testuali di luogo. |
| 6 | Sistema | Mostra il riepilogo: record associati, record con associazione incerta, record non associati o non validi. |
| 7 | Amministratore | Conferma il consolidamento dei record associati. |
| 8 | Sistema | Inserisce i lavori nello storico, ricalcola lo stato delle zone interessate (UC-30) e registra l'importazione. |

**Flussi alternativi**
- **A1 – Record da correggere.** Al passo 6, se ci sono record incerti o non associati, l'amministratore avvia UC-45 prima di consolidare.
- **A2 – Record duplicati.** Al passo 4, se un lavoro risulta già presente nello storico, il sistema lo segnala come duplicato e non lo importa salvo conferma.

**Eccezioni**
- **E1 – File non leggibile.** Al passo 2 il sistema rifiuta il file indicando il motivo.
- **E2 – Errore durante il consolidamento.** Al passo 8 il sistema annulla l'intera importazione e mostra un messaggio di errore; lo storico resta invariato.

---

## UC-45 – Correggere i record non associati
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-13

| | |
|---|---|
| **Obiettivo** | Associare a una zona o normalizzare i record che il sistema non è riuscito a trattare automaticamente. |
| **Precondizioni** | È in corso un'importazione con record incerti o non associati (UC-44). |
| **Postcondizioni** | Ogni record corretto è pronto per il consolidamento; i record scartati sono esclusi con motivazione. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-44). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Apre l'elenco dei record da correggere. |
| 2 | Sistema | Mostra per ciascun record il testo originale, l'eventuale zona proposta e il problema riscontrato. |
| 3 | Amministratore | Sceglie la zona corretta e/o corregge i campi non validi. |
| 4 | Sistema | Valida il record e lo segna come pronto. |
| 5 | Amministratore | Ripete i passi 3–4 e torna a UC-44 per il consolidamento. |

**Flussi alternativi**
- **A1 – Record scartato.** Al passo 3 l'amministratore scarta il record indicandone il motivo.
- **A2 – Correzione multipla.** Al passo 3 l'amministratore applica la stessa zona a tutti i record con la stessa descrizione di luogo.

**Eccezioni**
- **E1 – Dati ancora non validi.** Al passo 4 il sistema segnala i campi ancora non validi.

---

# RF-14 – Acquisizione delle segnalazioni

## UC-46 – Acquisire le segnalazioni
**Attore principale:** DEC (beneficiario) · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-14, RF-15

L'acquisizione è avviata dal sistema ogni 2 giorni, come confermato dal Comune (CLAR-04); il periodo resta configurabile fino a un massimo di 7 giorni. Il DEC è l'attore che ne beneficia.

| | |
|---|---|
| **Obiettivo** | Disporre delle segnalazioni sul verde provenienti dal portale del Comune, senza inserirle a mano. |
| **Precondizioni** | Il collegamento con il portale delle segnalazioni è configurato. |
| **Postcondizioni** | Le nuove segnalazioni sul verde sono presenti in stato «nuova», associate alla zona, classificate e raggruppate; le emergenze sono state notificate; lo stato delle zone è aggiornato; l'acquisizione è registrata. |
| **Use Case inclusi** | Filtrare le segnalazioni sul verde; Associare la segnalazione alla zona; Classificare tipologia e urgenza; Riconoscere i duplicati; Applicare la regola «la programmazione prevale»; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Notificare un'emergenza (UC-85). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Allo scadere del periodo configurato richiede al portale le segnalazioni pervenute dall'ultima acquisizione. |
| 2 | Portale segnalazioni | Restituisce le segnalazioni. |
| 3 | Sistema | Seleziona quelle relative al verde e ne conserva solo i dati necessari (testo, fotografia, posizione, data) (RNF-09). |
| 4 | Sistema | Associa ogni segnalazione alla zona in base alla posizione e, se possibile, all'elemento interessato. |
| 5 | Sistema | Stima tipologia e urgenza e raggruppa le segnalazioni che riguardano lo stesso problema. |
| 6 | Sistema | Collega a un intervento già programmato o a una lavorazione a corpo prevista entro l'intervallo configurato le segnalazioni sullo stesso problema («la programmazione prevale»). |
| 7 | Sistema | Aggiorna lo stato delle zone interessate (UC-30). |
| 8 | Sistema | Registra l'acquisizione con il numero di segnalazioni acquisite e notifica al DEC le nuove segnalazioni. |

**Flussi alternativi**
- **A1 – Emergenza.** Al passo 5, se una segnalazione è classificata come emergenza, il sistema notifica subito il DEC con priorità alta e contrassegna in emergenza l'elemento interessato o la posizione segnalata, senza modificare lo stato della zona (RF-15); il DEC la gestisce con UC-54.
- **A2 – Nessuna nuova segnalazione.** Al passo 2, se non ci sono nuove segnalazioni, il sistema registra l'acquisizione e termina.
- **A3 – Posizione esterna alle zone.** Al passo 4, se la posizione non ricade in alcuna zona, la segnalazione resta «nuova» senza zona e viene evidenziata al DEC per l'associazione manuale (UC-50).

**Eccezioni**
- **E1 – Portale non raggiungibile.** Al passo 2 il sistema registra l'errore, ritenta secondo la configurazione e, se l'errore persiste, avvisa il DEC e l'amministratore; l'acquisizione successiva recupera tutte le segnalazioni non ancora acquisite.
- **E2 – Segnalazione non leggibile.** Al passo 3, se una segnalazione è incompleta o non interpretabile, il sistema la acquisisce come «da classificare» e la segnala al DEC.

---

## UC-47 – Richiedere un'acquisizione immediata
**Attore principale:** DEC · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-14

| | |
|---|---|
| **Obiettivo** | Aggiornare le segnalazioni fuori dal ciclo periodico (es. dopo un temporale). |
| **Precondizioni** | Il DEC è autenticato; non è in corso un'altra acquisizione. |
| **Postcondizioni** | Quelle di UC-46; il ciclo periodico riparte dalla data di questa acquisizione. |
| **Use Case inclusi** | UC-46 Acquisire le segnalazioni. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede un'acquisizione immediata delle segnalazioni. |
| 2 | Sistema | Mostra la data dell'ultima acquisizione e chiede conferma. |
| 3 | DEC | Conferma. |
| 4 | Sistema | Esegue UC-46 e mostra al termine il numero di nuove segnalazioni, evidenziando le eventuali emergenze. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Acquisizione già in corso.** Al passo 2 il sistema informa che è già in corso un'acquisizione e mostra l'avanzamento.
- **E2 – Portale non raggiungibile.** Come UC-46 E1; il sistema informa il DEC dell'esito negativo.

---

# RF-15 – Gestione e classificazione delle segnalazioni

## UC-48 – Consultare le segnalazioni
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-15

| | |
|---|---|
| **Obiettivo** | Sapere quali problemi segnalano i cittadini, dove e con quale urgenza. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | È visualizzato l'elenco delle segnalazioni richieste. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare le segnalazioni; Visualizzare il dettaglio di una segnalazione; UC-49 … UC-53 (solo DEC). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede all'elenco delle segnalazioni. |
| 2 | Sistema | Mostra l'elenco delle segnalazioni con data, zona, tipologia stimata, urgenza, stato (nuova, presa in carico, collegata a un intervento, chiusa) e indicazione dei gruppi di duplicati; le emergenze sono in evidenza. |
| 3 | Utente | Filtra per zona, stato, tipologia, urgenza o periodo. |
| 4 | Sistema | Aggiorna l'elenco. |
| 5 | Utente | Seleziona una segnalazione. |
| 6 | Sistema | Mostra testo, fotografia, posizione sulla mappa, data, classificazione, segnalazioni dello stesso gruppo ed eventuali interventi collegati. |

**Flussi alternativi**
- **A1 – RUP.** Al passo 6, per il RUP le operazioni di gestione delle segnalazioni non sono disponibili.
- **A2 – Nessun dato del segnalante.** Al passo 6 il sistema non mostra dati del segnalante, perché non vengono acquisiti (RF-14, RNF-09); per contattarlo il DEC utilizza il portale delle segnalazioni del Comune.

**Eccezioni**
- **E1 – Nessuna segnalazione.** Al passo 4 il sistema mostra un messaggio informativo.

---

## UC-49 – Prendere in carico una segnalazione
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15, RF-21

| | |
|---|---|
| **Obiettivo** | Indicare che una segnalazione è in gestione. |
| **Precondizioni** | Il DEC è autenticato ed è visualizzata una segnalazione in stato «nuova». |
| **Postcondizioni** | La segnalazione è «presa in carico» con data e autore; la data concorre al calcolo del tempo di risposta. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-52 Collegare una segnalazione a un intervento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Prende in carico la segnalazione. |
| 2 | Sistema | Aggiorna lo stato, registra data e autore e lo applica all'intero gruppo di duplicati, se presente. |
| 3 | Sistema | Propone di collegare la segnalazione a un intervento esistente o di crearne uno nuovo. |

**Flussi alternativi**
- **A1 – Presa in carico multipla.** Al passo 1 il DEC seleziona più segnalazioni; il sistema le prende in carico tutte.

**Eccezioni**
- **E1 – Segnalazione già presa in carico.** Il sistema lo segnala indicando da chi e quando.

---

## UC-50 – Correggere la classificazione di una segnalazione
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15, RF-09

| | |
|---|---|
| **Obiettivo** | Correggere zona, elemento, tipologia o urgenza stimate dal sistema. |
| **Precondizioni** | Il DEC è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La classificazione è aggiornata e registrata insieme a quella proposta dal sistema; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di modificare la classificazione della segnalazione. |
| 2 | Sistema | Mostra zona, elemento, tipologia e urgenza correnti. |
| 3 | DEC | Modifica i valori e conferma. |
| 4 | Sistema | Salva la classificazione, conserva la proposta originaria, ricalcola lo stato delle zone interessate e registra l'operazione. |

**Flussi alternativi**
- **A1 – Classificata come emergenza.** Al passo 3, se il DEC imposta l'urgenza a «emergenza», il sistema contrassegna l'elemento o la posizione come in emergenza e propone UC-54.
- **A2 – Segnalazione non pertinente.** Al passo 3 il DEC indica che la segnalazione non riguarda il verde; il sistema propone di chiuderla (UC-53).

**Eccezioni**
- **E1 – Zona non valida.** Al passo 4, se la posizione non è compatibile con la zona scelta, il sistema chiede conferma.

---

## UC-51 – Gestire un gruppo di segnalazioni duplicate
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15

| | |
|---|---|
| **Obiettivo** | Evitare di gestire più volte lo stesso problema segnalato da più cittadini. |
| **Precondizioni** | Il DEC è autenticato; esistono segnalazioni raggruppate dal sistema o simili tra loro. |
| **Postcondizioni** | Il gruppo è confermato o modificato; le segnalazioni dello stesso gruppo condividono stato e interventi collegati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Apre un gruppo proposto dal sistema. |
| 2 | Sistema | Mostra le segnalazioni del gruppo con testo, foto e posizione sulla mappa e il motivo del raggruppamento. |
| 3 | DEC | Conferma il gruppo. |
| 4 | Sistema | Registra il gruppo; da questo momento stato e collegamenti sono condivisi dalle segnalazioni del gruppo. |

**Flussi alternativi**
- **A1 – Separazione.** Al passo 3 il DEC esclude una o più segnalazioni dal gruppo; il sistema le rende indipendenti.
- **A2 – Unione manuale.** Il DEC seleziona più segnalazioni non raggruppate e le dichiara riferite allo stesso problema; il sistema crea il gruppo.

**Eccezioni**
- **E1 – Stati incompatibili.** Al passo 4, se le segnalazioni sono collegate a interventi diversi, il sistema chiede quale intervento mantenere.

---

## UC-52 – Collegare una segnalazione a un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15, RF-16, RF-21

| | |
|---|---|
| **Obiettivo** | Associare la segnalazione al lavoro o alla lavorazione a corpo che la risolve. |
| **Precondizioni** | Il DEC è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La segnalazione (o il suo gruppo) è «collegata a un intervento», anche quando il lavoro è una lavorazione a corpo; al controllo positivo del lavoro potrà essere chiusa. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-56 Creare un intervento manualmente. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di collegare la segnalazione a un lavoro. |
| 2 | Sistema | Mostra gli interventi aperti o programmati e le lavorazioni a corpo previste sulla stessa zona, a partire da quelli dello stesso tipo. |
| 3 | DEC | Seleziona l'intervento o la lavorazione a corpo e conferma. |
| 4 | Sistema | Collega la segnalazione, aggiorna lo stato e registra l'operazione. |

**Flussi alternativi**
- **A1 – Nessun intervento adatto.** Al passo 2 il DEC decide di creare un nuovo intervento; si avvia UC-56 con la segnalazione precompilata.

**Eccezioni**
- **E1 – Intervento non più aperto.** Al passo 4, se l'intervento è stato chiuso nel frattempo, il sistema lo segnala.

---

## UC-53 – Chiudere una segnalazione
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15, RF-21

| | |
|---|---|
| **Obiettivo** | Concludere la gestione di una segnalazione. |
| **Precondizioni** | Il DEC è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La segnalazione (o il gruppo) è «chiusa» con motivazione e data; la data concorre al tempo di risposta; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede la chiusura della segnalazione. |
| 2 | Sistema | Chiede la motivazione: risolta da intervento, non pertinente, già risolta, duplicata. |
| 3 | DEC | Sceglie la motivazione ed eventualmente aggiunge una nota. |
| 4 | Sistema | Chiude la segnalazione, ricalcola lo stato della zona e registra l'operazione. |

**Flussi alternativi**
- **A1 – Chiusura automatica.** Quando un intervento o una lavorazione a corpo collegati ricevono un controllo con esito positivo (UC-74, UC-75), il sistema propone la chiusura delle segnalazioni collegate con motivazione «risolta da intervento».

**Eccezioni**
- **E1 – Intervento collegato non concluso.** Al passo 3, se si sceglie «risolta da intervento» ma l'intervento non ha ancora un controllo positivo, il sistema lo segnala e chiede conferma.

---

## UC-54 – Gestire un'emergenza
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-15, RF-07, RF-23

| | |
|---|---|
| **Obiettivo** | Valutare rapidamente un'emergenza segnalata (es. albero pericolante, ramo caduto) e decidere come intervenire. |
| **Precondizioni** | Il DEC è autenticato; esiste una segnalazione classificata come emergenza, notificata con priorità alta. |
| **Postcondizioni** | L'emergenza è presa in carico e gestita con un intervento urgente oppure chiusa con motivazione; l'evidenza in mappa è rimossa alla chiusura; ogni decisione è registrata. Lo stato della zona non viene modificato automaticamente dall'emergenza. |
| **Use Case inclusi** | UC-49 Prendere in carico una segnalazione. |
| **Use Case estesi** | UC-57 Creare un intervento urgente da un'emergenza; Chiudere l'emergenza. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Consulta l'emergenza, a partire dalla notifica ricevuta o dalla mappa. |
| 2 | Sistema | Mostra la segnalazione con testo, foto, posizione, elemento interessato, eventuali segnalazioni dello stesso gruppo e interventi già aperti sull'elemento. |
| 3 | DEC | Prende in carico l'emergenza (UC-49). |
| 4 | Sistema | Registra la presa in carico e la indica sulla mappa. |
| 5 | DEC | Decide di intervenire e avvia UC-57. |
| 6 | Sistema | Collega l'intervento urgente all'emergenza e mantiene l'evidenza in mappa fino alla chiusura dell'intervento. |

**Flussi alternativi**
- **A1 – Emergenza non confermata.** Al passo 5 il DEC, dopo una verifica, ritiene che non si tratti di un'emergenza: chiude l'emergenza indicando il motivo oppure la riclassifica come segnalazione ordinaria (UC-50); il sistema rimuove l'evidenza in mappa.
- **A2 – Intervento già in corso.** Al passo 2, se esiste già un intervento aperto sull'elemento, il DEC collega l'emergenza a quell'intervento (UC-52).

**Eccezioni**
- **E1 – Emergenza già gestita.** Al passo 3, se l'emergenza è già stata presa in carico da un altro DEC, il sistema lo segnala indicando chi la sta gestendo.

---

# 4. Descrizione testuale degli Use Case – Parte 3 (RF-16 … RF-20)

Stati di un intervento (RF-19): da ordinare · in attesa di decisione del RUP (solo lavori non previsti dal contratto) · ordine inviato · accettato dalla ditta · in corso · concluso in attesa di controllo · chiuso · annullato (solo prima dell'invio dell'ordine). Un intervento o una lavorazione a corpo che supera la scadenza senza risultare eseguito è inoltre contrassegnato come «in ritardo».

---

# RF-16 – Creazione di un intervento

## UC-55 – Creare un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-16, RF-25, RF-26

Use Case generale, specializzato da UC-56 e UC-57 e incluso in UC-36. Le lavorazioni a corpo non richiedono la creazione di un intervento, perché sono generate automaticamente come scadenze dei contratti (RF-22).

| | |
|---|---|
| **Obiettivo** | Registrare un nuovo lavoro su una zona o su specifici elementi, sapendo con quale contratto e quale ditta può essere eseguito. |
| **Precondizioni** | Il DEC è autenticato; la zona è operativa. |
| **Postcondizioni** | L'intervento esiste con zona, eventuali elementi, tipo di lavoro, scadenza, contratto e ditta (se individuati), classificazione (lavorazione a misura o lavoro non previsto dal contratto) e DEC che lo ha disposto; si trova nello stato «da ordinare» o, se non previsto dal contratto, è pronto per la richiesta al RUP; compare nella dashboard e nel calendario; l'operazione è registrata. |
| **Use Case inclusi** | Individuare il contratto e la ditta; Verificare interventi sovrapposti. |
| **Use Case estesi** | UC-58 Inoltrare una richiesta di variante o di nuovo affidamento; UC-63 Preparare un ordine di lavoro; UC-82 Pianificare un intervento nel calendario. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Avvia la creazione di un intervento (da consiglio, manualmente o da emergenza). |
| 2 | Sistema | Richiede zona, elementi coinvolti, tipo di lavoro, descrizione, scadenza prevista, segnalazioni collegate e costo stimato. |
| 3 | DEC | Compila o verifica i dati e conferma. |
| 4 | Sistema | In base al lotto della zona e al tipo di lavoro individua il contratto attivo che comprende la lavorazione e la relativa ditta, e classifica l'intervento come lavorazione a misura prevista dal contratto. |
| 5 | Sistema | Verifica i campi obbligatori e la presenza di interventi sovrapposti sulla stessa zona e nello stesso periodo. |
| 6 | Sistema | Salva l'intervento nello stato «da ordinare», collega le segnalazioni, aggiorna calendario e dashboard e registra l'operazione. |
| 7 | Sistema | Chiede se preparare subito l'ordine alla ditta (UC-63). |

**Flussi alternativi**
- **A1 – Lavoro non previsto dal contratto.** Al passo 4, se nessun contratto attivo comprende la lavorazione, il sistema classifica l'intervento come non previsto dal contratto; al passo 7 propone di inoltrare la richiesta al RUP (UC-58) anziché preparare l'ordine.
- **A2 – Più contratti possibili.** Al passo 4, se più contratti attivi comprendono la lavorazione (es. contratto di lotto e appalto per potature specializzate), il sistema li mostra e il DEC sceglie il contratto.
- **A3 – Correzione della classificazione.** Al passo 4 il DEC corregge la classificazione proposta (es. la lavorazione supera le quantità previste dal contratto) indicandone il motivo.
- **A4 – Sovrapposizione rilevata.** Al passo 5, se esiste un intervento o una lavorazione a corpo sovrapposti, il sistema li mostra; il DEC può confermare comunque, modificare il periodo o collegare le segnalazioni al lavoro esistente.

**Eccezioni**
- **E1 – Dati obbligatori mancanti.** Al passo 5 il sistema evidenzia i campi da completare e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 6 il sistema mostra un messaggio di errore e non crea l'intervento.

---

## UC-56 – Creare un intervento manualmente
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-16

| | |
|---|---|
| **Obiettivo** | Disporre un lavoro non proposto dal sistema (es. segnalazione telefonica, esito di un controllo, anomalia rilevata, decisione del DEC). |
| **Precondizioni** | Quelle di UC-55. |
| **Postcondizioni** | Quelle di UC-55; l'intervento è contrassegnato come creato manualmente (non da consiglio). |
| **Use Case inclusi** | Quelli di UC-55. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede la creazione di un nuovo intervento, a partire da una zona, una segnalazione, un'anomalia o un controllo. |
| 2 | Sistema | Precompila i dati disponibili dal punto di partenza (zona, elemento, segnalazione, anomalia, controllo). |
| 3 | DEC | Indica tipo di lavoro, descrizione, scadenza ed eventuale origine (es. segnalazione telefonica) e conferma. |
| 4 | Sistema | Prosegue come UC-55 dal passo 4. |

**Flussi alternativi**
- **A1 – Consiglio già presente.** Al passo 2, se per la zona esiste un consiglio attivo dello stesso tipo, il sistema lo segnala e propone di avviare i lavori da quel consiglio (UC-36).
- **A2 – Lavorazione a corpo.** Al passo 3, se il tipo di lavoro è una lavorazione a corpo già prevista dal contratto per la zona, il sistema lo segnala e propone di sollecitare la ditta (UC-71) invece di creare un intervento.

**Eccezioni**
- Quelle di UC-55.

---

## UC-57 – Creare un intervento urgente da un'emergenza
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-16, RF-15

| | |
|---|---|
| **Obiettivo** | Intervenire tempestivamente su un'emergenza. |
| **Precondizioni** | Quelle di UC-55; è in gestione un'emergenza (UC-54). |
| **Postcondizioni** | Quelle di UC-55; l'intervento è contrassegnato come urgente, collegato all'emergenza e conteggiato tra gli interventi urgenti negli indicatori. |
| **Use Case inclusi** | Quelli di UC-55. |
| **Use Case estesi** | – (estende UC-54). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Durante la gestione dell'emergenza decide di creare un intervento urgente. |
| 2 | Sistema | Precompila zona, elemento, posizione, descrizione e fotografie dalla segnalazione, propone il tipo di lavoro e una scadenza ravvicinata. |
| 3 | DEC | Verifica e conferma. |
| 4 | Sistema | Prosegue come UC-55 dal passo 4, contrassegnando l'intervento come urgente, e propone subito la preparazione dell'ordine alla ditta (UC-63). |

**Flussi alternativi**
- **A1 – Emergenza non coperta dal contratto.** Al passo 4, se la lavorazione non è prevista da alcun contratto attivo, il sistema propone l'inoltro immediato della richiesta al RUP (UC-58) con priorità alta.

**Eccezioni**
- Quelle di UC-55.

---

# RF-17 – Lavori non previsti dal contratto

Le procedure di affidamento previste dal Codice dei contratti pubblici si svolgono al di fuori del sistema; Treento registra la richiesta del DEC, la decisione del RUP e il contratto con cui il lavoro viene infine affidato (CLAR-01). I lavori previsti dal contratto non richiedono alcun passaggio di approvazione.

## UC-58 – Inoltrare una richiesta di variante o di nuovo affidamento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-17, RF-23

| | |
|---|---|
| **Obiettivo** | Sottoporre al RUP un lavoro non previsto dal contratto, affinché decida se procedere con una variante o con un nuovo affidamento. |
| **Precondizioni** | Il DEC è autenticato; esiste un intervento classificato come non previsto dal contratto (UC-55). |
| **Postcondizioni** | La richiesta è registrata e collegata all'intervento; l'intervento è «in attesa di decisione del RUP» e non può essere ordinato; il RUP ha ricevuto una notifica; l'operazione è registrata. |
| **Use Case inclusi** | Allegare documenti alla richiesta. |
| **Use Case estesi** | – (estende UC-55). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di inoltrare al RUP una richiesta per l'intervento. |
| 2 | Sistema | Richiede tipo di richiesta (variante del contratto esistente o nuovo affidamento), descrizione del lavoro, motivazione, stima dei costi e documenti, precompilando i dati dell'intervento e il contratto del lotto. |
| 3 | DEC | Completa i dati, allega gli eventuali documenti (es. foto, stima) e conferma. |
| 4 | Sistema | Verifica i campi obbligatori. |
| 5 | Sistema | Registra la richiesta, porta l'intervento nello stato «in attesa di decisione del RUP», notifica il RUP (UC-85) e registra l'operazione. |

**Flussi alternativi**
- **A1 – Nuova richiesta dopo un rifiuto.** Se una richiesta precedente è stata respinta (UC-61), il DEC la modifica e la inoltra di nuovo; il sistema conserva la cronologia delle richieste e delle decisioni.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 4 il sistema evidenzia i campi da completare e torna al passo 3.
- **E2 – Nessun RUP attivo.** Al passo 5, se non esiste un account RUP attivo, il sistema registra la richiesta, lo segnala al DEC e avvisa l'amministratore.

---

## UC-59 – Consultare le richieste in attesa di decisione
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-17

| | |
|---|---|
| **Obiettivo** | Sapere su quali richieste di variante o di nuovo affidamento deve decidere. |
| **Precondizioni** | Il RUP è autenticato. |
| **Postcondizioni** | È visualizzato l'elenco delle richieste in attesa. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-60 Accogliere una richiesta; UC-61 Respingere una richiesta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Accede alle richieste a lui rivolte, anche a partire dalla notifica ricevuta. |
| 2 | Sistema | Mostra le richieste in attesa con zona, lotto, tipo di richiesta, descrizione sintetica, stima dei costi, DEC richiedente e data di inoltro. |
| 3 | RUP | Seleziona una richiesta. |
| 4 | Sistema | Mostra descrizione completa, motivazione, documenti allegati, intervento, contratto del lotto, consiglio e segnalazioni collegati. |

**Flussi alternativi**
- **A1 – Storico delle decisioni.** Al passo 2 il RUP visualizza anche le richieste già accolte o respinte.

**Eccezioni**
- **E1 – Nessuna richiesta in attesa.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-60 – Accogliere una richiesta
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-17, RF-26

| | |
|---|---|
| **Obiettivo** | Consentire l'affidamento di un lavoro non previsto dal contratto. |
| **Precondizioni** | Il RUP sta consultando una richiesta in attesa di decisione (UC-59). |
| **Postcondizioni** | La richiesta è accolta con autore, data ed eventuale nota; l'intervento torna «da ordinare» in attesa che il RUP registri la variante o il nuovo contratto (UC-95) e che il DEC lo associ all'intervento (UC-62); il DEC è notificato; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Decide di accogliere la richiesta. |
| 2 | Sistema | Chiede conferma, la modalità di affidamento indicata (variante o nuovo affidamento) e una nota facoltativa. |
| 3 | RUP | Conferma. |
| 4 | Sistema | Registra la decisione, aggiorna lo stato dell'intervento e notifica il DEC richiedente. |

**Flussi alternativi**
- **A1 – Modalità diversa da quella richiesta.** Al passo 2 il RUP indica una modalità di affidamento diversa da quella proposta dal DEC; il sistema la registra.
- **A2 – Registrazione dell'affidamento.** Concluso l'affidamento secondo le procedure del Codice dei contratti pubblici, che si svolgono al di fuori del sistema, il RUP registra la variante del contratto esistente o il nuovo contratto (UC-95); il sistema notifica il DEC che può associarlo all'intervento (UC-62).

**Eccezioni**
- **E1 – Richiesta modificata nel frattempo.** Al passo 4, se la richiesta è stata modificata dopo l'inoltro, il sistema lo segnala e mostra la versione aggiornata.

---

## UC-61 – Respingere una richiesta
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-17, RF-26

| | |
|---|---|
| **Obiettivo** | Bloccare l'affidamento di un lavoro non previsto dal contratto indicandone il motivo. |
| **Precondizioni** | Il RUP sta consultando una richiesta in attesa di decisione (UC-59). |
| **Postcondizioni** | La richiesta è respinta con motivazione; l'intervento resta non ordinabile, con l'indicazione del rifiuto, finché il DEC non inoltra una nuova richiesta o non lo annulla; il DEC è notificato; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Decide di respingere la richiesta. |
| 2 | Sistema | Chiede la motivazione. |
| 3 | RUP | Inserisce la motivazione e conferma. |
| 4 | Sistema | Registra la decisione, aggiorna l'intervento e notifica il DEC con la motivazione. |

**Flussi alternativi**
- **A1 – Seguito del rifiuto.** Dopo la notifica, il DEC può modificare e inoltrare nuovamente la richiesta (UC-58 A1) oppure annullare l'intervento indicandone il motivo (UC-70 A3).

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

## UC-62 – Associare il contratto di affidamento a un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-17, RF-25

| | |
|---|---|
| **Obiettivo** | Collegare un intervento accolto dal RUP al contratto con cui il lavoro viene effettivamente affidato, per poterlo ordinare. |
| **Precondizioni** | Il DEC è autenticato; la richiesta relativa all'intervento è stata accolta (UC-60); la variante o il nuovo contratto sono stati registrati dal RUP (UC-95). |
| **Postcondizioni** | L'intervento è associato al contratto e alla ditta di affidamento ed è «da ordinare»; l'ordine può essere preparato (UC-63); l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-63 Preparare un ordine di lavoro. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di associare il contratto di affidamento a un intervento accolto dal RUP. |
| 2 | Sistema | Mostra i contratti attivi sulla zona, mettendo in evidenza le varianti e i contratti registrati dopo l'accoglimento della richiesta. |
| 3 | DEC | Seleziona il contratto (variante o nuovo affidamento) e conferma. |
| 4 | Sistema | Associa contratto e ditta all'intervento, registra l'operazione e propone di preparare l'ordine (UC-63). |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Contratto non ancora registrato.** Al passo 2, se la variante o il nuovo contratto non sono ancora presenti, il sistema lo segnala e propone di avvisare il RUP; l'intervento resta in attesa.

---

# RF-18 – Preparazione e invio dell'ordine alla ditta

## UC-63 – Preparare un ordine di lavoro
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-18

| | |
|---|---|
| **Obiettivo** | Ottenere un ordine completo e conforme al modello, rivolto alla ditta titolare del contratto, pronto per l'invio. |
| **Precondizioni** | Il DEC è autenticato; esiste un intervento «da ordinare» relativo a una lavorazione a misura prevista dal contratto oppure a un lavoro non previsto accolto dal RUP e associato al contratto di affidamento (UC-62). |
| **Postcondizioni** | L'ordine è salvato come pronto per l'invio. |
| **Use Case inclusi** | UC-64 Individuare contratto e ditta; UC-65 Compilare l'ordine con il supporto del sistema; Verificare la completezza dell'ordine. |
| **Use Case estesi** | UC-66 Inviare l'ordine alla ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede la preparazione dell'ordine per l'intervento. |
| 2 | Sistema | Mostra contratto e ditta dell'intervento (UC-64). |
| 3 | Sistema | Precompila l'ordine con il modello della tipologia di lavoro (UC-65). |
| 4 | DEC | Verifica e modifica l'ordine, allega i documenti richiesti dal modello e lo salva. |
| 5 | Sistema | Verifica che i campi obbligatori siano compilati e che siano allegati i documenti previsti. |
| 6 | Sistema | Salva l'ordine come pronto per l'invio e propone di inviarlo (UC-66). |

**Flussi alternativi**
- **A1 – Salvataggio in bozza.** Al passo 4 il DEC salva l'ordine incompleto come bozza; il sistema non esegue le verifiche e l'ordine resta modificabile.

**Eccezioni**
- **E1 – Ordine incompleto.** Al passo 5 il sistema indica i campi e i documenti mancanti e torna al passo 4.
- **E2 – Intervento non ordinabile.** Al passo 1, se l'intervento è non previsto dal contratto e la richiesta al RUP non è stata accolta o il contratto di affidamento non è associato, il sistema impedisce la preparazione dell'ordine e ne indica il motivo.
- **E3 – Modello non configurato.** Al passo 3, se per la tipologia di lavoro non esiste un modello, il sistema usa il modello generico e avvisa l'amministratore.

---

## UC-64 – Individuare contratto e ditta
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-18, RF-16, RF-25

| | |
|---|---|
| **Obiettivo** | Confermare il contratto e la ditta titolare a cui rivolgere l'ordine per la zona e la lavorazione. |
| **Precondizioni** | È in corso la preparazione di un ordine (UC-63). |
| **Postcondizioni** | Contratto, voce di lavorazione, ditta e indirizzo di contatto sono associati all'ordine. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-93 Consultare ditte e contratti. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Mostra il contratto associato all'intervento con ditta, lotto, periodo di validità, DEC di riferimento e voce di lavorazione a misura interessata. |
| 2 | Sistema | Mostra l'indirizzo email di contatto della ditta per gli ordini. |
| 3 | DEC | Conferma contratto, voce di lavorazione e contatto. |
| 4 | Sistema | Associa i dati all'ordine. |

**Flussi alternativi**
- **A1 – Cambio di contratto.** Al passo 3, se sono disponibili più contratti attivi che comprendono la lavorazione, il DEC ne sceglie un altro indicandone il motivo.

**Eccezioni**
- **E1 – Contratto scaduto o ditta disattivata.** Al passo 1, se il contratto non è più valido o la ditta è stata disattivata, il sistema lo segnala e chiede di riclassificare l'intervento (UC-55 A3).

---

## UC-65 – Compilare l'ordine con il supporto del sistema
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-18, RF-10

| | |
|---|---|
| **Obiettivo** | Ottenere rapidamente una descrizione completa dell'intervento, controllandone e correggendone il contenuto. |
| **Precondizioni** | È in corso la preparazione di un ordine e contratto e ditta sono confermati (UC-64). |
| **Postcondizioni** | L'ordine contiene dati della zona, contratto e voci di lavorazione, lavorazioni, scadenza, descrizione e riferimenti, verificati dal DEC; il sistema conserva la proposta originaria e le modifiche. |
| **Use Case inclusi** | Applicare il modello di ordine; Proporre lavorazioni e descrizione. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Applica il modello configurato per la tipologia di lavoro (campi obbligatori e documenti). |
| 2 | Sistema | Inserisce dati della zona, elementi, contratto e voci di lavorazione, lavori consigliati, scadenza proposta e riferimenti (contratto, intervento, eventuale decisione del RUP). |
| 3 | Sistema | Propone le lavorazioni principali e una descrizione dell'intervento sulla base delle segnalazioni e delle previsioni, indicando su quali dati si basa. |
| 4 | DEC | Controlla, modifica, aggiunge o elimina lavorazioni e testo. |
| 5 | Sistema | Aggiorna l'ordine e conserva sia la proposta sia la versione modificata. |

**Flussi alternativi**
- **A1 – Proposta rifiutata.** Al passo 4 il DEC scarta la proposta del sistema e compila la descrizione manualmente.

**Eccezioni**
- **E1 – Proposta non disponibile.** Al passo 3, se il sistema non riesce a generare la proposta, lo segnala e lascia l'ordine con i soli dati del modello, compilabile manualmente.

---

## UC-66 – Inviare l'ordine alla ditta
**Attore principale:** DEC · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-18, RF-19

| | |
|---|---|
| **Obiettivo** | Trasmettere alla ditta l'ordine confermato attraverso la posta elettronica istituzionale del Comune. |
| **Precondizioni** | L'ordine è pronto per l'invio (UC-63). |
| **Postcondizioni** | L'ordine è inviato dalla casella istituzionale all'indirizzo di contatto della ditta; l'intervento è nello stato «ordine inviato» con data di invio; l'ordine è visibile nella corrispondenza dell'intervento; l'operazione è registrata. |
| **Use Case inclusi** | Verificare la completezza dell'ordine; Verificare l'ordinabilità dell'intervento. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede l'invio dell'ordine pronto. |
| 2 | Sistema | Mostra il messaggio che verrà inviato, con destinatario, riferimento dell'intervento e del contratto, testo e allegati, e chiede la conferma esplicita. |
| 3 | DEC | Conferma l'invio. |
| 4 | Sistema | Verifica la completezza dell'ordine e che l'intervento sia ordinabile (contratto associato; per i lavori non previsti, richiesta accolta dal RUP). |
| 5 | Sistema | Invia l'ordine tramite la posta elettronica istituzionale. |
| 6 | Posta elettronica istituzionale | Conferma l'avvenuto invio. |
| 7 | Sistema | Porta l'intervento nello stato «ordine inviato», archivia il messaggio nella corrispondenza e registra l'operazione. |

**Flussi alternativi**
- **A1 – Invio annullato.** Al passo 3 il DEC annulla; l'ordine resta pronto per l'invio.

**Eccezioni**
- **E1 – Intervento non ordinabile.** Al passo 4, se manca il contratto o la decisione favorevole del RUP, il sistema blocca l'invio e lo segnala.
- **E2 – Invio non riuscito.** Al passo 6, se la posta non conferma l'invio, il sistema lo segnala, lascia l'intervento nello stato precedente e consente di riprovare.

---

# RF-19 – Corrispondenza e avanzamento dell'intervento

## UC-67 – Ricevere una risposta della ditta
**Attore principale:** Posta elettronica istituzionale · **Attori secondari:** – · **RF collegati:** RF-19, RF-23

| | |
|---|---|
| **Obiettivo** | Rendere disponibile nella scheda dell'intervento la risposta inviata da una ditta a un ordine o a un sollecito. |
| **Precondizioni** | Il collegamento con la casella istituzionale è configurato; è arrivata un'email da una ditta in anagrafica. |
| **Postcondizioni** | La risposta è collegata all'intervento o alla lavorazione a corpo corrispondente e visibile nella corrispondenza, oppure è in attesa di associazione manuale; il DEC è notificato. |
| **Use Case inclusi** | Riconoscere l'intervento di riferimento. |
| **Use Case estesi** | UC-69 Associare manualmente una risposta a un intervento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Posta elettronica istituzionale | Rende disponibile al sistema un nuovo messaggio ricevuto da una ditta. |
| 2 | Sistema | Riconosce l'intervento o la lavorazione di riferimento (riferimento nell'oggetto, mittente, conversazione). |
| 3 | Sistema | Collega il messaggio e gli allegati all'intervento o alla lavorazione. |
| 4 | Sistema | Notifica il DEC della risposta ricevuta (UC-85), suggerendo l'eventuale aggiornamento di stato (es. «accettato dalla ditta», «concluso»). |

**Flussi alternativi**
- **A1 – Intervento non riconosciuto.** Al passo 2, se il riferimento non può essere individuato con certezza, il sistema pone il messaggio tra le risposte da associare e notifica il DEC (UC-69).

**Eccezioni**
- **E1 – Mittente sconosciuto.** Al passo 1, se il mittente non appartiene a nessuna ditta in anagrafica, il messaggio non viene acquisito dal sistema e resta nella casella istituzionale.
- **E2 – Casella non raggiungibile.** Il sistema registra l'errore, ritenta e, se persiste, avvisa l'amministratore.

---

## UC-68 – Consultare la corrispondenza di un intervento
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-19

| | |
|---|---|
| **Obiettivo** | Leggere in un unico punto tutte le comunicazioni relative a un lavoro. |
| **Precondizioni** | È visualizzato il dettaglio di un intervento (UC-41) o di una lavorazione a corpo. |
| **Postcondizioni** | È visualizzata la corrispondenza del lavoro. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-71 Sollecitare una ditta (solo DEC). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede la corrispondenza del lavoro. |
| 2 | Sistema | Mostra in ordine cronologico ordini, solleciti e risposte con data, mittente, destinatario, testo e allegati. |
| 3 | Utente | Apre un messaggio o un allegato. |

**Flussi alternativi**
- **A1 – Nessuna comunicazione.** Al passo 2 il sistema indica che non sono ancora presenti comunicazioni.

**Eccezioni**
- **E1 – Allegato non disponibile.** Al passo 3 il sistema lo segnala.

---

## UC-69 – Associare manualmente una risposta a un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-19

| | |
|---|---|
| **Obiettivo** | Collegare all'intervento o alla lavorazione corretti una risposta che il sistema non ha riconosciuto. |
| **Precondizioni** | Il DEC è autenticato; esiste almeno una risposta da associare. |
| **Postcondizioni** | La risposta è collegata al lavoro scelto ed è visibile nella sua corrispondenza; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-67). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Accede alle risposte in attesa di associazione. |
| 2 | Sistema | Mostra le risposte con mittente, data, oggetto e i lavori aperti più probabili per quella ditta. |
| 3 | DEC | Seleziona una risposta e il lavoro corretto. |
| 4 | Sistema | Collega la risposta e registra l'operazione. |

**Flussi alternativi**
- **A1 – Risposta non pertinente.** Al passo 3 il DEC indica che la risposta non riguarda alcun lavoro; il sistema la archivia fra i messaggi non pertinenti.

**Eccezioni**
- – 

---

## UC-70 – Aggiornare lo stato di un intervento
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-19, RF-20

| | |
|---|---|
| **Obiettivo** | Registrare l'avanzamento comunicato dalla ditta (accettazione, inizio, conclusione). |
| **Precondizioni** | Il DEC è autenticato; l'intervento non è chiuso né annullato (per l'avanzamento, almeno nello stato «ordine inviato»). |
| **Postcondizioni** | L'intervento è nel nuovo stato con data e riferimento alla comunicazione; dashboard e calendario sono aggiornati; se concluso, l'intervento è «concluso in attesa di controllo». |
| **Use Case inclusi** | Verificare la transizione di stato. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di aggiornare lo stato dell'intervento. |
| 2 | Sistema | Mostra gli stati successivi ammessi (ordine inviato → accettato dalla ditta → in corso → concluso in attesa di controllo). |
| 3 | DEC | Seleziona il nuovo stato, indica la data ed eventualmente collega la comunicazione della ditta. |
| 4 | Sistema | Verifica che la transizione sia ammessa, aggiorna lo stato e registra l'operazione. |
| 5 | Sistema | Se il nuovo stato è «concluso in attesa di controllo», mantiene la zona nello stato precedente con l'indicatore di controllo in corso e lo inserisce tra i lavori da controllare (UC-72). |

**Flussi alternativi**
- **A1 – Rifiuto della ditta.** Al passo 3, se la ditta ha rifiutato l'ordine, il DEC lo indica; l'intervento torna «da ordinare» e il DEC valuta come procedere (es. richiesta al RUP).
- **A2 – Aggiornamento di date e costi.** Al passo 3 il DEC aggiorna anche le date effettive di inizio e fine e, per le lavorazioni a misura, il costo comunicato dalla ditta.
- **A3 – Annullamento.** Per un intervento non ancora ordinato (stato «da ordinare» o con richiesta al RUP respinta), il DEC ne richiede l'annullamento indicandone il motivo; il sistema lo porta nello stato «annullato», scollega le segnalazioni, che tornano «presa in carico», e registra l'operazione.

**Eccezioni**
- **E1 – Transizione non ammessa.** Al passo 4, se lo stato scelto non è ammesso dallo stato corrente, il sistema lo segnala e non aggiorna l'intervento.

---

## UC-71 – Sollecitare una ditta
**Attore principale:** DEC · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-19, RF-20

| | |
|---|---|
| **Obiettivo** | Sollecitare la ditta per un lavoro in ritardo, senza risposta o con esito negativo di un controllo. |
| **Precondizioni** | Il DEC è autenticato; esiste un intervento o una lavorazione a corpo in ritardo, senza risposta o con controllo negativo. |
| **Postcondizioni** | Il sollecito è inviato e archiviato nella corrispondenza del lavoro, con data e motivo; da questo momento è possibile registrare una penale per lo stesso lavoro (UC-77); l'operazione è registrata. |
| **Use Case inclusi** | Precompilare il sollecito. |
| **Use Case estesi** | – (estende UC-68; incluso in UC-76). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Decide di sollecitare la ditta per un lavoro (in ritardo, senza risposta o dopo un controllo negativo). |
| 2 | Sistema | Precompila il sollecito con riferimento al lavoro e al contratto, scadenza superata o esito del controllo e correzioni richieste. |
| 3 | DEC | Modifica il testo se necessario, indica il termine entro cui eseguire il lavoro e conferma l'invio. |
| 4 | Sistema | Invia il sollecito tramite la posta elettronica istituzionale all'indirizzo di contatto della ditta. |
| 5 | Sistema | Archivia il sollecito nella corrispondenza, registra l'operazione e aggiorna il numero di solleciti del lavoro e della ditta. |

**Flussi alternativi**
- **A1 – Nuova scadenza.** Al passo 3 il termine indicato diventa la nuova scadenza del lavoro; il sistema conserva quella originaria.

**Eccezioni**
- **E1 – Invio non riuscito.** Al passo 4 il sistema lo segnala, non registra il sollecito come inviato e consente di riprovare.

---

# RF-20 – Controlli sui lavori e penali

## UC-72 – Consultare i lavori da controllare
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-20, RF-22

| | |
|---|---|
| **Obiettivo** | Sapere quali lavori controllare: interventi conclusi, lavorazioni a corpo scadute o in scadenza, lavori con controllo negativo da ricontrollare. |
| **Precondizioni** | Il DEC è autenticato. |
| **Postcondizioni** | È visualizzato l'elenco dei lavori da controllare. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-73 Registrare un controllo. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Accede ai lavori da controllare, anche a partire da una notifica di lavoro concluso o di scadenza. |
| 2 | Sistema | Mostra gli interventi «conclusi in attesa di controllo», le lavorazioni a corpo scadute o con scadenza imminente e i lavori con controllo negativo e sollecito inviato, con zona, lotto, ditta, scadenza e giorni di attesa. |
| 3 | DEC | Filtra per lotto, zona o ditta e seleziona un lavoro. |
| 4 | Sistema | Mostra il dettaglio del lavoro con le comunicazioni della ditta, gli eventuali controlli precedenti e la voce contrattuale. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessun lavoro da controllare.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-73 – Registrare un controllo
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-20, RF-26

Use Case generale, specializzato da UC-74, UC-75 e UC-76. Il controllo viene registrato ogni volta che è effettivamente svolto, dal DEC o da un suo assistente (stesso ruolo).

| | |
|---|---|
| **Obiettivo** | Documentare un controllo svolto sui lavori. |
| **Precondizioni** | Il DEC è autenticato; esiste l'oggetto del controllo: un intervento, una lavorazione a corpo prevista o una zona (es. a seguito di una segnalazione). |
| **Postcondizioni** | Il controllo è registrato con data, autore, oggetto, esito, note ed eventuali fotografie; intervento, lavorazione e zona sono aggiornati secondo l'esito. |
| **Use Case inclusi** | UC-43 Allegare documenti e fotografie; Registrare l'esito. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di registrare un controllo su un intervento, una lavorazione a corpo o una zona. |
| 2 | Sistema | Richiede data del controllo, oggetto (precompilato), elementi controllati, esito, note ed eventuali fotografie. |
| 3 | DEC | Inserisce i dati, allega le fotografie scattate sul posto e indica l'esito (vedi UC-74, UC-75, UC-76). |
| 4 | Sistema | Verifica i dati obbligatori e registra il controllo. |

**Flussi alternativi**
- **A1 – Controllo senza fotografie.** Al passo 3, se non vengono allegate fotografie, il sistema chiede conferma.
- **A2 – Controllo su una zona.** Al passo 1, se l'oggetto è una zona e non un lavoro specifico, il sistema chiede di indicare le lavorazioni controllate tra quelle previste per la zona.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 4 il sistema indica i dati mancanti e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 4 il sistema mostra un messaggio di errore; il controllo non viene registrato.

---

## UC-74 – Registrare un controllo con esito positivo
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-20, RF-09, RF-12

| | |
|---|---|
| **Obiettivo** | Chiudere un lavoro eseguito correttamente e aggiornare lo stato reale della zona. |
| **Precondizioni** | Quelle di UC-73. |
| **Postcondizioni** | L'intervento è «chiuso» o la lavorazione a corpo è considerata eseguita; il lavoro è inserito nello storico; la data di esecuzione è il nuovo riferimento per le scadenze successive; lo stato della zona è ricalcolato; le segnalazioni collegate sono proposte per la chiusura; l'eventuale emergenza collegata è chiusa. |
| **Use Case inclusi** | Quelli di UC-73; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | UC-53 Chiudere una segnalazione. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Indica che il controllo ha avuto esito positivo. |
| 2 | Sistema | Chiede conferma della data di esecuzione e, per le lavorazioni a misura, del costo finale. |
| 3 | DEC | Conferma o corregge i dati. |
| 4 | Sistema | Chiude l'intervento o segna come eseguita la lavorazione a corpo e la inserisce nello storico. |
| 5 | Sistema | Aggiorna il riferimento per le scadenze successive, ricalcola lo stato della zona (UC-30) e rimuove l'indicatore di controllo in corso. |
| 6 | Sistema | Propone la chiusura delle segnalazioni collegate (UC-53) e chiude l'eventuale emergenza collegata. |

**Flussi alternativi**
- **A1 – Controllo positivo dopo un sollecito.** Se il lavoro era stato sollecitato, il sistema registra che il lavoro è stato eseguito a seguito del sollecito; non è più possibile registrare una penale per quel sollecito.

**Eccezioni**
- Quelle di UC-73.

---

## UC-75 – Registrare un controllo con esito positivo con riserva
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-20

| | |
|---|---|
| **Obiettivo** | Chiudere un lavoro sostanzialmente eseguito, annotando le carenze non bloccanti. |
| **Precondizioni** | Quelle di UC-73. |
| **Postcondizioni** | Quelle di UC-74; il lavoro riporta la riserva, visibile nello storico e nel dettaglio. |
| **Use Case inclusi** | Quelli di UC-74. |
| **Use Case estesi** | UC-56 Creare un intervento manualmente (per le carenze). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Indica che il controllo ha avuto esito positivo con riserva. |
| 2 | Sistema | Richiede la descrizione della riserva. |
| 3 | DEC | Descrive la riserva e conferma. |
| 4 | Sistema | Prosegue come UC-74 dal passo 2, registrando la riserva. |

**Flussi alternativi**
- **A1 – Intervento integrativo.** Al termine il DEC sceglie di creare un intervento per le carenze rilevate (UC-56).

**Eccezioni**
- **E1 – Riserva non descritta.** Al passo 3 il sistema richiede la descrizione e non procede.

---

## UC-76 – Registrare un controllo con esito negativo
**Attore principale:** DEC · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-20, RF-19

| | |
|---|---|
| **Obiettivo** | Mantenere aperto un lavoro non eseguito o eseguito non correttamente e sollecitare la ditta. |
| **Precondizioni** | Quelle di UC-73. |
| **Postcondizioni** | Il controllo negativo è registrato con le carenze rilevate; l'intervento torna «in corso» o la lavorazione a corpo resta da eseguire; la zona mantiene lo stato precedente e il controllo negativo concorre al suo stato; alla ditta è stato inviato un sollecito. |
| **Use Case inclusi** | Quelli di UC-73; UC-71 Sollecitare una ditta. |
| **Use Case estesi** | UC-77 Registrare una penale. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Indica che il controllo ha avuto esito negativo. |
| 2 | Sistema | Richiede la descrizione delle carenze rilevate (lavoro non eseguito o correzioni da eseguire). |
| 3 | DEC | Descrive le carenze e conferma. |
| 4 | Sistema | Registra il controllo, riporta l'intervento allo stato «in corso» o mantiene da eseguire la lavorazione a corpo, e ricalcola lo stato della zona. |
| 5 | Sistema | Avvia l'invio del sollecito alla ditta con le carenze rilevate (UC-71). |

**Flussi alternativi**
- **A1 – Controllo negativo dopo un sollecito.** Al passo 4, se per lo stesso lavoro era già stato inviato un sollecito e il termine indicato è scaduto, il sistema propone di registrare una penale (UC-77) in alternativa o in aggiunta a un nuovo sollecito.

**Eccezioni**
- **E1 – Carenze non descritte.** Al passo 3 il sistema richiede la descrizione e non procede.
- **E2 – Sollecito non inviato.** Al passo 5, se l'invio del sollecito non riesce, il controllo resta registrato e il sistema segnala che il sollecito deve essere inviato; il lavoro compare in dashboard come «sollecito da inviare».

---

## UC-77 – Registrare una penale
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-20, RF-21, RF-26

| | |
|---|---|
| **Obiettivo** | Documentare l'applicazione di una penale a una ditta per un lavoro non eseguito dopo il sollecito. |
| **Precondizioni** | Il DEC è autenticato; per il lavoro esiste un controllo con esito negativo e almeno un sollecito inviato (UC-71) non seguito dall'esecuzione del lavoro. |
| **Postcondizioni** | La penale è registrata con data, autore, motivo e sollecito di riferimento, collegata al lavoro, alla ditta e al contratto; è conteggiata negli indicatori; l'operazione è registrata. L'importo non è gestito dal sistema. |
| **Use Case inclusi** | Verificare la presenza del sollecito. |
| **Use Case estesi** | – (estende UC-76). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di registrare una penale per un lavoro con controllo negativo. |
| 2 | Sistema | Verifica che esista almeno un sollecito inviato per lo stesso lavoro e mostra l'elenco dei solleciti. |
| 3 | DEC | Seleziona il sollecito a cui la penale si riferisce e inserisce il motivo. |
| 4 | Sistema | Registra la penale collegandola a lavoro, ditta, contratto e sollecito, aggiorna gli indicatori e registra l'operazione. |

**Flussi alternativi**
- **A1 – Penale annullata.** Per una penale registrata per errore il DEC ne richiede l'annullamento indicandone il motivo; il sistema la marca come annullata senza cancellarla.

**Eccezioni**
- **E1 – Nessun sollecito.** Al passo 2, se non esiste alcun sollecito per il lavoro, il sistema impedisce la registrazione e propone di inviare prima un sollecito (UC-71).
- **E2 – Motivo mancante.** Al passo 3 il sistema richiede il motivo e non procede.

---

# 4. Descrizione testuale degli Use Case – Parte 4 (RF-21 … RF-26)

---

# RF-21 – Dashboard lavori e indicatori

## UC-78 – Consultare la dashboard lavori
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-21, RF-19, RF-20

| | |
|---|---|
| **Obiettivo** | Avere sotto controllo l'insieme dei lavori, in particolare quelli in ritardo e quelli da controllare. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | È visualizzata la dashboard con l'elenco dei lavori e il loro stato. |
| **Use Case inclusi** | Individuare i lavori in ritardo. |
| **Use Case estesi** | Filtrare i lavori; UC-41 Consultare il dettaglio di un intervento; UC-71 Sollecitare una ditta (solo DEC); UC-73 Registrare un controllo (solo DEC). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla dashboard dei lavori. |
| 2 | Sistema | Mostra l'elenco degli interventi con zona, lotto, tipo, contratto, ditta, date, costo quando applicabile e stato (da ordinare, in attesa di decisione del RUP, ordine inviato, accettato dalla ditta, in corso, concluso in attesa di controllo, chiuso, annullato). |
| 3 | Sistema | Mostra separatamente le lavorazioni a corpo previste dai contratti in scadenza o scadute e non risultate eseguite. |
| 4 | Sistema | Mette in evidenza, in cima e con apposito simbolo, i lavori in ritardo, quelli in attesa di controllo e quelli con controllo negativo e sollecito in corso. |
| 5 | Sistema | Mostra un riepilogo con il numero di lavori per stato e per lotto. |
| 6 | Utente | Filtra per stato, lotto, zona, ditta, contratto o periodo, oppure seleziona un lavoro per aprirne il dettaglio. |

**Flussi alternativi**
- **A1 – Azioni dalla dashboard.** Al passo 6 il DEC decide di sollecitare la ditta per un lavoro in ritardo (UC-71) o di registrare un controllo su un lavoro da controllare (UC-73).
- **A2 – RUP.** Per il RUP le operazioni sui lavori non sono disponibili; sono invece evidenziate le richieste in attesa della sua decisione (UC-59).
- **A3 – Intervento in attesa di controllo.** Al passo 4, un intervento concluso in attesa di controllo non è considerato in ritardo anche se ha superato la scadenza: compare tra i lavori in attesa di controllo (CLAR-12).

**Eccezioni**
- **E1 – Nessun lavoro.** Al passo 2 il sistema mostra un messaggio informativo.
- **E2 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-79 – Consultare gli indicatori
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-21, RF-11, RF-20

| | |
|---|---|
| **Obiettivo** | Disporre di dati affidabili per il controllo dell'esecuzione dei contratti e per la rendicontazione. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | Sono visualizzati gli indicatori calcolati sui dati del periodo predefinito. |
| **Use Case inclusi** | Calcolare gli indicatori. |
| **Use Case estesi** | UC-80 Filtrare gli indicatori; Esportare gli indicatori. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede la consultazione degli indicatori. |
| 2 | Sistema | Calcola e mostra per il periodo predefinito: tempo medio di risposta alle segnalazioni (presa in carico e chiusura), tempo medio di risposta delle ditte agli ordini, distribuzione delle zone per stato. |
| 3 | Sistema | Mostra per ditta e per lotto il numero di interventi, di controlli con esito negativo, di solleciti e di penali. |
| 4 | Sistema | Mostra la spesa per lavorazioni a misura e per lavori non previsti dal contratto, per periodo, lotto e tipologia di lavoro, distinguendo la spesa calcolata sui costi finali da quella calcolata sui costi preventivati, il numero di interventi programmati rispetto a quelli urgenti, il numero di interventi in ritardo e la percentuale di consigli accettati e giudicati utili. |
| 5 | Utente | Seleziona un indicatore per vederne il dettaglio e i dati da cui è calcolato. |

**Flussi alternativi**
- **A1 – Esportazione.** Al passo 5 l'utente esporta gli indicatori come documento di riepilogo.

**Eccezioni**
- **E1 – Dati insufficienti.** Al passo 2, se per un indicatore non ci sono dati nel periodo, il sistema mostra «dati non disponibili» per quell'indicatore.

---

## UC-80 – Filtrare gli indicatori
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-21

| | |
|---|---|
| **Obiettivo** | Analizzare gli indicatori per un periodo, un lotto, una zona o una ditta. |
| **Precondizioni** | Sono visualizzati gli indicatori (UC-79). |
| **Postcondizioni** | Gli indicatori sono ricalcolati con i filtri scelti; i filtri attivi sono indicati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-79). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Imposta periodo, lotto, zona e/o ditta. |
| 2 | Sistema | Ricalcola tutti gli indicatori con i filtri scelti e li mostra con l'indicazione dei filtri attivi. |

**Flussi alternativi**
- **A1 – Confronto.** Al passo 1 l'utente sceglie un secondo periodo, lotto o ditta di confronto; il sistema mostra i valori affiancati.

**Eccezioni**
- **E1 – Periodo non valido.** Al passo 1, se la data di inizio è successiva a quella di fine, il sistema lo segnala.

---

# RF-22 – Calendario della manutenzione

## UC-81 – Consultare il calendario della manutenzione
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-22, RF-25

| | |
|---|---|
| **Obiettivo** | Vedere le lavorazioni a corpo previste dai contratti e gli interventi programmati di un periodo. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | È visualizzato il calendario del periodo scelto. |
| **Use Case inclusi** | Generare le scadenze attese. |
| **Use Case estesi** | UC-83 Consultare le sovrapposizioni; UC-84 Consultare carico di lavoro e spesa prevista; Filtrare il calendario. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede al calendario della manutenzione. |
| 2 | Sistema | Mostra il mese corrente con le scadenze delle lavorazioni a corpo generate dalle tempistiche dei contratti di ciascun lotto (sfalci, potature, trattamenti, chiusura e riapertura delle fontane, apertura e chiusura degli impianti irrigui…) e gli interventi programmati, distinti per tipo e con lo stato (da eseguire, eseguita, in ritardo). |
| 3 | Utente | Sceglie il periodo da consultare o filtra per lotto, zona, ditta e tipo di lavoro. |
| 4 | Sistema | Aggiorna il calendario. |
| 5 | Utente | Seleziona una voce. |
| 6 | Sistema | Mostra il dettaglio della lavorazione o dell'intervento, con la zona interessata, il contratto di riferimento e gli eventuali controlli. |

**Flussi alternativi**
- **A1 – Scadenze senza contratto.** Al passo 2, per le zone o gli elementi non coperti da tempistiche contrattuali, il sistema mostra le scadenze attese generate dalle frequenze configurate per la tipologia (UC-89), distinguendole da quelle contrattuali; il DEC può creare l'intervento corrispondente (UC-56).
- **A2 – Azioni sulla lavorazione a corpo.** Al passo 6 il DEC può registrare un controllo (UC-73), sollecitare la ditta (UC-71) o spostare la scadenza (UC-92).

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-82 – Pianificare un intervento nel calendario
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-22, RF-16

| | |
|---|---|
| **Obiettivo** | Fissare il periodo di esecuzione di un intervento. |
| **Precondizioni** | Il DEC è autenticato; esiste un intervento non concluso. |
| **Postcondizioni** | L'intervento ha un periodo programmato visibile nel calendario; le eventuali sovrapposizioni sono state segnalate. |
| **Use Case inclusi** | Verificare interventi sovrapposti. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona un intervento e ne richiede la pianificazione. |
| 2 | Sistema | Mostra il calendario della zona con le lavorazioni a corpo e gli interventi già previsti. |
| 3 | DEC | Sceglie il periodo di esecuzione e conferma. |
| 4 | Sistema | Verifica le sovrapposizioni con altri lavori nella stessa zona e nello stesso periodo. |
| 5 | Sistema | Salva la pianificazione e aggiorna calendario e dashboard. |

**Flussi alternativi**
- **A1 – Oltre la scadenza.** Al passo 3, se il periodo scelto supera la scadenza prevista dell'intervento, il sistema lo segnala e chiede conferma.

**Eccezioni**
- **E1 – Sovrapposizione.** Al passo 4 il sistema mostra il lavoro sovrapposto; il DEC può scegliere un altro periodo o confermare.

---

## UC-83 – Consultare le sovrapposizioni
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-22

| | |
|---|---|
| **Obiettivo** | Individuare lavori in conflitto, ad esempio ditte diverse nella stessa zona nello stesso periodo. |
| **Precondizioni** | È visualizzato il calendario (UC-81). |
| **Postcondizioni** | Sono visualizzate le sovrapposizioni del periodo. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-81). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Richiede di visualizzare le sovrapposizioni del periodo. |
| 2 | Sistema | Evidenzia nel calendario i lavori sovrapposti e ne mostra l'elenco con zona, periodo, contratti e ditte coinvolte. |
| 3 | DEC | Seleziona una sovrapposizione e, se necessario, ripianifica un intervento (UC-82) o sposta una scadenza a corpo (UC-92). |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna sovrapposizione.** Al passo 2 il sistema indica che nel periodo non ci sono sovrapposizioni.

---

## UC-84 – Consultare carico di lavoro e spesa prevista
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-22, RF-21

| | |
|---|---|
| **Obiettivo** | Valutare quanto lavoro e quanta spesa sono previsti in un periodo e in un lotto. |
| **Precondizioni** | È visualizzato il calendario (UC-81). |
| **Postcondizioni** | Sono visualizzati numero di lavori e spesa prevista per il periodo. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-81). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Richiede il carico di lavoro e la spesa prevista per il periodo consultato. |
| 2 | Sistema | Mostra per ogni mese e per lotto il numero di lavorazioni a corpo previste e di interventi programmati, suddivisi per tipo di lavoro, e la spesa prevista per lavorazioni a misura e lavori non previsti dal contratto sulla base dei costi stimati. |

**Flussi alternativi**
- **A1 – Costi non disponibili.** Al passo 2, gli interventi senza costo stimato sono conteggiati separatamente come «costo non stimato».

**Eccezioni**
- – 

---

# RF-23 – Notifiche e scadenze

## UC-85 – Ricevere una notifica
**Attore principale:** DEC, RUP (beneficiari) · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-23

La notifica è generata dal sistema al verificarsi di un evento; l'attore principale è chi la riceve.

| | |
|---|---|
| **Obiettivo** | Essere avvisato di ciò che richiede attenzione, distinguendo ciò che è urgente. |
| **Precondizioni** | Si è verificato un evento previsto: per il DEC intervento o lavorazione a corpo prossimi alla scadenza (entro il preavviso configurato, inizialmente 3 giorni) o scaduti, zona passata al rosso, segnalazione di emergenza, risposta di una ditta a un ordine o a un sollecito, intervento concluso in attesa di controllo, decisione del RUP su una richiesta, inizio di una finestra stagionale; per il RUP richiesta di variante o di nuovo affidamento in attesa di decisione o ritardo superiore alla soglia configurata (inizialmente 15 giorni). |
| **Postcondizioni** | La notifica è presente nel centro notifiche del destinatario con il livello di importanza; se ad alta priorità è stata evidenziata nell'applicazione e inviata per email. |
| **Use Case inclusi** | Determinare destinatari e livello di importanza. |
| **Use Case estesi** | Inviare la notifica per email. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Rileva un evento previsto. |
| 2 | Sistema | Determina i destinatari in base al ruolo e il livello di importanza secondo la configurazione. |
| 3 | Sistema | Crea la notifica con descrizione dell'evento e collegamento all'oggetto (zona, intervento, segnalazione, richiesta). |
| 4 | Sistema | Inserisce la notifica nel centro notifiche del destinatario tra quelle non lette. |
| 5 | Utente | Visualizza l'avviso nell'applicazione. |

**Flussi alternativi**
- **A1 – Alta priorità.** Al passo 4, se la notifica è ad alta priorità (es. emergenza), il sistema la mette in evidenza nell'applicazione e la inoltra anche per email tramite la posta elettronica istituzionale.
- **A2 – Utente non collegato.** Al passo 5, se l'utente non è collegato, troverà la notifica al successivo accesso (UC-05 A2); le notifiche ad alta priorità gli arrivano comunque per email.

**Eccezioni**
- **E1 – Invio email non riuscito.** Nell'A1, se l'email non può essere inviata, il sistema registra l'errore, ritenta e mantiene la notifica in evidenza nell'applicazione.

---

## UC-86 – Consultare il centro notifiche
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-23

| | |
|---|---|
| **Obiettivo** | Rivedere tutte le notifiche ricevute. |
| **Precondizioni** | L'utente è autenticato come DEC o RUP. |
| **Postcondizioni** | Le notifiche consultate risultano lette. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-87 Aprire l'oggetto di una notifica; Filtrare le notifiche. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre il centro notifiche. |
| 2 | Sistema | Mostra le notifiche in ordine di importanza e data, distinguendo con icona e testo il livello di importanza e lo stato letta/non letta. |
| 3 | Utente | Filtra per livello di importanza, tipo di evento o stato, oppure segna una o più notifiche come lette. |
| 4 | Sistema | Aggiorna l'elenco e il numero di notifiche non lette. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna notifica.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-87 – Aprire l'oggetto di una notifica
**Attore principale:** DEC, RUP · **Attori secondari:** – · **RF collegati:** RF-23

| | |
|---|---|
| **Obiettivo** | Raggiungere direttamente la zona, l'intervento, la segnalazione o la richiesta a cui la notifica si riferisce. |
| **Precondizioni** | È visualizzata una notifica (UC-85 o UC-86). |
| **Postcondizioni** | È visualizzato l'oggetto a cui la notifica si riferisce; la notifica è letta. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-86). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona una notifica. |
| 2 | Sistema | Segna la notifica come letta e mostra l'oggetto collegato (es. UC-29, UC-41, UC-54, UC-59). |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Oggetto non più disponibile o non consentito.** Al passo 2, se l'oggetto è stato archiviato o non è accessibile al ruolo, il sistema lo segnala.

---

# RF-24 – Configurazione dei parametri

## UC-88 – Configurare il calcolo dello stato delle zone
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-24, RF-09

| | |
|---|---|
| **Obiettivo** | Adattare il calcolo dello stato alle regole concordate con il Comune. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | Pesi dei fattori, soglie di stato e limite dei dati non aggiornati sono aggiornati; lo stato delle zone è ricalcolato; la modifica è registrata con i valori precedenti. |
| **Use Case inclusi** | Verificare la coerenza dei parametri; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Simulare l'effetto della modifica. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la configurazione del calcolo dello stato delle zone. |
| 2 | Sistema | Mostra i pesi dei fattori, le soglie verde/giallo/rosso e il limite oltre il quale i dati sono considerati non aggiornati (valori iniziali in CLAR-12). |
| 3 | Amministratore | Modifica i valori. |
| 4 | Sistema | Verifica la coerenza (es. soglie crescenti, pesi nell'intervallo ammesso). |
| 5 | Amministratore | Conferma. |
| 6 | Sistema | Salva i parametri, ricalcola lo stato delle zone (UC-30) e registra la modifica. |

**Flussi alternativi**
- **A1 – Simulazione.** Al passo 5 l'amministratore richiede una simulazione; il sistema mostra quante zone cambierebbero stato senza salvare.
- **A2 – Ripristino.** L'amministratore ripristina una configurazione precedente dallo storico delle modifiche.

**Eccezioni**
- **E1 – Valori incoerenti.** Al passo 4 il sistema indica i valori non validi e torna al passo 3.

---

## UC-89 – Configurare tipologie, frequenze e finestre stagionali
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-24, RF-22, RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Definire le tipologie di zona e di elemento e le manutenzioni attese per ciascuna, da utilizzare per le zone e gli elementi non coperti da tempistiche contrattuali, e la tolleranza dal confine usata per assegnare gli elementi alle zone. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | Tipologie, frequenze e finestre stagionali sono aggiornate; le scadenze attese non contrattuali nel calendario e lo stato delle zone interessate sono ricalcolati; le scadenze generate dai contratti non cambiano; la modifica è registrata. |
| **Use Case inclusi** | Verificare la coerenza dei parametri. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la configurazione delle tipologie e delle manutenzioni attese. |
| 2 | Sistema | Mostra le tipologie di zona e di elemento con, per ciascun tipo di lavoro, frequenza attesa e finestra stagionale (es. ispezione periodica delle aree giochi non coperte da contratto). |
| 3 | Amministratore | Aggiunge una tipologia o modifica frequenze e finestre e conferma. |
| 4 | Sistema | Verifica i dati, salva, rigenera le scadenze attese, ricalcola lo stato delle zone interessate e registra la modifica. |

**Flussi alternativi**
- **A1 – Tipologia in uso.** Al passo 3, se si tenta di eliminare una tipologia assegnata a zone o elementi, il sistema lo impedisce e propone di disattivarla.
- **A2 – Tolleranza di assegnazione.** Al passo 3 l'amministratore modifica la tolleranza dal confine usata per l'assegnazione automatica degli elementi alle zone (inizialmente 2 metri, RF-06); il sistema la applica alle assegnazioni successive e registra la modifica.

**Eccezioni**
- **E1 – Dati non validi.** Al passo 4 (es. finestra con fine precedente all'inizio) il sistema lo segnala e torna al passo 3.

---

## UC-90 – Configurare i modelli di ordine
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-24, RF-18

| | |
|---|---|
| **Obiettivo** | Definire una sola volta, per ciascuna tipologia di lavoro, la forma dell'ordine da inviare alle ditte. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | Il modello è salvato e viene utilizzato per i nuovi ordini; gli ordini già inviati non cambiano; la modifica è registrata. |
| **Use Case inclusi** | Verificare la completezza del modello. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la configurazione dei modelli di ordine e seleziona una tipologia di lavoro. |
| 2 | Sistema | Mostra il modello con testo base, campi obbligatori e documenti da allegare. |
| 3 | Amministratore | Modifica il modello e conferma. |
| 4 | Sistema | Verifica che il modello contenga almeno i campi minimi (zona, contratto e voce di lavorazione, lavori, scadenza, riferimenti) e lo salva come nuova versione. |

**Flussi alternativi**
- **A1 – Nuovo modello.** Al passo 1 l'amministratore crea un modello per una tipologia che non ne ha, partendo dal modello generico.
- **A2 – Modello per i solleciti.** Al passo 1 l'amministratore seleziona il modello dei solleciti e ne modifica il testo base.

**Eccezioni**
- **E1 – Modello incompleto.** Al passo 4 il sistema indica i campi minimi mancanti.

---

## UC-91 – Configurare acquisizione segnalazioni e notifiche
**Attore principale:** Amministratore · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-24, RF-14, RF-15, RF-23

| | |
|---|---|
| **Obiettivo** | Impostare periodicità dell'acquisizione, intervallo entro cui la programmazione prevale, livelli di importanza delle notifiche, preavviso delle notifiche di scadenza e soglia oltre la quale un ritardo è notificato al RUP. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | I parametri sono aggiornati e si applicano dalle successive acquisizioni e notifiche; la modifica è registrata. |
| **Use Case inclusi** | Verificare la coerenza dei parametri. |
| **Use Case estesi** | Verificare il collegamento con il portale. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Richiede la configurazione dell'acquisizione delle segnalazioni e delle notifiche. |
| 2 | Sistema | Mostra periodo di acquisizione, intervallo di prevalenza della programmazione, per ogni tipo di evento il livello di importanza della notifica, il preavviso delle notifiche di scadenza e la soglia del ritardo significativo (valori iniziali in CLAR-12). |
| 3 | Amministratore | Modifica i valori e conferma. |
| 4 | Sistema | Verifica che il periodo di acquisizione non superi i sette giorni, salva i parametri e registra la modifica. |

**Flussi alternativi**
- **A1 – Verifica del collegamento.** Al passo 3 l'amministratore richiede di verificare il collegamento; il sistema interroga il portale delle segnalazioni e ne mostra l'esito.

**Eccezioni**
- **E1 – Periodo non ammesso.** Al passo 4, se il periodo supera i sette giorni, il sistema lo segnala e non salva.

---

## UC-92 – Spostare la scadenza di una lavorazione a corpo
**Attore principale:** DEC · **Attori secondari:** – · **RF collegati:** RF-24, RF-22, RF-25

| | |
|---|---|
| **Obiettivo** | Modificare la data di una singola scadenza di una lavorazione a corpo, solo quando il contratto lo consente ed entro il margine da esso previsto (es. anticipo della chiusura delle fontane per gelo precoce). |
| **Precondizioni** | Il DEC è autenticato; esiste una scadenza non ancora eseguita di una lavorazione a corpo il cui contratto prevede un margine di modifica (UC-95). |
| **Postcondizioni** | La scadenza ha la nuova data, con motivazione e data originaria conservate; calendario, dashboard e stato della zona sono aggiornati; la modifica è registrata. Le tempistiche del contratto non cambiano. |
| **Use Case inclusi** | Verificare i limiti del contratto. |
| **Use Case estesi** | UC-71 Sollecitare una ditta (per comunicare la nuova data). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | DEC | Seleziona una scadenza di una lavorazione a corpo e ne richiede lo spostamento. |
| 2 | Sistema | Mostra la data prevista, la tempistica contrattuale di riferimento e il margine di modifica previsto dal contratto. |
| 3 | DEC | Indica la nuova data e la motivazione e conferma. |
| 4 | Sistema | Verifica che la nuova data rientri nel margine previsto dal contratto. |
| 5 | Sistema | Salva la nuova data, conserva quella originaria, aggiorna calendario, dashboard e stato della zona e registra la modifica. |

**Flussi alternativi**
- **A1 – Più zone.** Al passo 1 il DEC seleziona la stessa lavorazione su più zone dello stesso lotto (es. chiusura di tutte le fontane del lotto); il sistema applica la nuova data a tutte le scadenze selezionate.

**Eccezioni**
- **E1 – Data fuori dal margine del contratto.** Al passo 4 il sistema segnala che la data non rientra nel margine previsto dal contratto e non salva la modifica.
- **E2 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.
- **E3 – Modifica non prevista dal contratto.** Al passo 1, se il contratto non prevede alcun margine di modifica per quella lavorazione, il sistema informa il DEC che la scadenza non è modificabile e lo Use Case termina.

---

# RF-25 – Anagrafica delle ditte e dei contratti

## UC-93 – Consultare ditte e contratti
**Attore principale:** RUP, DEC, Amministratore · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Conoscere le ditte incaricate dal Comune, i contratti attivi, i lotti e le lavorazioni comprese. |
| **Precondizioni** | L'utente è autenticato come DEC, RUP o amministratore. |
| **Postcondizioni** | È visualizzato l'elenco o il dettaglio di ditte e contratti. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare ditte e contratti; UC-94, UC-95, UC-96 (solo RUP). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede all'anagrafica di ditte e contratti. |
| 2 | Sistema | Mostra l'elenco dei contratti con tipo (servizio di manutenzione del verde, potature specializzate, lavori o manutenzioni straordinarie), lotto, ditta, periodo di validità, DEC di riferimento e stato (attivo, scaduto, disattivato). |
| 3 | Utente | Filtra per tipo, lotto o ditta e seleziona un contratto o una ditta. |
| 4 | Sistema | Per un contratto mostra zone coperte, lavorazioni a corpo con le tempistiche, lavorazioni a misura con le voci, eventuali varianti e interventi collegati; per una ditta mostra contatti, competenze, contratti, numero di solleciti e penali. |

**Flussi alternativi**
- **A1 – Vista per ditte.** Al passo 2 l'utente passa all'elenco delle ditte con ragione sociale, competenze e stato.

**Eccezioni**
- **E1 – Nessun contratto.** Al passo 2 il sistema indica che l'anagrafica è vuota.

---

## UC-94 – Inserire o modificare una ditta
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Registrare o aggiornare i dati di una ditta incaricata dal Comune. |
| **Precondizioni** | Il RUP è autenticato; dispone dei dati della ditta ricavati dalla documentazione di gara e contrattuale del Comune (CLAR-02). |
| **Postcondizioni** | La ditta è registrata o aggiornata e può essere associata ai contratti; l'operazione è registrata. |
| **Use Case inclusi** | Verificare l'unicità della ditta. |
| **Use Case estesi** | UC-95 Gestire i contratti. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Richiede l'inserimento di una nuova ditta o la modifica di una ditta esistente. |
| 2 | Sistema | Richiede ragione sociale, partita IVA, contatti (email per ordini e solleciti, telefono, referente) e competenze (tipologie di lavoro). |
| 3 | RUP | Compila i dati e conferma. |
| 4 | Sistema | Verifica i campi obbligatori e che non esista già una ditta con la stessa partita IVA. |
| 5 | Sistema | Salva la ditta e registra l'operazione. |

**Flussi alternativi**
- **A1 – Cambio dell'email di contatto.** Al passo 3, se cambia l'email per ordini e solleciti, il sistema la usa per i nuovi invii e continua a riconoscere anche l'indirizzo precedente per le risposte già in corso.

**Eccezioni**
- **E1 – Dati mancanti o ditta già presente.** Al passo 4 il sistema lo segnala e torna al passo 3.

---

## UC-95 – Gestire i contratti
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-25, RF-16, RF-17, RF-22

| | |
|---|---|
| **Obiettivo** | Registrare i contratti affidati dal Comune con lotto, zone, periodo, DEC di riferimento, lavorazioni a corpo (con tempistiche e margine di modifica) e a misura ed eventuali varianti. |
| **Precondizioni** | Il RUP è autenticato; la ditta è registrata (UC-94); è disponibile la documentazione contrattuale. |
| **Postcondizioni** | Il contratto è registrato; il sistema lo utilizza per individuare contratto e ditta dei nuovi interventi e genera nel calendario le scadenze delle lavorazioni a corpo per le zone coperte; l'operazione è registrata. |
| **Use Case inclusi** | Verificare sovrapposizioni tra contratti; Generare le scadenze delle lavorazioni a corpo. |
| **Use Case estesi** | Registrare una variante. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Richiede l'inserimento di un nuovo contratto. |
| 2 | Sistema | Richiede riferimento del contratto, tipo (servizio di manutenzione del verde, potature specializzate, lavori o manutenzioni straordinarie), ditta, lotto, data di inizio e di fine e DEC di riferimento. |
| 3 | RUP | Compila i dati generali e seleziona le zone coperte (per un contratto di lotto, tutte le zone del lotto). |
| 4 | RUP | Inserisce le lavorazioni a corpo con le tempistiche previste (frequenza o finestra entro cui eseguirle, es. chiusura fontane entro una data) e con l'eventuale margine entro cui il DEC può modificarne le scadenze, e le lavorazioni a misura con le relative voci. |
| 5 | Sistema | Verifica che le date siano coerenti e che la stessa lavorazione sulle stesse zone non sia già coperta da un altro contratto dello stesso tipo nello stesso periodo. |
| 6 | Sistema | Salva il contratto, genera le scadenze delle lavorazioni a corpo nel calendario e registra l'operazione. |

**Flussi alternativi**
- **A1 – Variante.** Al passo 1 il RUP seleziona un contratto esistente e richiede di registrare una variante, indicando le lavorazioni aggiunte o modificate e il riferimento alla richiesta accolta (UC-60); il sistema aggiorna il contratto conservando la versione precedente.
- **A2 – Modifica o chiusura anticipata.** Al passo 1 il RUP modifica i dati di un contratto esistente o ne anticipa la scadenza; il sistema aggiorna le scadenze future nel calendario.

**Eccezioni**
- **E1 – Contratti sovrapposti.** Al passo 5 il sistema mostra il contratto in conflitto e non salva finché i dati non vengono corretti.
- **E2 – Date non valide.** Al passo 5 il sistema lo segnala.
- **E3 – Zone di altri lotti.** Al passo 3, per un contratto di lotto, il sistema impedisce di selezionare zone appartenenti ad altri lotti.

---

## UC-96 – Disattivare una ditta o un contratto
**Attore principale:** RUP · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Escludere una ditta o un contratto dai nuovi interventi mantenendone lo storico. |
| **Precondizioni** | Il RUP è autenticato ed è selezionata una ditta o un contratto attivi. |
| **Postcondizioni** | La ditta o il contratto sono disattivati: non vengono più proposti per nuovi interventi, ma restano associati agli interventi registrati; per un contratto disattivato non vengono più generate scadenze a corpo; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | RUP | Richiede la disattivazione della ditta o del contratto. |
| 2 | Sistema | Chiede conferma e motivazione, segnalando gli eventuali interventi aperti e le scadenze future collegate. |
| 3 | RUP | Inserisce la motivazione e conferma. |
| 4 | Sistema | Disattiva la ditta o il contratto, rimuove dal calendario le scadenze a corpo future del contratto e registra l'operazione. |

**Flussi alternativi**
- **A1 – Riattivazione.** Per una ditta o un contratto disattivati il RUP ne richiede la riattivazione; il sistema li rende di nuovo utilizzabili e rigenera le scadenze a corpo future.
- **A2 – Disattivazione di una ditta con contratti attivi.** Al passo 2, se la ditta ha contratti attivi, il sistema propone di disattivare anche i contratti.

**Eccezioni**
- **E1 – Interventi aperti.** Al passo 2, se ci sono interventi non conclusi, il sistema lo segnala; gli interventi restano associati alla ditta e al contratto finché il DEC non li riclassifica (UC-55 A3).

---

# RF-26 – Registro delle azioni

## UC-97 – Consultare il registro delle azioni
**Attore principale:** RUP, Amministratore · **Attori secondari:** – · **RF collegati:** RF-26

| | |
|---|---|
| **Obiettivo** | Sapere chi ha fatto cosa e quando, per trasparenza e in caso di contestazioni con le ditte. |
| **Precondizioni** | L'utente è autenticato come RUP o amministratore. |
| **Postcondizioni** | Sono visualizzate le voci del registro; nessuna voce può essere modificata o cancellata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-98 Filtrare il registro; Esportare il registro. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede al registro delle azioni. |
| 2 | Sistema | Mostra le voci più recenti con data e ora, autore, tipo di azione e oggetto (zona, elemento, intervento, controllo, sollecito, penale, richiesta al RUP, segnalazione, contratto, account, configurazione). |
| 3 | Utente | Seleziona una voce. |
| 4 | Sistema | Mostra il dettaglio dell'azione, inclusi i valori precedenti e successivi quando applicabile, e il collegamento all'oggetto. |

**Flussi alternativi**
- **A1 – Dall'oggetto al registro.** Durante la consultazione di un oggetto (es. una zona) l'utente ne richiede la cronologia; il sistema mostra il registro già filtrato su quell'oggetto.
- **A2 – Operazioni tecniche dell'amministratore.** Al passo 2 il registro comprende anche le operazioni svolte dall'amministratore con l'accesso tecnico al sistema, contrassegnate come tali, così da distinguerle dalle azioni operative di DEC e RUP.

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-98 – Filtrare il registro
**Attore principale:** RUP, Amministratore · **Attori secondari:** – · **RF collegati:** RF-26

| | |
|---|---|
| **Obiettivo** | Restringere il registro alle azioni di interesse. |
| **Precondizioni** | È visualizzato il registro (UC-97). |
| **Postcondizioni** | Sono visualizzate solo le voci che soddisfano i filtri. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-97). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Imposta i filtri: autore, periodo, tipo di azione, oggetto. |
| 2 | Sistema | Mostra le voci corrispondenti con l'indicazione dei filtri attivi. |

**Flussi alternativi**
- **A1 – Esportazione.** Al passo 2 l'utente esporta le voci filtrate in forma tabellare; il sistema registra anche l'esportazione.

**Eccezioni**
- **E1 – Nessuna voce.** Al passo 2 il sistema mostra un messaggio informativo.