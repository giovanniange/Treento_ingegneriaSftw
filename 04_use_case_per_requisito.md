# 4. Use Case – derivazione dai requisiti funzionali

Per ogni requisito funzionale si individuano gli attori coinvolti, gli obiettivi che ciascun attore vuole raggiungere e gli Use Case che li realizzano. Gli identificatori UC-XX sono stabili e indipendenti dagli RF: uno stesso Use Case può contribuire a più requisiti (in quel caso è riportato con il rimando «vedi RF-XX»).

## Attori

| Attore | Tipo | Descrizione |
|---|---|---|
| Utente non autenticato | Umano | Membro del personale che non ha ancora effettuato l'accesso. |
| Personale comunale | Umano (astratto) | Generalizza Responsabile, Dirigente e Amministratore: rappresenta qualsiasi utente autenticato. |
| Responsabile | Umano | Gestisce operativamente zone, elementi, segnalazioni, interventi e verifiche. |
| Dirigente | Umano | Consulta in sola lettura, consulta indicatori e approva gli interventi soggetti ad approvazione. |
| Amministratore | Umano | Tecnico informatico che gestisce account, configurazione, ditte e importazioni. |
| Portale segnalazioni | Sistema esterno | Portale del Comune già in uso da cui provengono le segnalazioni dei cittadini. |
| Posta elettronica istituzionale | Sistema esterno | Casella del Comune usata per inviare richieste e ricevere risposte dalle ditte e per le email al personale. |
| Servizio meteorologico | Sistema esterno | Fornisce i dati meteo storici e le allerte su Trento. |
| Servizio cartografico | Sistema esterno | Fornisce cartografia comunale e basi cartografiche aperte. |

Non sono attori il modulo di assistenza basato su IA, il database e il registro delle azioni, perché sono componenti interni del sistema. Le ditte non sono attori: non interagiscono con Treento, ma con la posta elettronica istituzionale. Per le funzionalità periodiche (acquisizione segnalazioni, aggiornamento dello stato) l'attore principale è chi beneficia dell'operazione, cioè il Responsabile, come indicato nelle linee guida del corso; il «Tempo» non è modellato come attore.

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
| UC-03 | Recuperare la password | Utente non autenticato | Posta elettronica istituzionale | Ripristinare l'accesso dimenticando la password |
| UC-04 | Effettuare il logout | Personale comunale | – | Chiudere la sessione di lavoro |

## RF-02 – Funzionalità disponibili per ruolo

**Attori:** Personale comunale (principale) e, per specializzazione, Responsabile, Dirigente, Amministratore.

**Obiettivi:**
- Personale comunale: trovare all'accesso solo le funzioni del proprio ruolo.
- Dirigente: consultare tutte le informazioni operative senza poterle modificare.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-05 | Visualizzare la schermata iniziale del proprio ruolo («include» da UC-01) | Personale comunale | – | Avere a disposizione le funzioni previste per il ruolo |

Nota: RF-02 è un requisito trasversale; i permessi sono realizzati dall'insieme degli Use Case associati a ciascun attore (in particolare, per il Dirigente, dagli Use Case di sola consultazione di RF-07, RF-08, RF-12, RF-15, RF-19, RF-21, RF-22).

## RF-03 – Gestione degli account del personale

**Attori:** Amministratore (principale); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- Amministratore: dare accesso a un nuovo membro del personale; mantenere aggiornati dati e ruoli; togliere o restituire l'accesso.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-06 | Consultare gli account del personale | Amministratore | – | Avere l'elenco degli utenti con ruolo e stato |
| UC-07 | Creare un account | Amministratore | Posta elettronica istituzionale | Abilitare un nuovo utente con un ruolo |
| UC-08 | Modificare un account | Amministratore | – | Aggiornare dati o ruolo di un utente |
| UC-09 | Disattivare o riattivare un account | Amministratore | – | Togliere o restituire l'accesso mantenendo lo storico |

## RF-04 – Costruzione iniziale delle zone

**Attori:** Amministratore (principale); Servizio cartografico (secondario); Responsabile.

**Obiettivi:**
- Amministratore: ottenere una prima proposta di zone a partire dai dati disponibili.
- Responsabile: esaminare le zone proposte prima di validarle.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-10 | Caricare le fonti dei dati iniziali | Amministratore | Servizio cartografico | Rendere disponibili storico, censimento e cartografia |
| UC-11 | Generare la proposta di suddivisione in zone («include» UC-10) | Amministratore | Servizio cartografico | Ottenere zone candidate con perimetro e nome |
| UC-12 | Consultare le zone proposte | Responsabile | Servizio cartografico | Esaminare la bozza di suddivisione |

## RF-05 – Validazione e modifica delle zone

**Attori:** Responsabile (principale); Servizio cartografico (secondario).

**Obiettivi:**
- Responsabile: ottenere una suddivisione in zone corretta, coerente con l'organizzazione dei lavori, e renderla operativa.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-13 | Modificare una zona (Use Case generale) | Responsabile | Servizio cartografico | Correggere la suddivisione |
| UC-14 | Unire zone (specializza UC-13) | Responsabile | Servizio cartografico | Accorpare zone troppo piccole |
| UC-15 | Dividere una zona (specializza UC-13) | Responsabile | Servizio cartografico | Separare zone troppo grandi |
| UC-16 | Modificare il perimetro di una zona (specializza UC-13) | Responsabile | Servizio cartografico | Spostare un confine |
| UC-17 | Rinominare e classificare una zona (specializza UC-13) | Responsabile | – | Assegnare nome e tipologia |
| UC-18 | Approvare una zona | Responsabile | – | Rendere la zona operativa |

## RF-06 – Gestione degli elementi e assegnazione alle zone

**Attori:** Responsabile (principale).

**Obiettivi:**
- Responsabile: mantenere aggiornato l'inventario degli elementi; avere ogni elemento nella zona giusta; segnalare i problemi dei singoli elementi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-19 | Inserire un elemento | Responsabile | – | Aggiungere un elemento al patrimonio verde |
| UC-20 | Assegnare automaticamente un elemento a una zona («include» da UC-19) | Responsabile | – | Ottenere l'assegnazione secondo la regola a priorità |
| UC-21 | Modificare o rimuovere un elemento | Responsabile | – | Aggiornare dati, posizione o dismettere un elemento |
| UC-22 | Correggere l'assegnazione di un elemento | Responsabile | – | Spostare manualmente l'elemento in un'altra zona |
| UC-23 | Registrare un'anomalia su un elemento | Responsabile | – | Segnalare un problema (es. fontana guasta) |

## RF-07 – Mappa delle zone

**Attori:** Responsabile, Dirigente (principali); Servizio cartografico (secondario).

**Obiettivi:**
- Responsabile e Dirigente: avere una visione d'insieme dello stato del verde; individuare rapidamente le zone critiche e le emergenze; vedere in sintesi la situazione di una zona.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-24 | Visualizzare la mappa delle zone | Responsabile, Dirigente | Servizio cartografico | Vedere zone e stati su Trento |
| UC-25 | Filtrare la mappa («extend» UC-24) | Responsabile, Dirigente | – | Restringere per stato, quartiere, elemento, lavoro |
| UC-26 | Visualizzare gli elementi di una zona sulla mappa («extend» UC-24) | Responsabile, Dirigente | Servizio cartografico | Vedere i singoli elementi aumentando il dettaglio |
| UC-27 | Visualizzare la scheda sintetica di una zona («extend» UC-24) | Responsabile, Dirigente | – | Leggere composizione, stato, ultimi interventi, segnalazioni |

## RF-08 – Consultazione delle aree verdi

**Attori:** Responsabile, Dirigente (principali).

**Obiettivi:**
- Responsabile e Dirigente: trovare le zone per gravità, quartiere o data dell'ultimo intervento; consultare tutte le informazioni di una zona.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-28 | Consultare l'elenco delle zone | Responsabile, Dirigente | – | Avere l'elenco ordinabile delle zone |
| UC-29 | Consultare la scheda completa di una zona | Responsabile, Dirigente | – | Vedere consigli, composizione, storico e segnalazioni della zona |

## RF-09 – Calcolo dello stato delle zone

**Attori:** Responsabile (principale, beneficiario); Servizio meteorologico (secondario); Dirigente.

**Obiettivi:**
- Responsabile: avere uno stato delle zone sempre aggiornato e affidabile; capire perché una zona ha un certo stato.
- Dirigente: conoscere l'evoluzione dello stato delle zone nel tempo.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-30 | Aggiornare lo stato delle zone | Responsabile | Servizio meteorologico | Ricalcolare lo stato in base ai fattori |
| UC-31 | Consultare i fattori dello stato di una zona | Responsabile, Dirigente | – | Capire perché la zona ha quello stato |
| UC-32 | Consultare la storia degli stati di una zona | Responsabile, Dirigente | – | Vedere come è cambiata la zona nel tempo |

## RF-10 – Consigli di intervento

**Attori:** Responsabile (principale); Servizio meteorologico (secondario); Dirigente.

**Obiettivi:**
- Responsabile: sapere quali lavori fare, entro quando e con quale priorità; capire su quali dati si basa il consiglio per fidarsi o contraddirlo.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-33 | Consultare i consigli di intervento di una zona | Responsabile, Dirigente | Servizio meteorologico | Conoscere lavori, scadenza e gravità proposti |
| UC-34 | Consultare la motivazione di un consiglio («extend» UC-33) | Responsabile, Dirigente | – | Vedere motivazione e dati di supporto |

## RF-11 – Decisione sui consigli

**Attori:** Responsabile (principale).

**Obiettivi:**
- Responsabile: decidere in modo consapevole se e quando intervenire; lasciare traccia della decisione; contribuire a migliorare i consigli.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-35 | Decidere su un consiglio (Use Case generale) | Responsabile | – | Registrare una decisione sulla proposta |
| UC-36 | Avviare i lavori da un consiglio (specializza UC-35; «include» UC-55) | Responsabile | – | Trasformare il consiglio in intervento |
| UC-37 | Rimandare un consiglio (specializza UC-35) | Responsabile | – | Posticipare con motivazione e data di riesame |
| UC-38 | Dichiarare non necessario un intervento (specializza UC-35) | Responsabile | – | Scartare il consiglio con motivazione |
| UC-39 | Valutare l'utilità di un consiglio («extend» UC-35) | Responsabile | – | Esprimere un giudizio sul consiglio |

## RF-12 – Storico degli interventi

**Attori:** Responsabile, Dirigente (principali).

**Obiettivi:**
- Responsabile e Dirigente: ritrovare rapidamente gli interventi passati e i relativi costi; produrre riepiloghi.
- Responsabile: completare la documentazione di un intervento.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-40 | Ricercare gli interventi nello storico | Responsabile, Dirigente | – | Trovare interventi per zona, ditta, periodo, tipologia con totali |
| UC-41 | Consultare il dettaglio di un intervento | Responsabile, Dirigente | – | Vedere dati, costi, foto, documenti, persone coinvolte |
| UC-42 | Esportare lo storico («extend» UC-40) | Responsabile, Dirigente | – | Ottenere i risultati in forma tabellare o come documento |
| UC-43 | Allegare documenti e fotografie a un intervento | Responsabile | – | Completare la documentazione (preventivi, fatture, foto) |

## RF-13 – Importazione dei dati storici

**Attori:** Amministratore (principale).

**Obiettivi:**
- Amministratore: portare nel nuovo sistema i lavori già eseguiti, correttamente associati alle zone.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-44 | Importare i dati storici | Amministratore | – | Caricare i lavori passati nel formato dello storico |
| UC-45 | Correggere i record non associati («extend» UC-44) | Amministratore | – | Associare o normalizzare i record problematici |

## RF-14 – Acquisizione delle segnalazioni

**Attori:** Responsabile (principale, beneficiario); Portale segnalazioni (secondario).

**Obiettivi:**
- Responsabile: avere a disposizione le segnalazioni sul verde senza inserirle a mano; poter aggiornare subito le segnalazioni quando serve.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-46 | Acquisire le segnalazioni | Responsabile | Portale segnalazioni | Ricevere periodicamente le segnalazioni sul verde |
| UC-47 | Richiedere un'acquisizione immediata («include» UC-46) | Responsabile | Portale segnalazioni | Aggiornare le segnalazioni fuori dal ciclo |

## RF-15 – Gestione e classificazione delle segnalazioni

**Attori:** Responsabile (principale); Dirigente (consultazione).

**Obiettivi:**
- Responsabile: sapere quali problemi segnalano i cittadini e dove; non gestire più volte lo stesso problema; collegare le segnalazioni ai lavori che le risolvono; reagire subito alle emergenze.
- Dirigente: consultare le segnalazioni e il loro esito.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-48 | Consultare le segnalazioni | Responsabile, Dirigente | – | Vedere segnalazioni per zona, stato, tipologia, urgenza |
| UC-49 | Prendere in carico una segnalazione | Responsabile | – | Indicare che la segnalazione è in gestione |
| UC-50 | Correggere la classificazione di una segnalazione | Responsabile | – | Modificare zona, tipologia o urgenza stimate |
| UC-51 | Gestire un gruppo di segnalazioni duplicate | Responsabile | – | Confermare, separare o unire segnalazioni sullo stesso problema |
| UC-52 | Collegare una segnalazione a un intervento | Responsabile | – | Associare la segnalazione al lavoro che la risolve |
| UC-53 | Chiudere una segnalazione | Responsabile | – | Concludere la gestione della segnalazione |
| UC-54 | Gestire un'emergenza | Responsabile | – | Valutare l'emergenza e decidere come intervenire |

## RF-16 – Creazione di un intervento

**Attori:** Responsabile (principale).

**Obiettivi:**
- Responsabile: avviare un lavoro su una zona o su elementi specifici, sia su proposta del sistema sia per decisione propria.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-55 | Creare un intervento (Use Case generale) | Responsabile | – | Registrare un nuovo lavoro con tipo, scadenza e stato |
| UC-56 | Creare un intervento manualmente (specializza UC-55) | Responsabile | – | Avviare un lavoro non proposto dal sistema |
| UC-57 | Creare un intervento urgente da un'emergenza (specializza UC-55; «extend» UC-54) | Responsabile | – | Intervenire subito su un'emergenza |
| UC-36 | Avviare i lavori da un consiglio (vedi RF-11; «include» UC-55) | Responsabile | – | Trasformare un consiglio in intervento |

## RF-17 – Approvazione degli interventi

**Attori:** Dirigente (principale); Responsabile.

**Obiettivi:**
- Dirigente: controllare gli interventi che superano le condizioni stabilite prima che vengano avviati.
- Responsabile: ottenere l'autorizzazione necessaria all'invio della richiesta.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-58 | Sottoporre una richiesta ad approvazione («extend» UC-62) | Responsabile | – | Inoltrare al dirigente una richiesta soggetta ad approvazione |
| UC-59 | Consultare le richieste in attesa di approvazione | Dirigente | – | Sapere cosa deve approvare |
| UC-60 | Approvare una richiesta di intervento | Dirigente | – | Autorizzare l'invio alla ditta |
| UC-61 | Respingere una richiesta di intervento | Dirigente | – | Bloccare l'invio indicando la motivazione |

## RF-18 – Preparazione e invio della richiesta alla ditta

**Attori:** Responsabile (principale); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- Responsabile: preparare rapidamente una richiesta completa e conforme al modello del Comune; scegliere la ditta competente; inviarla dal canale ufficiale.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-62 | Preparare una richiesta alla ditta | Responsabile | – | Ottenere una richiesta precompilata e completa |
| UC-63 | Selezionare la ditta («include» da UC-62) | Responsabile | – | Scegliere tra le ditte competenti e con contratto attivo |
| UC-64 | Compilare la richiesta con il supporto del sistema («include» da UC-62) | Responsabile | – | Verificare e modificare lavorazioni e descrizione proposte |
| UC-65 | Inviare la richiesta alla ditta | Responsabile | Posta elettronica istituzionale | Trasmettere la richiesta confermata |

## RF-19 – Corrispondenza e avanzamento dell'intervento

**Attori:** Responsabile (principale); Posta elettronica istituzionale (principale per la ricezione, secondario per l'invio); Dirigente (consultazione).

**Obiettivi:**
- Responsabile: avere in un unico punto tutta la corrispondenza di un lavoro; sapere a che punto è ogni intervento; sollecitare le ditte in ritardo.
- Posta elettronica istituzionale: consegnare al sistema le risposte delle ditte.
- Dirigente: conoscere l'avanzamento dei lavori.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-66 | Ricevere una risposta della ditta | Posta elettronica istituzionale | – | Collegare la risposta all'intervento corrispondente |
| UC-67 | Consultare la corrispondenza di un intervento | Responsabile, Dirigente | – | Leggere richieste e risposte di un lavoro |
| UC-68 | Associare manualmente una risposta a un intervento | Responsabile | – | Collegare le risposte non riconosciute |
| UC-69 | Aggiornare lo stato di un intervento | Responsabile | – | Registrare accettazione, inizio, conclusione |
| UC-70 | Sollecitare una ditta | Responsabile | Posta elettronica istituzionale | Sollecitare un lavoro in ritardo o respinto |

## RF-20 – Verifica di fine lavori

**Attori:** Responsabile (principale).

**Obiettivi:**
- Responsabile: accertare che il lavoro sia stato eseguito correttamente prima di considerarlo chiuso; documentare l'esito; far correggere i lavori non conformi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-71 | Consultare gli interventi in attesa di verifica | Responsabile | – | Sapere quali lavori verificare |
| UC-72 | Registrare l'esito della verifica (Use Case generale) | Responsabile | – | Documentare il controllo con foto e note |
| UC-73 | Approvare i lavori (specializza UC-72) | Responsabile | – | Chiudere l'intervento e riportare la zona allo stato aggiornato |
| UC-74 | Approvare i lavori con riserva (specializza UC-72) | Responsabile | – | Chiudere l'intervento annotando la riserva |
| UC-75 | Respingere i lavori (specializza UC-72; «extend»: UC-70) | Responsabile | – | Riaprire l'intervento indicando le correzioni |

## RF-21 – Dashboard lavori e indicatori

**Attori:** Responsabile, Dirigente (principali).

**Obiettivi:**
- Responsabile: avere sotto controllo i lavori, soprattutto quelli in ritardo.
- Dirigente: disporre di indicatori affidabili per controllo e rendicontazione; valutare la qualità dei consigli del sistema.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-76 | Consultare la dashboard lavori | Responsabile, Dirigente | – | Vedere elenco e stato dei lavori, ritardi evidenziati |
| UC-77 | Consultare gli indicatori | Responsabile, Dirigente | – | Leggere tempi, spese, ditte, stati, qualità dei consigli |
| UC-78 | Filtrare gli indicatori («extend» UC-77) | Responsabile, Dirigente | – | Restringere per periodo, zona e ditta |

## RF-22 – Calendario della manutenzione

**Attori:** Responsabile (principale); Dirigente (consultazione).

**Obiettivi:**
- Responsabile: pianificare i lavori; non dimenticare le attività stagionali; evitare sovrapposizioni.
- Dirigente: conoscere il carico di lavoro e la spesa prevista per periodo.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-79 | Consultare il calendario della manutenzione | Responsabile, Dirigente | – | Vedere lavori programmati e attività ricorrenti |
| UC-80 | Pianificare un intervento nel calendario | Responsabile | – | Fissare il periodo di esecuzione di un lavoro |
| UC-81 | Consultare le sovrapposizioni («extend» UC-79) | Responsabile | – | Individuare lavori in conflitto nella stessa zona |
| UC-82 | Consultare carico di lavoro e spesa prevista | Responsabile, Dirigente | – | Valutare il lavoro e la spesa di un periodo |

## RF-23 – Notifiche e scadenze

**Attori:** Responsabile, Dirigente (principali); Posta elettronica istituzionale (secondario).

**Obiettivi:**
- Responsabile e Dirigente: essere avvisati di ciò che richiede attenzione, distinguendo ciò che è urgente da ciò che non lo è.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-83 | Ricevere una notifica | Responsabile, Dirigente | Posta elettronica istituzionale | Essere avvisato di un evento (in app e, se alta priorità, per email) |
| UC-84 | Consultare il centro notifiche | Responsabile, Dirigente | – | Rivedere tutte le notifiche ricevute |
| UC-85 | Aprire l'oggetto di una notifica («extend» UC-84) | Responsabile, Dirigente | – | Raggiungere direttamente zona, intervento o segnalazione |

## RF-24 – Configurazione dei parametri

**Attori:** Amministratore (principale); Responsabile.

**Obiettivi:**
- Amministratore: adattare il sistema alle regole stabilite con il Comune.
- Responsabile: adeguare alcuni parametri operativi senza dover passare dall'amministratore.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-86 | Configurare il calcolo dello stato delle zone | Amministratore | – | Impostare pesi, soglie e limite dei dati non aggiornati |
| UC-87 | Configurare tipologie, frequenze e finestre stagionali | Amministratore | – | Definire le manutenzioni attese |
| UC-88 | Configurare i modelli di richiesta | Amministratore | – | Definire campi, allegati e passaggi di approvazione |
| UC-89 | Configurare acquisizione segnalazioni e notifiche | Amministratore | – | Impostare periodo, intervallo di prevalenza, livelli di notifica |
| UC-90 | Modificare i parametri operativi consentiti | Responsabile | – | Aggiornare i parametri a lui consentiti (CLAR-03) |

## RF-25 – Anagrafica delle ditte

**Attori:** Amministratore (principale); Responsabile (consultazione).

**Obiettivi:**
- Amministratore: mantenere aggiornato l'elenco delle ditte incaricate, con competenze e contratti.
- Responsabile: conoscere le ditte e i contratti attivi.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-91 | Consultare l'anagrafica delle ditte | Responsabile, Amministratore | – | Vedere ditte, contatti, competenze, contratti |
| UC-92 | Inserire o modificare una ditta | Amministratore | – | Registrare dati, contatti e competenze |
| UC-93 | Gestire i contratti di una ditta | Amministratore | – | Associare appalti, zone e periodo di validità |
| UC-94 | Disattivare una ditta | Amministratore | – | Escluderla dalle nuove richieste mantenendo lo storico |

## RF-26 – Registro delle azioni

**Attori:** Dirigente, Amministratore (principali).

**Obiettivi:**
- Dirigente e Amministratore: sapere chi ha fatto cosa e quando, per trasparenza e in caso di contestazioni.

| ID | Use Case | Attore principale | Attori secondari | Obiettivo |
|---|---|---|---|---|
| UC-95 | Consultare il registro delle azioni | Dirigente, Amministratore | – | Ricostruire le azioni svolte |
| UC-96 | Filtrare il registro («extend» UC-95) | Dirigente, Amministratore | – | Restringere per autore, periodo, tipo di azione, oggetto |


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
| **Postcondizioni** | L'utente è autenticato, la sessione è avviata e il sistema mostra la schermata iniziale del suo ruolo. L'accesso è registrato nel registro delle azioni. |
| **Use Case inclusi** | Verificare le credenziali; Verificare lo stato dell'account; UC-05 Visualizzare la schermata iniziale del proprio ruolo. |
| **Use Case estesi** | UC-02 Cambiare la password temporanea; UC-03 Recuperare la password. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre l'indirizzo di Treento dal browser. |
| 2 | Sistema | Mostra la schermata di accesso con i campi nome utente e password e il collegamento «Password dimenticata». |
| 3 | Utente | Inserisce nome utente e password e preme «Accedi». |
| 4 | Sistema | Verifica che le credenziali siano corrette. |
| 5 | Sistema | Verifica che l'account sia attivo e non bloccato. |
| 6 | Sistema | Riconosce il ruolo associato all'account e avvia la sessione. |
| 7 | Sistema | Mostra la schermata iniziale del ruolo (UC-05). |

**Flussi alternativi**
- **A1 – Primo accesso con password temporanea.** Al passo 6, se la password utilizzata è temporanea, il sistema avvia UC-02; al termine prosegue dal passo 7.
- **A2 – Password dimenticata.** Al passo 3 l'utente seleziona «Password dimenticata»; si avvia UC-03 e lo Use Case termina.

**Eccezioni**
- **E1 – Credenziali errate.** Al passo 4, se nome utente o password non sono corretti, il sistema mostra un messaggio di errore generico (senza indicare quale dato è errato), registra il tentativo fallito e torna al passo 2.
- **E2 – Account bloccato per troppi tentativi.** Al passo 4, se si raggiunge il numero massimo di tentativi consecutivi falliti (RNF-07), il sistema blocca temporaneamente l'account e informa l'utente. Lo Use Case termina.
- **E3 – Account disattivato.** Al passo 5, se l'account è disattivato, il sistema nega l'accesso e informa l'utente di rivolgersi all'amministratore. Lo Use Case termina.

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
| 5 | Sistema | Restituisce il controllo a UC-01, che prosegue mostrando la schermata iniziale. |

**Flussi alternativi**
- **A1 – Interruzione.** Se l'utente chiude la schermata senza completare il cambio, l'accesso non viene completato; al successivo login il sistema richiede di nuovo il cambio password.

**Eccezioni**
- **E1 – Password non conforme.** Al passo 3, se la password non rispetta i requisiti o le due password non coincidono, il sistema indica il motivo e torna al passo 2.
- **E2 – Errore di salvataggio.** Al passo 4, se il sistema non riesce a salvare la password, mostra un messaggio di errore e la password temporanea resta valida.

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
| 1 | Utente | Seleziona «Password dimenticata» nella schermata di accesso. |
| 2 | Sistema | Chiede l'indirizzo email associato all'account. |
| 3 | Utente | Inserisce l'indirizzo email e conferma. |
| 4 | Sistema | Se l'indirizzo corrisponde a un account attivo, invia tramite la posta elettronica istituzionale un collegamento di ripristino con validità limitata. |
| 5 | Sistema | Mostra un messaggio che conferma l'invio, senza rivelare se l'indirizzo è registrato. |
| 6 | Utente | Apre il collegamento ricevuto. |
| 7 | Sistema | Mostra la schermata per la nuova password. |
| 8 | Utente | Inserisce e conferma la nuova password. |
| 9 | Sistema | Verifica i requisiti, salva la nuova password, invalida il collegamento e mostra la schermata di accesso. |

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
| 1 | Utente | Seleziona «Esci» dal menu. |
| 2 | Sistema | Se ci sono modifiche non salvate, chiede conferma. |
| 3 | Utente | Conferma l'uscita. |
| 4 | Sistema | Chiude la sessione e mostra la schermata di accesso. |

**Flussi alternativi**
- **A1 – Uscita annullata.** Al passo 3 l'utente annulla; il sistema mantiene la sessione e la schermata corrente.
- **A2 – Scadenza per inattività.** Se l'utente resta inattivo oltre il limite previsto (RNF-07), il sistema chiude automaticamente la sessione e alla successiva azione mostra la schermata di accesso con un messaggio informativo.

**Eccezioni**
- – 

---

# RF-02 – Funzionalità disponibili per ruolo

## UC-05 – Visualizzare la schermata iniziale del proprio ruolo
**Attore principale:** Personale comunale (Responsabile, Dirigente, Amministratore) · **Attori secondari:** – · **RF collegati:** RF-02, RF-07

| | |
|---|---|
| **Obiettivo** | Avere a disposizione, dopo l'accesso, solo le funzionalità previste per il proprio ruolo. |
| **Precondizioni** | L'utente si è autenticato con successo (UC-01). |
| **Postcondizioni** | È visualizzata la schermata iniziale del ruolo con il menu delle sole funzioni consentite. |
| **Use Case inclusi** | Determinare i permessi del ruolo. |
| **Use Case estesi** | – (incluso in UC-01). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Determina i permessi associati al ruolo dell'utente. |
| 2 | Sistema | Compone il menu con le sole funzionalità consentite. |
| 3 | Sistema | Mostra la schermata iniziale del ruolo: per Responsabile e Dirigente la mappa delle zone (UC-24) con il riepilogo delle notifiche; per l'Amministratore il pannello di amministrazione. |
| 4 | Utente | Sceglie la funzionalità da utilizzare dal menu. |

**Flussi alternativi**
- **A1 – Dirigente.** Al passo 2, per il Dirigente il sistema mostra le sezioni operative in modalità di sola consultazione (senza comandi di creazione, modifica o invio) e aggiunge le sezioni «Approvazioni» e «Registro delle azioni».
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
| 1 | Amministratore | Accede alla sezione «Gestione account». |
| 2 | Sistema | Mostra l'elenco degli account con nome, cognome, email, ruolo, stato (attivo, disattivato, bloccato) e data dell'ultimo accesso. |
| 3 | Amministratore | Seleziona un account. |
| 4 | Sistema | Mostra il dettaglio dell'account con i comandi disponibili. |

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
| **Precondizioni** | L'amministratore è autenticato; la persona non possiede già un account. |
| **Postcondizioni** | L'account è creato e attivo con il ruolo assegnato; all'indirizzo email è stata inviata la password temporanea; l'operazione è registrata. |
| **Use Case inclusi** | Verificare l'unicità dell'email; Generare e inviare la password temporanea. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Nuovo account». |
| 2 | Sistema | Mostra il modulo con nome, cognome, email istituzionale e ruolo (Responsabile, Dirigente, Amministratore). |
| 3 | Amministratore | Compila i campi e conferma. |
| 4 | Sistema | Verifica che i campi obbligatori siano compilati e che l'email non sia già associata a un altro account. |
| 5 | Sistema | Crea l'account, genera una password temporanea e la invia all'indirizzo indicato tramite la posta elettronica istituzionale. |
| 6 | Sistema | Registra l'operazione e conferma la creazione mostrando l'account nell'elenco. |

**Flussi alternativi**
- **A1 – Annullamento.** Al passo 3 l'amministratore annulla; nessun account viene creato.

**Eccezioni**
- **E1 – Campi mancanti o non validi.** Al passo 4 il sistema evidenzia i campi da correggere e torna al passo 3.
- **E2 – Email già registrata.** Al passo 4 il sistema segnala che esiste già un account con quell'email e non lo crea.
- **E3 – Invio della password non riuscito.** Al passo 5, se l'email non può essere inviata, l'account viene creato ma il sistema lo segnala e consente di ripetere l'invio dal dettaglio dell'account.

---

## UC-08 – Modificare un account
**Attore principale:** Amministratore · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-03

| | |
|---|---|
| **Obiettivo** | Aggiornare i dati o il ruolo di un utente. |
| **Precondizioni** | L'amministratore è autenticato e ha selezionato un account (UC-06). |
| **Postcondizioni** | I dati dell'account sono aggiornati; un cambio di ruolo ha effetto dal successivo accesso dell'utente; l'operazione è registrata con i valori precedenti. |
| **Use Case inclusi** | Verificare l'unicità dell'email. |
| **Use Case estesi** | Reimpostare la password temporanea. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Modifica» nel dettaglio dell'account. |
| 2 | Sistema | Mostra i dati modificabili (nome, cognome, email, ruolo). |
| 3 | Amministratore | Modifica i dati e conferma. |
| 4 | Sistema | Verifica i dati e l'unicità dell'email. |
| 5 | Sistema | Salva le modifiche, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Reimpostazione della password.** Al passo 1 l'amministratore seleziona «Reimposta password»; il sistema genera una nuova password temporanea, la invia all'utente e invalida quella precedente.
- **A2 – Modifica del proprio account.** Se l'amministratore tenta di togliere a sé stesso il ruolo di amministratore ed è l'unico amministratore attivo, il sistema impedisce l'operazione e lo segnala.

**Eccezioni**
- **E1 – Dati non validi o email già in uso.** Al passo 4 il sistema evidenzia l'errore e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 5 il sistema mostra un messaggio di errore; i dati restano invariati.

---

## UC-09 – Disattivare o riattivare un account
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-03, RF-26

| | |
|---|---|
| **Obiettivo** | Togliere o restituire l'accesso a un utente mantenendo la storia delle sue azioni. |
| **Precondizioni** | L'amministratore è autenticato e ha selezionato un account (UC-06). |
| **Postcondizioni** | L'account è disattivato (l'utente non può più accedere e le sessioni aperte sono chiuse) o riattivato; le azioni registrate in precedenza restano consultabili; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Disattiva» nel dettaglio di un account attivo. |
| 2 | Sistema | Chiede conferma e la motivazione della disattivazione. |
| 3 | Amministratore | Inserisce la motivazione e conferma. |
| 4 | Sistema | Disattiva l'account, chiude le eventuali sessioni aperte, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Riattivazione.** Al passo 1, su un account disattivato o bloccato, l'amministratore seleziona «Riattiva»; il sistema riattiva l'account, gli assegna una nuova password temporanea e la invia all'utente.
- **A2 – Interventi in carico.** Al passo 2, se l'utente è indicato come referente di interventi aperti, il sistema lo segnala, affinché i referenti vengano aggiornati.

**Eccezioni**
- **E1 – Ultimo amministratore.** Se l'account è l'unico amministratore attivo, il sistema impedisce la disattivazione.
- **E2 – Errore di salvataggio.** Al passo 4 il sistema mostra un messaggio di errore e lo stato dell'account resta invariato.

---

# RF-04 – Costruzione iniziale delle zone

## UC-10 – Caricare le fonti dei dati iniziali
**Attore principale:** Amministratore · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04

| | |
|---|---|
| **Obiettivo** | Rendere disponibili al sistema le fonti necessarie per proporre le zone: storico dei lavori, eventuale censimento del verde, cartografia. |
| **Precondizioni** | L'amministratore è autenticato e dispone dei file forniti dal Comune (CLAR-05, CLAR-06). |
| **Postcondizioni** | Le fonti sono caricate e validate; il sistema indica quali fonti sono disponibili e con quale completezza. |
| **Use Case inclusi** | Verificare il formato delle fonti; Acquisire la cartografia. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede alla sezione «Costruzione zone» e seleziona «Carica fonti». |
| 2 | Sistema | Mostra le tipologie di fonte previste: storico dei lavori, censimento degli elementi, cartografia comunale. |
| 3 | Amministratore | Carica i file disponibili per ciascuna tipologia. |
| 4 | Sistema | Verifica il formato e il contenuto minimo di ciascun file. |
| 5 | Sistema | Acquisisce dal servizio cartografico le basi cartografiche aperte (parchi, giardini, strade, piazze) relative al territorio comunale. |
| 6 | Sistema | Mostra un riepilogo delle fonti caricate con numero di record e completezza. |

**Flussi alternativi**
- **A1 – Censimento non disponibile.** Al passo 3 l'amministratore indica che il censimento non esiste; il sistema prosegue e segnala nel riepilogo che le zone avranno una composizione sintetica.

**Eccezioni**
- **E1 – File non valido.** Al passo 4, se un file ha un formato non riconosciuto o è privo dei dati minimi, il sistema lo scarta indicandone il motivo; gli altri file restano caricati.
- **E2 – Servizio cartografico non raggiungibile.** Al passo 5 il sistema segnala l'errore e consente di ripetere l'acquisizione in un secondo momento.

---

## UC-11 – Generare la proposta di suddivisione in zone
**Attore principale:** Amministratore · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04, RF-06

| | |
|---|---|
| **Obiettivo** | Ottenere una prima suddivisione del verde in zone candidate, con perimetro, nome e composizione. |
| **Precondizioni** | Le fonti sono state caricate (UC-10); almeno la cartografia è disponibile. |
| **Postcondizioni** | Esiste un insieme di zone in stato «proposta», non ancora operative, consultabili dal responsabile; l'operazione è registrata. |
| **Use Case inclusi** | UC-10 Caricare le fonti dei dati iniziali; Individuare le aree delimitate; Raggruppare gli elementi puntuali; Proporre il nome delle zone; UC-20 Assegnare automaticamente un elemento a una zona. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Genera proposta di zone». |
| 2 | Sistema | Individua le aree verdi già delimitate in cartografia e le trasforma in zone candidate con il loro perimetro. |
| 3 | Sistema | Raggruppa gli elementi puntuali (es. alberate) per prossimità e per appartenenza alla stessa via o piazza, creando ulteriori zone candidate. |
| 4 | Sistema | Propone per ogni zona un nome derivato dal toponimo della via, del parco o della piazza. |
| 5 | Sistema | Assegna gli elementi censiti alle zone secondo la regola a priorità (UC-20) e ricostruisce dallo storico l'elenco delle aree oggetto di manutenzione. |
| 6 | Sistema | Mostra il riepilogo della proposta (numero di zone, elementi assegnati, zone senza elementi) e la rende consultabile al responsabile. |
| 7 | Sistema | Notifica al responsabile che la proposta è pronta per la validazione. |

**Flussi alternativi**
- **A1 – Assenza di censimento.** Al passo 5, se non esistono elementi censiti, il sistema crea zone con il solo perimetro e una composizione sintetica stimata dallo storico (es. numero approssimativo di alberi), segnalandola come da completare.
- **A2 – Proposta già esistente.** Al passo 1, se esiste una proposta non ancora validata, il sistema chiede se sostituirla; le zone già approvate non vengono modificate.

**Eccezioni**
- **E1 – Fonti insufficienti.** Al passo 2, se manca la cartografia, il sistema non genera la proposta e indica le fonti mancanti.
- **E2 – Errore di elaborazione.** Se l'elaborazione si interrompe, il sistema annulla la proposta parziale e mostra un messaggio di errore.

---

## UC-12 – Consultare le zone proposte
**Attore principale:** Responsabile · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-04, RF-05

| | |
|---|---|
| **Obiettivo** | Esaminare la bozza di suddivisione prima di validarla. |
| **Precondizioni** | Il responsabile è autenticato; esiste almeno una zona in stato «proposta». |
| **Postcondizioni** | Il responsabile ha visualizzato le zone proposte; nessun dato è modificato. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-13 Modificare una zona; UC-18 Approvare una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Accede alla sezione «Validazione zone». |
| 2 | Sistema | Mostra la mappa con le zone proposte, distinte da quelle già approvate, e il relativo elenco. |
| 3 | Responsabile | Seleziona una zona proposta. |
| 4 | Sistema | Mostra perimetro, nome proposto, elementi assegnati o composizione sintetica, fonti da cui deriva e lavori storici associati. |

**Flussi alternativi**
- **A1 – Filtro delle zone da completare.** Al passo 2 il responsabile filtra le zone con composizione sintetica o senza elementi; il sistema aggiorna mappa ed elenco.

**Eccezioni**
- **E1 – Nessuna zona da validare.** Al passo 2, se non ci sono zone proposte, il sistema lo comunica.
- **E2 – Cartografia non disponibile.** Se la base cartografica non può essere caricata, il sistema mostra l'elenco delle zone senza mappa e segnala il problema.

---

# RF-05 – Validazione e modifica delle zone

## UC-13 – Modificare una zona
**Attore principale:** Responsabile · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-26

Use Case generale, specializzato da UC-14, UC-15, UC-16 e UC-17, che ne ereditano precondizioni, postcondizioni ed eccezioni.

| | |
|---|---|
| **Obiettivo** | Correggere la suddivisione in zone affinché rispecchi l'organizzazione reale della manutenzione. |
| **Precondizioni** | Il responsabile è autenticato e ha selezionato una zona (proposta o approvata). |
| **Postcondizioni** | La zona risulta modificata; gli elementi coinvolti sono riassegnati; per una zona già approvata lo stato viene ricalcolato; la modifica è registrata con autore, data e valori precedenti. |
| **Use Case inclusi** | Registrare la modifica della zona; UC-20 Assegnare automaticamente un elemento a una zona (per gli elementi interessati). |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona una zona e sceglie «Modifica». |
| 2 | Sistema | Mostra gli strumenti di modifica: unire, dividere, modificare perimetro, rinominare e classificare. |
| 3 | Responsabile | Sceglie il tipo di modifica ed esegue l'operazione (vedi UC-14…UC-17). |
| 4 | Sistema | Mostra un'anteprima con gli effetti (elementi spostati, interventi e segnalazioni collegati). |
| 5 | Responsabile | Conferma. |
| 6 | Sistema | Applica la modifica, riassegna gli elementi, registra l'operazione e conferma. |

**Flussi alternativi**
- **A1 – Annullamento.** Ai passi 3–5 il responsabile annulla; la zona resta invariata.

**Eccezioni**
- **E1 – Geometria non valida.** Al passo 4, se il perimetro risultante si sovrappone a un'altra zona o non è chiuso, il sistema lo segnala e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 6 il sistema mostra un messaggio di errore e annulla l'intera modifica.

---

## UC-14 – Unire zone
**Attore principale:** Responsabile · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05

| | |
|---|---|
| **Obiettivo** | Accorpare due o più zone confinanti troppo piccole in un'unica zona. |
| **Precondizioni** | Quelle di UC-13; sono selezionate almeno due zone confinanti. |
| **Postcondizioni** | Esiste una sola zona con perimetro unito, elementi, storico e segnalazioni di tutte le zone di origine; le zone di origine sono archiviate e la loro storia resta consultabile. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona sulla mappa due o più zone confinanti e sceglie «Unisci». |
| 2 | Sistema | Calcola il perimetro unito e chiede nome e tipologia della nuova zona, proponendo quelli della zona più estesa. |
| 3 | Responsabile | Conferma o modifica nome e tipologia. |
| 4 | Sistema | Mostra l'anteprima con elementi, interventi e segnalazioni che confluiranno nella nuova zona. |
| 5 | Responsabile | Conferma l'unione. |
| 6 | Sistema | Crea la zona unita, sposta elementi e collegamenti, archivia le zone di origine e registra l'operazione. |

**Flussi alternativi**
- **A1 – Tipologie diverse.** Al passo 2, se le zone hanno tipologie diverse, il sistema lo segnala e chiede di scegliere la tipologia della zona risultante.

**Eccezioni**
- **E1 – Zone non confinanti.** Al passo 2 il sistema segnala che le zone non sono confinanti e non procede.
- **E2 – Contratti diversi.** Al passo 4, se le zone sono coperte da contratti di manutenzione diversi, il sistema lo segnala e chiede una conferma esplicita.

---

## UC-15 – Dividere una zona
**Attore principale:** Responsabile · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Separare una zona troppo grande in due o più zone. |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Esistono le nuove zone con i rispettivi perimetri ed elementi; lo storico della zona originaria resta associato a essa (archiviata) e consultabile dalle nuove zone. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona una zona e sceglie «Dividi». |
| 2 | Sistema | Permette di tracciare sulla mappa una o più linee di divisione. |
| 3 | Responsabile | Traccia le linee di divisione. |
| 4 | Sistema | Calcola le nuove zone, assegna a ciascuna gli elementi che vi ricadono (UC-20) e propone un nome per ognuna. |
| 5 | Responsabile | Verifica e modifica nomi e tipologie, poi conferma. |
| 6 | Sistema | Crea le nuove zone, archivia quella originaria, redistribuisce le segnalazioni aperte in base alla posizione e registra l'operazione. |

**Flussi alternativi**
- **A1 – Interventi aperti sulla zona.** Al passo 4, se sulla zona ci sono interventi non conclusi, il sistema chiede a quale nuova zona associarli.

**Eccezioni**
- **E1 – Linea di divisione non valida.** Al passo 4, se la linea non divide la zona in parti chiuse, il sistema lo segnala e torna al passo 3.

---

## UC-16 – Modificare il perimetro di una zona
**Attore principale:** Responsabile · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Spostare un confine per far coincidere la zona con l'area effettivamente gestita. |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Il perimetro è aggiornato; gli elementi entrati o usciti dal perimetro sono riassegnati; le zone confinanti interessate sono aggiornate. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona una zona e sceglie «Modifica perimetro». |
| 2 | Sistema | Mostra il perimetro con i punti modificabili. |
| 3 | Responsabile | Sposta, aggiunge o rimuove punti del perimetro. |
| 4 | Sistema | Mostra l'anteprima degli elementi che cambierebbero zona. |
| 5 | Responsabile | Conferma. |
| 6 | Sistema | Salva il nuovo perimetro, riassegna gli elementi (UC-20) e registra l'operazione. |

**Flussi alternativi**
- **A1 – Confine condiviso.** Al passo 4, se la modifica interessa una zona confinante, il sistema propone di aggiornare anche il suo perimetro in modo coerente.

**Eccezioni**
- **E1 – Sovrapposizione.** Al passo 4, se il nuovo perimetro si sovrappone a un'altra zona senza aggiornarla, il sistema lo segnala e torna al passo 3.

---

## UC-17 – Rinominare e classificare una zona
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-05, RF-09, RF-22

| | |
|---|---|
| **Obiettivo** | Assegnare alla zona un nome chiaro e la tipologia che ne determina la manutenzione attesa. |
| **Precondizioni** | Quelle di UC-13. |
| **Postcondizioni** | Nome, tipologia e quartiere della zona sono aggiornati; se la tipologia è cambiata, le scadenze attese nel calendario e lo stato della zona sono ricalcolati. |
| **Use Case inclusi** | Quelli di UC-13. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona una zona e sceglie «Rinomina e classifica». |
| 2 | Sistema | Mostra nome, tipologia (es. parco, viale alberato, piazza) e quartiere correnti. |
| 3 | Responsabile | Modifica i dati e conferma. |
| 4 | Sistema | Verifica che il nome non sia già usato da un'altra zona. |
| 5 | Sistema | Salva i dati; se la tipologia è cambiata ricalcola le scadenze attese e lo stato della zona; registra l'operazione. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nome già esistente.** Al passo 4 il sistema segnala il conflitto e torna al passo 3.

---

## UC-18 – Approvare una zona
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-04, RF-05, RF-09

| | |
|---|---|
| **Obiettivo** | Rendere operativa una zona proposta. |
| **Precondizioni** | Il responsabile è autenticato; la zona è in stato «proposta» e ha nome, perimetro e tipologia. |
| **Postcondizioni** | La zona è operativa: compare nella mappa e nelle aree verdi, il sistema ne calcola lo stato e genera le scadenze attese; l'approvazione è registrata. |
| **Use Case inclusi** | Verificare la completezza della zona; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Approvare più zone insieme. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona una zona proposta e sceglie «Approva». |
| 2 | Sistema | Verifica che la zona abbia nome, perimetro e tipologia. |
| 3 | Sistema | Chiede conferma mostrando un riepilogo della zona. |
| 4 | Responsabile | Conferma. |
| 5 | Sistema | Rende la zona operativa, ne calcola lo stato (UC-30), genera le scadenze attese nel calendario e registra l'approvazione. |

**Flussi alternativi**
- **A1 – Approvazione multipla.** Al passo 1 il responsabile seleziona più zone proposte; il sistema esegue i passi 2–5 per ciascuna e mostra quali sono state approvate e quali no.
- **A2 – Composizione sintetica.** Al passo 2, se la zona ha solo una composizione sintetica, il sistema lo segnala ma consente l'approvazione; lo stato potrà risultare grigio finché i dati non vengono completati.

**Eccezioni**
- **E1 – Zona incompleta.** Al passo 2, se mancano nome, perimetro o tipologia, il sistema indica cosa manca e non approva la zona.

---

# RF-06 – Gestione degli elementi e assegnazione alle zone

## UC-19 – Inserire un elemento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-06

| | |
|---|---|
| **Obiettivo** | Aggiungere un nuovo elemento al patrimonio verde (es. un albero piantato, una nuova fontana). |
| **Precondizioni** | Il responsabile è autenticato; esiste almeno una zona operativa. |
| **Postcondizioni** | L'elemento è registrato con i suoi dati e assegnato a una sola zona; la composizione della zona è aggiornata; l'operazione è registrata. |
| **Use Case inclusi** | UC-20 Assegnare automaticamente un elemento a una zona. |
| **Use Case estesi** | UC-22 Correggere l'assegnazione di un elemento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Nuovo elemento» dalla mappa o dalla scheda di una zona. |
| 2 | Sistema | Mostra il modulo con categoria (albero, fontana, aiuola, panchina, gioco…), specie o tipologia, posizione e note. |
| 3 | Responsabile | Compila i dati e indica la posizione sulla mappa. |
| 4 | Sistema | Verifica i campi obbligatori. |
| 5 | Sistema | Assegna l'elemento a una zona secondo la regola a priorità (UC-20) e mostra la zona assegnata con il criterio utilizzato. |
| 6 | Responsabile | Conferma l'inserimento. |
| 7 | Sistema | Salva l'elemento, aggiorna la composizione della zona e registra l'operazione. |

**Flussi alternativi**
- **A1 – Assegnazione non condivisa.** Al passo 6 il responsabile non condivide la zona proposta e avvia UC-22.
- **A2 – Inserimento dalla scheda di una zona.** Al passo 1, se l'inserimento parte dalla scheda di una zona e la posizione ricade in essa, il sistema propone direttamente quella zona.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 4 il sistema evidenzia i campi mancanti e torna al passo 3.
- **E2 – Posizione fuori dal territorio comunale.** Al passo 5, se la posizione non ricade in nessuna zona né in prossimità di una zona, il sistema lo segnala e chiede di correggere la posizione.

---

## UC-20 – Assegnare automaticamente un elemento a una zona
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-06

| | |
|---|---|
| **Obiettivo** | Ottenere l'assegnazione dell'elemento alla zona corretta secondo la regola a priorità decrescente, senza ambiguità. |
| **Precondizioni** | È disponibile la posizione dell'elemento; esistono zone. È incluso in UC-19, UC-11, UC-13…UC-16. |
| **Postcondizioni** | L'elemento è associato a una sola zona e il sistema conserva il criterio utilizzato. |
| **Use Case inclusi** | Verificare l'appartenenza geometrica; Confrontare via, parco e contratto; Confrontare gli elementi simili vicini; Calcolare la zona con il centro più vicino. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Verifica in quali perimetri di zona ricade la posizione dell'elemento. |
| 2 | Sistema | Se ricade nel perimetro di una sola zona, assegna l'elemento a quella zona (criterio 1). |
| 3 | Sistema | Restituisce zona e criterio allo Use Case chiamante. |

**Flussi alternativi**
- **A1 – Elemento sul confine o entro la tolleranza.** Al passo 2, se l'elemento è sul confine di più zone o entro la tolleranza, il sistema sceglie la zona con cui condivide il nome della via o del parco oppure il contratto di manutenzione (criterio 2).
- **A2 – Criterio 2 non decisivo.** Se A1 non individua una sola zona, il sistema sceglie la zona che nelle vicinanze contiene più elementi simili per tipologia e specie (criterio 3).
- **A3 – Parità.** Se anche A2 non individua una sola zona, il sistema sceglie la zona con il centro geometrico più vicino (criterio 4).

**Eccezioni**
- **E1 – Nessuna zona vicina.** Al passo 1, se l'elemento non ricade in alcuna zona né entro la tolleranza, il sistema non assegna l'elemento e lo segnala allo Use Case chiamante.

---

## UC-21 – Modificare o rimuovere un elemento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-06, RF-26

| | |
|---|---|
| **Obiettivo** | Aggiornare i dati di un elemento o dismetterlo (es. albero abbattuto, gioco rimosso). |
| **Precondizioni** | Il responsabile è autenticato e ha selezionato un elemento. |
| **Postcondizioni** | I dati dell'elemento sono aggiornati oppure l'elemento è dismesso (non più conteggiato nella zona ma presente nello storico); l'operazione è registrata. |
| **Use Case inclusi** | Registrare la modifica dell'elemento. |
| **Use Case estesi** | UC-20 Assegnare automaticamente un elemento a una zona (se cambia la posizione). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona un elemento dalla mappa o dalla scheda zona e sceglie «Modifica». |
| 2 | Sistema | Mostra i dati dell'elemento. |
| 3 | Responsabile | Modifica i dati e conferma. |
| 4 | Sistema | Verifica i dati; se la posizione è cambiata riesegue l'assegnazione alla zona (UC-20). |
| 5 | Sistema | Salva le modifiche, aggiorna la composizione delle zone interessate e registra l'operazione. |

**Flussi alternativi**
- **A1 – Dismissione.** Al passo 1 il responsabile sceglie «Dismetti» e indica motivo e data (es. abbattimento con riferimento all'intervento); il sistema marca l'elemento come dismesso e aggiorna la composizione della zona.

**Eccezioni**
- **E1 – Dati non validi.** Al passo 4 il sistema evidenzia l'errore e torna al passo 3.
- **E2 – Interventi aperti sull'elemento.** Nell'A1, se l'elemento è coinvolto in interventi non conclusi, il sistema lo segnala e chiede conferma.

---

## UC-22 – Correggere l'assegnazione di un elemento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-06, RF-26

| | |
|---|---|
| **Obiettivo** | Spostare manualmente un elemento nella zona corretta quando l'assegnazione automatica non è adeguata. |
| **Precondizioni** | Il responsabile è autenticato e ha selezionato un elemento assegnato a una zona. |
| **Postcondizioni** | L'elemento appartiene alla nuova zona; l'assegnazione manuale è registrata con la motivazione e non viene più modificata automaticamente; le composizioni delle due zone sono aggiornate. |
| **Use Case inclusi** | Registrare la modifica dell'elemento. |
| **Use Case estesi** | – (estende UC-19). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Cambia zona» nel dettaglio dell'elemento. |
| 2 | Sistema | Mostra la zona corrente con il criterio usato e l'elenco delle zone vicine. |
| 3 | Responsabile | Sceglie la nuova zona e inserisce una motivazione. |
| 4 | Sistema | Sposta l'elemento, aggiorna le composizioni delle zone e registra l'operazione. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

## UC-23 – Registrare un'anomalia su un elemento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-06, RF-09

| | |
|---|---|
| **Obiettivo** | Segnalare un problema su un singolo elemento (es. fontana guasta, controllo di stabilità scaduto) affinché concorra allo stato della zona. |
| **Precondizioni** | Il responsabile è autenticato e ha selezionato un elemento. |
| **Postcondizioni** | L'anomalia è registrata sull'elemento ed è visibile in mappa e nella scheda zona; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Risolvere un'anomalia; UC-56 Creare un intervento manualmente. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona un elemento e sceglie «Registra anomalia». |
| 2 | Sistema | Mostra il modulo con tipo di anomalia, gravità, descrizione ed eventuali fotografie. |
| 3 | Responsabile | Compila e conferma. |
| 4 | Sistema | Registra l'anomalia, aggiorna lo stato della zona (UC-30) e conferma. |

**Flussi alternativi**
- **A1 – Risoluzione dell'anomalia.** Su un elemento con anomalia aperta il responsabile sceglie «Risolvi» indicando l'eventuale intervento che l'ha risolta; il sistema chiude l'anomalia e ricalcola lo stato.
- **A2 – Creazione immediata di un intervento.** Al termine il responsabile sceglie «Crea intervento»; si avvia UC-56 con elemento e anomalia precompilati.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 3, se mancano tipo o gravità, il sistema lo segnala e non registra l'anomalia.

---

# RF-07 – Mappa delle zone

## UC-24 – Visualizzare la mappa delle zone
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Avere una visione d'insieme dello stato del verde di Trento. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente; esiste almeno una zona operativa. |
| **Postcondizioni** | È visualizzata la mappa con le zone colorate per stato e le eventuali emergenze; nessun dato è modificato. |
| **Use Case inclusi** | Caricare la base cartografica; Rappresentare lo stato delle zone. |
| **Use Case estesi** | UC-25 Filtrare la mappa; UC-26 Visualizzare gli elementi di una zona sulla mappa; UC-27 Visualizzare la scheda sintetica di una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Mappa» (schermata iniziale). |
| 2 | Sistema | Carica la base cartografica di Trento dal servizio cartografico. |
| 3 | Sistema | Rappresenta ogni zona con il suo nome e con colore, icona e motivo del suo stato (verde, giallo, rosso, grigio). |
| 4 | Sistema | Evidenzia in rosso, con il simbolo di emergenza, gli elementi o le posizioni in emergenza. |
| 5 | Sistema | Mostra la legenda degli stati e dei simboli. |
| 6 | Utente | Sposta e ingrandisce la mappa per esplorarla. |

**Flussi alternativi**
- **A1 – Verifica in corso.** Al passo 3, le zone con un intervento in attesa di verifica mostrano anche l'indicatore di verifica in corso.

**Eccezioni**
- **E1 – Cartografia non disponibile.** Al passo 2, se il servizio cartografico non risponde, il sistema mostra un messaggio e propone l'elenco delle zone (UC-28).
- **E2 – Nessuna zona operativa.** Al passo 3 il sistema comunica che non ci sono zone approvate.

---

## UC-25 – Filtrare la mappa
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Restringere la mappa alle zone e agli elementi di interesse. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | La mappa mostra solo zone ed elementi che soddisfano i filtri; i filtri attivi sono indicati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-24). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre il pannello dei filtri. |
| 2 | Sistema | Mostra i filtri: stato, quartiere, tipo di elemento, tipo di lavoro in corso. |
| 3 | Utente | Seleziona uno o più valori. |
| 4 | Sistema | Aggiorna la mappa mostrando solo zone ed elementi corrispondenti e indica i filtri attivi. |

**Flussi alternativi**
- **A1 – Rimozione dei filtri.** L'utente seleziona «Azzera filtri»; il sistema torna alla vista completa.

**Eccezioni**
- **E1 – Nessun risultato.** Al passo 4, se nessuna zona corrisponde, il sistema mostra un messaggio e propone di modificare i filtri.

---

## UC-26 – Visualizzare gli elementi di una zona sulla mappa
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** Servizio cartografico · **RF collegati:** RF-07

| | |
|---|---|
| **Obiettivo** | Vedere i singoli elementi aumentando il livello di dettaglio. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | Sono visualizzati gli elementi dell'area inquadrata con simboli per categoria. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Visualizzare il dettaglio di un elemento. |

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
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-07, RF-08

| | |
|---|---|
| **Obiettivo** | Leggere in sintesi la situazione di una zona direttamente dalla mappa. |
| **Precondizioni** | La mappa è visualizzata (UC-24). |
| **Postcondizioni** | È visualizzata la scheda sintetica della zona. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-29 Consultare la scheda completa di una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona una zona sulla mappa. |
| 2 | Sistema | Mostra la scheda sintetica: nome, tipologia, stato con motivazione breve, composizione, ultimi interventi, segnalazioni aperte ed eventuali emergenze. |
| 3 | Utente | Seleziona «Apri scheda completa». |
| 4 | Sistema | Avvia UC-29. |

**Flussi alternativi**
- **A1 – Chiusura.** Al passo 3 l'utente chiude la scheda e torna alla mappa.

**Eccezioni**
- **E1 – Dati non disponibili.** Se i dati della zona non possono essere caricati, il sistema mostra un messaggio di errore.

---

# RF-08 – Consultazione delle aree verdi

## UC-28 – Consultare l'elenco delle zone
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-08

| | |
|---|---|
| **Obiettivo** | Trovare le zone ordinandole per gravità, quartiere o data dell'ultimo intervento. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | È visualizzato l'elenco delle zone nell'ordine scelto. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Ordinare l'elenco; Cercare una zona per nome; UC-29 Consultare la scheda completa di una zona. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Aree verdi». |
| 2 | Sistema | Mostra l'elenco delle zone con nome, quartiere, tipologia, stato (colore e icona) e data dell'ultimo intervento, ordinato per gravità. |
| 3 | Utente | Sceglie un diverso ordinamento (quartiere, data dell'ultimo intervento) o cerca una zona per nome. |
| 4 | Sistema | Aggiorna l'elenco. |
| 5 | Utente | Seleziona una zona; si avvia UC-29. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna zona trovata.** Al passo 4 il sistema mostra un messaggio informativo.
- **E2 – Errore di caricamento.** Il sistema mostra un messaggio e propone di riprovare.

---

## UC-29 – Consultare la scheda completa di una zona
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-08, RF-09, RF-10

| | |
|---|---|
| **Obiettivo** | Disporre di tutte le informazioni necessarie per decidere su una zona. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente e ha selezionato una zona. |
| **Postcondizioni** | È visualizzata la scheda completa della zona; nessun dato è modificato. |
| **Use Case inclusi** | UC-33 Consultare i consigli di intervento di una zona. |
| **Use Case estesi** | UC-31 Consultare i fattori dello stato; UC-32 Consultare la storia degli stati; UC-35 Decidere su un consiglio (solo Responsabile); UC-41 Consultare il dettaglio di un intervento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre la scheda di una zona dall'elenco o dalla mappa. |
| 2 | Sistema | Mostra in apertura stato, gravità e consigli di intervento correnti con la loro motivazione (UC-33). |
| 3 | Sistema | Per il responsabile, mostra sotto i consigli i comandi decisionali «Avvia lavori», «Rimanda», «Non necessario». |
| 4 | Sistema | Mostra la composizione completa con specie e quantità, lo storico degli interventi della zona, le segnalazioni della zona e gli altri elementi presenti. |
| 5 | Utente | Consulta le sezioni di interesse. |

**Flussi alternativi**
- **A1 – Dirigente.** Al passo 3, per il dirigente i comandi decisionali non sono mostrati.
- **A2 – Nessun consiglio attivo.** Al passo 2 il sistema indica che per la zona non ci sono interventi consigliati.
- **A3 – Stato grigio.** Al passo 2, se la zona è grigia, il sistema indica quali dati mancano o non sono aggiornati.

**Eccezioni**
- **E1 – Errore di caricamento.** Se la scheda non può essere caricata, il sistema mostra un messaggio di errore.

# 4. Descrizione testuale degli Use Case – Parte 2 (RF-09 … RF-15)

---

# RF-09 – Calcolo dello stato delle zone

## UC-30 – Aggiornare lo stato delle zone
**Attore principale:** Responsabile (beneficiario) · **Attori secondari:** Servizio meteorologico · **RF collegati:** RF-09, RF-22, RF-23

L'aggiornamento è avviato dal sistema con la periodicità configurata o al verificarsi di un evento rilevante (acquisizione di segnalazioni, cambio di stato di un intervento, registrazione di un'anomalia, approvazione o modifica di una zona); il responsabile è l'attore che beneficia del risultato.

| | |
|---|---|
| **Obiettivo** | Avere per ogni zona uno stato aggiornato e coerente con i dati disponibili. |
| **Precondizioni** | Esiste almeno una zona operativa; pesi e soglie sono configurati (RF-24). |
| **Postcondizioni** | Ogni zona interessata ha uno stato (verde, giallo, rosso, grigio) e un punteggio di criticità aggiornati con i fattori che li determinano; ogni cambio di stato è conservato nella storia della zona; i passaggi allo stato rosso sono notificati. |
| **Use Case inclusi** | Acquisire i dati meteorologici; Calcolare il punteggio di criticità; Registrare il cambio di stato. |
| **Use Case estesi** | UC-83 Ricevere una notifica (zona passata al rosso). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Avvia l'aggiornamento allo scadere del periodo configurato o al verificarsi di un evento rilevante. |
| 2 | Sistema | Acquisisce dal servizio meteorologico i dati recenti su Trento (piogge, siccità, nevicate, allerte per vento o temporali). |
| 3 | Sistema | Per ogni zona interessata calcola il tempo trascorso dall'ultimo intervento verificato rispetto alla frequenza attesa per tipologia e periodo dell'anno. |
| 4 | Sistema | Considera le segnalazioni aperte per numero, gravità e anzianità, le anomalie sugli elementi e gli interventi attesi dal calendario e non eseguiti. |
| 5 | Sistema | Combina i fattori con i pesi configurati in un punteggio di criticità e lo traduce in stato tramite le soglie. |
| 6 | Sistema | Se lo stato è cambiato, lo registra nella storia della zona insieme ai fattori che lo hanno determinato. |
| 7 | Sistema | Aggiorna mappa, elenco delle zone e dashboard; notifica al responsabile le zone passate al rosso (UC-83). |

**Flussi alternativi**
- **A1 – Dati insufficienti.** Al passo 5, se i dati della zona sono insufficienti o non aggiornati oltre il limite configurato, il sistema assegna lo stato grigio indicando i dati mancanti.
- **A2 – Verifica in corso.** Al passo 5, se nella zona c'è un intervento in attesa di verifica, il sistema mantiene lo stato precedente con l'indicatore di verifica in corso.
- **A3 – Programmazione prevale.** Al passo 4, le segnalazioni collegate a un intervento programmato entro l'intervallo configurato non concorrono al peggioramento dello stato (RF-15).
- **A4 – Emergenze.** Le emergenze su singoli elementi non modificano lo stato della zona (RF-15); restano evidenziate in mappa.
- **A5 – Aggiornamento richiesto manualmente.** Il responsabile richiede il ricalcolo dalla scheda di una zona; il sistema esegue i passi 2–7 per quella zona.

**Eccezioni**
- **E1 – Servizio meteorologico non disponibile.** Al passo 2 il sistema usa gli ultimi dati meteo disponibili, segnala nella motivazione che non sono aggiornati e registra l'anomalia; se i dati superano il limite di aggiornamento, il fattore meteo viene escluso e segnalato.
- **E2 – Errore di calcolo.** Se il calcolo non può essere completato per una zona, il sistema mantiene lo stato precedente, lo segnala come non aggiornato e registra l'errore.

---

## UC-31 – Consultare i fattori dello stato di una zona
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-09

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
| 1 | Utente | Nella scheda zona seleziona «Perché questo stato?». |
| 2 | Sistema | Mostra il punteggio di criticità, la soglia raggiunta e il contributo di ciascun fattore (tempo dall'ultimo intervento rispetto alla frequenza attesa, segnalazioni, meteo, anomalie, scadenze non rispettate) espresso in linguaggio comune. |
| 3 | Sistema | Indica la data dell'ultimo aggiornamento dello stato. |

**Flussi alternativi**
- **A1 – Stato grigio.** Al passo 2 il sistema elenca i dati mancanti o non aggiornati.

**Eccezioni**
- **E1 – Dati non disponibili.** Il sistema mostra un messaggio di errore.

---

## UC-32 – Consultare la storia degli stati di una zona
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-09

| | |
|---|---|
| **Obiettivo** | Vedere come lo stato di una zona è cambiato nel tempo. |
| **Precondizioni** | L'utente sta consultando la scheda di una zona (UC-29). |
| **Postcondizioni** | È visualizzata la sequenza degli stati della zona nel periodo scelto. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare per periodo. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Nella scheda zona seleziona «Storia degli stati». |
| 2 | Sistema | Mostra in ordine cronologico i cambi di stato con data, stato precedente, nuovo stato e causa principale (es. intervento verificato, nuove segnalazioni). |
| 3 | Utente | Seleziona un periodo. |
| 4 | Sistema | Aggiorna la visualizzazione per il periodo scelto. |

**Flussi alternativi**
- **A1 – Nessun cambio di stato.** Al passo 2 il sistema indica che lo stato non è mai cambiato dal momento dell'approvazione della zona.

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

# RF-10 – Consigli di intervento

## UC-33 – Consultare i consigli di intervento di una zona
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** Servizio meteorologico · **RF collegati:** RF-10

| | |
|---|---|
| **Obiettivo** | Sapere quali lavori il sistema consiglia per una zona, entro quando e con quale gravità. |
| **Precondizioni** | L'utente è autenticato e sta consultando la scheda di una zona (UC-29). |
| **Postcondizioni** | Sono visualizzati i consigli attivi della zona con motivazione; nessuna azione è avviata. |
| **Use Case inclusi** | Generare i consigli della zona. |
| **Use Case estesi** | UC-34 Consultare la motivazione di un consiglio; UC-35 Decidere su un consiglio (solo Responsabile). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre la scheda di una zona. |
| 2 | Sistema | Recupera i consigli attivi della zona; se non sono aggiornati, li rigenera sulla base di meteo dei mesi precedenti, ultimi interventi, segnalazioni, tipologia e composizione della zona. |
| 3 | Sistema | Mostra per ogni consiglio: lavori da eseguire, data entro cui eseguirli, livello di gravità e una motivazione breve in linguaggio comune. |
| 4 | Utente | Seleziona un consiglio per leggerne la motivazione completa (UC-34) o, se responsabile, per decidere (UC-35). |

**Flussi alternativi**
- **A1 – Nessun consiglio.** Al passo 3 il sistema comunica che al momento non ci sono interventi consigliati e indica la prossima scadenza attesa dal calendario.
- **A2 – Consiglio rimandato.** Al passo 3, i consigli rimandati sono mostrati separatamente con la data di riesame e la motivazione del rinvio.

**Eccezioni**
- **E1 – Consigli non disponibili.** Al passo 2, se il sistema non riesce a generare i consigli (es. assistenza non disponibile), mostra lo stato della zona e un messaggio che indica che i consigli non sono al momento disponibili; le altre funzioni della scheda restano utilizzabili.

---

## UC-34 – Consultare la motivazione di un consiglio
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-10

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
| 1 | Utente | Seleziona «Perché?» su un consiglio. |
| 2 | Sistema | Mostra la motivazione completa (es. «l'ultimo sfalcio risale a oltre due mesi fa, sono pervenute 3 segnalazioni di erba alta, il periodo è stato molto piovoso»). |
| 3 | Sistema | Mostra i dati di supporto con i collegamenti: ultimi interventi, segnalazioni considerate, dati meteo del periodo, frequenza attesa. |
| 4 | Utente | Apre uno dei dati collegati o torna al consiglio. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Dato di supporto non più disponibile.** Se un dato collegato è stato modificato o archiviato, il sistema lo indica.

---

# RF-11 – Decisione sui consigli

## UC-35 – Decidere su un consiglio
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-11, RF-26

Use Case generale, specializzato da UC-36, UC-37 e UC-38.

| | |
|---|---|
| **Obiettivo** | Registrare una decisione consapevole su una proposta del sistema. |
| **Precondizioni** | Il responsabile è autenticato; è visualizzato un consiglio attivo (UC-33). |
| **Postcondizioni** | Il consiglio non è più in attesa di decisione; il sistema conserva proposta e decisione con autore, data e motivazione. |
| **Use Case inclusi** | Registrare proposta e decisione. |
| **Use Case estesi** | UC-39 Valutare l'utilità di un consiglio. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona un consiglio nella scheda della zona. |
| 2 | Sistema | Mostra i comandi «Avvia lavori», «Rimanda», «Non necessario». |
| 3 | Responsabile | Sceglie la decisione (vedi UC-36, UC-37, UC-38). |
| 4 | Sistema | Registra la proposta originaria e la decisione presa, anche se si discosta dalla proposta. |
| 5 | Sistema | Propone di esprimere un giudizio sull'utilità del consiglio (UC-39). |

**Flussi alternativi**
- **A1 – Annullamento.** Al passo 3 il responsabile annulla; il consiglio resta in attesa di decisione.

**Eccezioni**
- **E1 – Consiglio superato.** Al passo 3, se nel frattempo il consiglio è stato aggiornato o è già stata presa una decisione, il sistema lo segnala e mostra il consiglio aggiornato.
- **E2 – Errore di registrazione.** Al passo 4, se la decisione non può essere registrata, il sistema mostra un messaggio di errore e non esegue alcuna azione conseguente.

---

## UC-36 – Avviare i lavori da un consiglio
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-11, RF-16

| | |
|---|---|
| **Obiettivo** | Trasformare un consiglio in un intervento da realizzare. |
| **Precondizioni** | Quelle di UC-35. |
| **Postcondizioni** | È creato un intervento «in attesa di assegnazione» collegato al consiglio, alla zona e alle segnalazioni considerate; la decisione «avviato» è registrata. |
| **Use Case inclusi** | UC-55 Creare un intervento. |
| **Use Case estesi** | UC-62 Preparare una richiesta alla ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Avvia lavori» su un consiglio. |
| 2 | Sistema | Crea la bozza dell'intervento con zona, elementi, lavori, scadenza e segnalazioni del consiglio (UC-55). |
| 3 | Responsabile | Verifica ed eventualmente modifica i dati dell'intervento, poi conferma. |
| 4 | Sistema | Salva l'intervento, collega le segnalazioni, registra la decisione e chiede se preparare subito la richiesta alla ditta. |
| 5 | Responsabile | Sceglie «Prepara richiesta»; si avvia UC-62. |

**Flussi alternativi**
- **A1 – Richiesta preparata in seguito.** Al passo 5 il responsabile sceglie «Più tardi»; l'intervento resta «in attesa di assegnazione» e compare nella dashboard.

**Eccezioni**
- **E1 – Intervento simile già aperto.** Al passo 2, se esiste già un intervento aperto dello stesso tipo sulla zona, il sistema lo segnala e propone di collegare il consiglio a quell'intervento.

---

## UC-37 – Rimandare un consiglio
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-11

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
| 1 | Responsabile | Seleziona «Rimanda» su un consiglio. |
| 2 | Sistema | Chiede motivazione e data di riesame, proponendo una data coerente con la scadenza consigliata. |
| 3 | Responsabile | Inserisce motivazione e data e conferma. |
| 4 | Sistema | Registra la decisione e pianifica la riproposizione del consiglio alla data indicata. |

**Flussi alternativi**
- **A1 – Data oltre la scadenza consigliata.** Al passo 3, se la data di riesame supera la scadenza consigliata, il sistema lo segnala e chiede conferma.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 3, se mancano motivazione o data, il sistema non registra la decisione.

---

## UC-38 – Dichiarare non necessario un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-11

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
| 1 | Responsabile | Seleziona «Non necessario» su un consiglio. |
| 2 | Sistema | Chiede la motivazione (es. lavoro già eseguito fuori sistema, situazione verificata sul posto). |
| 3 | Responsabile | Inserisce la motivazione e conferma. |
| 4 | Sistema | Registra la decisione e rimuove il consiglio da quelli attivi. |

**Flussi alternativi**
- **A1 – Lavoro già eseguito.** Al passo 2 il responsabile indica che il lavoro è già stato eseguito; il sistema propone di registrarlo nello storico con la relativa data.

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

## UC-39 – Valutare l'utilità di un consiglio
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-11, RF-21

| | |
|---|---|
| **Obiettivo** | Esprimere un giudizio sul consiglio ricevuto, per valutare e migliorare nel tempo la qualità dei consigli. |
| **Precondizioni** | Il responsabile ha preso una decisione su un consiglio (UC-35). |
| **Postcondizioni** | Il giudizio è registrato ed è utilizzato per l'indicatore di qualità dei consigli. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-35). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Chiede se il consiglio è stato utile (utile / poco utile / non utile) con un commento facoltativo. |
| 2 | Responsabile | Seleziona il giudizio ed eventualmente scrive un commento. |
| 3 | Sistema | Registra il giudizio associandolo al consiglio. |

**Flussi alternativi**
- **A1 – Giudizio non espresso.** Al passo 2 il responsabile salta la valutazione; il consiglio resta valutabile in seguito dallo storico delle decisioni.

**Eccezioni**
- – 

---

# RF-12 – Storico degli interventi

## UC-40 – Ricercare gli interventi nello storico
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-12

| | |
|---|---|
| **Obiettivo** | Trovare gli interventi passati e conoscerne i costi complessivi. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | È visualizzato l'elenco degli interventi che soddisfano i criteri, con i totali di spesa. |
| **Use Case inclusi** | Calcolare i totali di spesa. |
| **Use Case estesi** | UC-41 Consultare il dettaglio di un intervento; UC-42 Esportare lo storico. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Storico interventi». |
| 2 | Sistema | Mostra gli interventi più recenti e i filtri: zona, ditta, periodo, tipologia di lavoro, stato. |
| 3 | Utente | Imposta uno o più filtri e avvia la ricerca. |
| 4 | Sistema | Mostra gli interventi corrispondenti con zona, tipo, ditta, date, costo preventivato e finale, stato. |
| 5 | Sistema | Mostra i totali di spesa (preventivata e finale) dei risultati. |

**Flussi alternativi**
- **A1 – Ricerca testuale.** Al passo 3 l'utente cerca per parola chiave nelle note e descrizioni; il sistema combina il testo con gli altri filtri.

**Eccezioni**
- **E1 – Nessun risultato.** Al passo 4 il sistema mostra un messaggio e propone di modificare i filtri.
- **E2 – Errore di ricerca.** Il sistema mostra un messaggio di errore.

---

## UC-41 – Consultare il dettaglio di un intervento
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-12, RF-19

| | |
|---|---|
| **Obiettivo** | Vedere tutte le informazioni di un intervento. |
| **Precondizioni** | L'utente ha selezionato un intervento (dallo storico, dalla dashboard, dalla scheda zona o da una notifica). |
| **Postcondizioni** | È visualizzata la scheda dell'intervento. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-67 Consultare la corrispondenza di un intervento; UC-43 Allegare documenti e fotografie (solo Responsabile). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona un intervento. |
| 2 | Sistema | Mostra zona ed elementi coinvolti, tipo di lavoro, ditta, date di inizio e fine, scadenza, costo preventivato e finale, stato di avanzamento e relativa cronologia. |
| 3 | Sistema | Mostra fotografie prima e dopo, documenti allegati, note, segnalazioni e consiglio collegati, persona che ha richiesto ed eventuale persona che ha approvato il lavoro, esito della verifica. |
| 4 | Utente | Apre un documento, una fotografia o la corrispondenza. |

**Flussi alternativi**
- **A1 – Intervento importato.** Al passo 2, per gli interventi importati dallo storico (RF-13) il sistema indica l'origine dei dati e i campi non disponibili.

**Eccezioni**
- **E1 – Allegato non disponibile.** Al passo 4, se un allegato non può essere aperto, il sistema lo segnala.

---

## UC-42 – Esportare lo storico
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-12

| | |
|---|---|
| **Obiettivo** | Ottenere i risultati di una ricerca in forma tabellare o come documento, per esempio per un riepilogo alla dirigenza. |
| **Precondizioni** | È visualizzato l'elenco dei risultati di una ricerca (UC-40). |
| **Postcondizioni** | L'utente dispone di un file con gli interventi selezionati e i totali; l'esportazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-40). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona «Esporta». |
| 2 | Sistema | Chiede la forma di esportazione: tabella oppure documento di riepilogo. |
| 3 | Utente | Sceglie la forma e conferma. |
| 4 | Sistema | Genera il file con gli interventi filtrati, i filtri applicati e i totali di spesa, e lo rende disponibile allo scaricamento. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessun intervento da esportare.** Al passo 1, se l'elenco è vuoto, il sistema non genera il file e lo segnala.
- **E2 – Errore di generazione.** Al passo 4 il sistema mostra un messaggio di errore.

---

## UC-43 – Allegare documenti e fotografie a un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-12, RF-20

| | |
|---|---|
| **Obiettivo** | Completare la documentazione di un intervento (preventivi, fatture, fotografie prima e dopo). |
| **Precondizioni** | Il responsabile è autenticato ed è visualizzato il dettaglio di un intervento (UC-41). |
| **Postcondizioni** | I file sono associati all'intervento con tipo, data e autore del caricamento. |
| **Use Case inclusi** | Verificare il tipo di file. |
| **Use Case estesi** | Aggiornare il costo finale. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Aggiungi allegato». |
| 2 | Sistema | Chiede il tipo di allegato (preventivo, fattura, foto prima, foto dopo, altro documento) e il file. |
| 3 | Responsabile | Seleziona tipo e file e conferma. |
| 4 | Sistema | Verifica il tipo e la dimensione del file, lo associa all'intervento e registra l'operazione. |

**Flussi alternativi**
- **A1 – Fattura con costo finale.** Al passo 3, se l'allegato è una fattura, il sistema propone di aggiornare il costo finale dell'intervento.

**Eccezioni**
- **E1 – File non accettato.** Al passo 4, se il file non è di un tipo ammesso o è troppo grande, il sistema lo rifiuta indicandone il motivo.

---

# RF-13 – Importazione dei dati storici

## UC-44 – Importare i dati storici
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-13, RF-12

| | |
|---|---|
| **Obiettivo** | Portare nel sistema i lavori già eseguiti in possesso del Comune, associati alle zone. |
| **Precondizioni** | L'amministratore è autenticato; le zone sono state approvate (almeno in parte); è disponibile il file dei lavori storici (CLAR-06). |
| **Postcondizioni** | I lavori importati sono presenti nello storico e associati alle zone; i record non associabili sono in attesa di correzione; lo stato delle zone è ricalcolato; l'importazione è registrata. |
| **Use Case inclusi** | Verificare il formato del file; Normalizzare i record; Associare i lavori alle zone; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | UC-45 Correggere i record non associati. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede a «Importazione storico» e carica il file dei lavori. |
| 2 | Sistema | Verifica il formato e mostra la corrispondenza proposta tra le colonne del file e i campi dello storico. |
| 3 | Amministratore | Conferma o corregge la corrispondenza dei campi. |
| 4 | Sistema | Normalizza i record (date, importi, tipologie di lavoro, nomi delle ditte). |
| 5 | Sistema | Propone per ogni lavoro la zona sulla base delle indicazioni testuali di luogo. |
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
**Attore principale:** Responsabile (beneficiario) · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-14, RF-15

L'acquisizione è avviata dal sistema con il periodo configurato (ipotesi: ogni 2 giorni, massimo 7 – CLAR-04); il responsabile è l'attore che ne beneficia.

| | |
|---|---|
| **Obiettivo** | Disporre delle segnalazioni sul verde provenienti dal portale del Comune, senza inserirle a mano. |
| **Precondizioni** | Il collegamento con il portale delle segnalazioni è configurato. |
| **Postcondizioni** | Le nuove segnalazioni sul verde sono presenti in stato «nuova», associate alla zona, classificate e raggruppate; le emergenze sono state notificate; lo stato delle zone è aggiornato; l'acquisizione è registrata. |
| **Use Case inclusi** | Filtrare le segnalazioni sul verde; Associare la segnalazione alla zona; Classificare tipologia e urgenza; Riconoscere i duplicati; Applicare la regola «la programmazione prevale»; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | Notificare un'emergenza (UC-83). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Allo scadere del periodo configurato richiede al portale le segnalazioni pervenute dall'ultima acquisizione. |
| 2 | Portale segnalazioni | Restituisce le segnalazioni. |
| 3 | Sistema | Seleziona quelle relative al verde e ne conserva solo i dati necessari (testo, fotografia, posizione, data) (RNF-09). |
| 4 | Sistema | Associa ogni segnalazione alla zona in base alla posizione e, se possibile, all'elemento interessato. |
| 5 | Sistema | Stima tipologia e urgenza e raggruppa le segnalazioni che riguardano lo stesso problema. |
| 6 | Sistema | Collega a un intervento già programmato entro l'intervallo configurato le segnalazioni sullo stesso problema («la programmazione prevale»). |
| 7 | Sistema | Aggiorna lo stato delle zone interessate (UC-30). |
| 8 | Sistema | Registra l'acquisizione con il numero di segnalazioni acquisite e notifica al responsabile le nuove segnalazioni. |

**Flussi alternativi**
- **A1 – Emergenza.** Al passo 5, se una segnalazione è classificata come emergenza, il sistema notifica subito il responsabile con priorità alta e contrassegna in emergenza l'elemento interessato o la posizione segnalata, senza modificare lo stato della zona (RF-15); il responsabile la gestisce con UC-54.
- **A2 – Nessuna nuova segnalazione.** Al passo 2, se non ci sono nuove segnalazioni, il sistema registra l'acquisizione e termina.
- **A3 – Posizione esterna alle zone.** Al passo 4, se la posizione non ricade in alcuna zona, la segnalazione resta «nuova» senza zona e viene evidenziata al responsabile per l'associazione manuale (UC-50).

**Eccezioni**
- **E1 – Portale non raggiungibile.** Al passo 2 il sistema registra l'errore, ritenta secondo la configurazione e, se l'errore persiste, avvisa il responsabile e l'amministratore; l'acquisizione successiva recupera tutte le segnalazioni non ancora acquisite.
- **E2 – Segnalazione non leggibile.** Al passo 3, se una segnalazione è incompleta o non interpretabile, il sistema la acquisisce come «da classificare» e la segnala al responsabile.

---

## UC-47 – Richiedere un'acquisizione immediata
**Attore principale:** Responsabile · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-14

| | |
|---|---|
| **Obiettivo** | Aggiornare le segnalazioni fuori dal ciclo periodico (es. dopo un temporale). |
| **Precondizioni** | Il responsabile è autenticato; non è in corso un'altra acquisizione. |
| **Postcondizioni** | Quelle di UC-46; il ciclo periodico riparte dalla data di questa acquisizione. |
| **Use Case inclusi** | UC-46 Acquisire le segnalazioni. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Nella sezione «Segnalazioni» seleziona «Aggiorna ora». |
| 2 | Sistema | Mostra la data dell'ultima acquisizione e chiede conferma. |
| 3 | Responsabile | Conferma. |
| 4 | Sistema | Esegue UC-46 e mostra al termine il numero di nuove segnalazioni, evidenziando le eventuali emergenze. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Acquisizione già in corso.** Al passo 2 il sistema informa che è già in corso un'acquisizione e mostra l'avanzamento.
- **E2 – Portale non raggiungibile.** Come UC-46 E1; il sistema informa il responsabile dell'esito negativo.

---

# RF-15 – Gestione e classificazione delle segnalazioni

## UC-48 – Consultare le segnalazioni
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-15

| | |
|---|---|
| **Obiettivo** | Sapere quali problemi segnalano i cittadini, dove e con quale urgenza. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | È visualizzato l'elenco delle segnalazioni richieste. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare le segnalazioni; Visualizzare il dettaglio di una segnalazione; UC-49 … UC-53 (solo Responsabile). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Segnalazioni». |
| 2 | Sistema | Mostra l'elenco delle segnalazioni con data, zona, tipologia stimata, urgenza, stato (nuova, presa in carico, collegata a un intervento, chiusa) e indicazione dei gruppi di duplicati; le emergenze sono in evidenza. |
| 3 | Utente | Filtra per zona, stato, tipologia, urgenza o periodo. |
| 4 | Sistema | Aggiorna l'elenco. |
| 5 | Utente | Seleziona una segnalazione. |
| 6 | Sistema | Mostra testo, fotografia, posizione sulla mappa, data, classificazione, segnalazioni dello stesso gruppo ed eventuali interventi collegati. |

**Flussi alternativi**
- **A1 – Dirigente.** Al passo 6, per il dirigente non sono mostrati i comandi di gestione.
- **A2 – Dati personali.** Al passo 6, gli eventuali dati personali del segnalante sono mostrati solo ai ruoli autorizzati (RNF-09).

**Eccezioni**
- **E1 – Nessuna segnalazione.** Al passo 4 il sistema mostra un messaggio informativo.

---

## UC-49 – Prendere in carico una segnalazione
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15, RF-21

| | |
|---|---|
| **Obiettivo** | Indicare che una segnalazione è in gestione. |
| **Precondizioni** | Il responsabile è autenticato ed è visualizzata una segnalazione in stato «nuova». |
| **Postcondizioni** | La segnalazione è «presa in carico» con data e autore; la data concorre al calcolo del tempo di risposta. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-52 Collegare una segnalazione a un intervento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Prendi in carico» sulla segnalazione. |
| 2 | Sistema | Aggiorna lo stato, registra data e autore e lo applica all'intero gruppo di duplicati, se presente. |
| 3 | Sistema | Propone di collegare la segnalazione a un intervento esistente o di crearne uno nuovo. |

**Flussi alternativi**
- **A1 – Presa in carico multipla.** Al passo 1 il responsabile seleziona più segnalazioni; il sistema le prende in carico tutte.

**Eccezioni**
- **E1 – Segnalazione già presa in carico.** Il sistema lo segnala indicando da chi e quando.

---

## UC-50 – Correggere la classificazione di una segnalazione
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15, RF-09

| | |
|---|---|
| **Obiettivo** | Correggere zona, elemento, tipologia o urgenza stimate dal sistema. |
| **Precondizioni** | Il responsabile è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La classificazione è aggiornata e registrata insieme a quella proposta dal sistema; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Modifica classificazione». |
| 2 | Sistema | Mostra zona, elemento, tipologia e urgenza correnti. |
| 3 | Responsabile | Modifica i valori e conferma. |
| 4 | Sistema | Salva la classificazione, conserva la proposta originaria, ricalcola lo stato delle zone interessate e registra l'operazione. |

**Flussi alternativi**
- **A1 – Classificata come emergenza.** Al passo 3, se il responsabile imposta l'urgenza a «emergenza», il sistema contrassegna l'elemento o la posizione come in emergenza e propone UC-54.
- **A2 – Segnalazione non pertinente.** Al passo 3 il responsabile indica che la segnalazione non riguarda il verde; il sistema propone di chiuderla (UC-53).

**Eccezioni**
- **E1 – Zona non valida.** Al passo 4, se la posizione non è compatibile con la zona scelta, il sistema chiede conferma.

---

## UC-51 – Gestire un gruppo di segnalazioni duplicate
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15

| | |
|---|---|
| **Obiettivo** | Evitare di gestire più volte lo stesso problema segnalato da più cittadini. |
| **Precondizioni** | Il responsabile è autenticato; esistono segnalazioni raggruppate dal sistema o simili tra loro. |
| **Postcondizioni** | Il gruppo è confermato o modificato; le segnalazioni dello stesso gruppo condividono stato e interventi collegati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Apre un gruppo proposto dal sistema. |
| 2 | Sistema | Mostra le segnalazioni del gruppo con testo, foto e posizione sulla mappa e il motivo del raggruppamento. |
| 3 | Responsabile | Conferma il gruppo. |
| 4 | Sistema | Registra il gruppo; da questo momento stato e collegamenti sono condivisi dalle segnalazioni del gruppo. |

**Flussi alternativi**
- **A1 – Separazione.** Al passo 3 il responsabile esclude una o più segnalazioni dal gruppo; il sistema le rende indipendenti.
- **A2 – Unione manuale.** Il responsabile seleziona segnalazioni non raggruppate e sceglie «Unisci»; il sistema crea il gruppo.

**Eccezioni**
- **E1 – Stati incompatibili.** Al passo 4, se le segnalazioni sono collegate a interventi diversi, il sistema chiede quale intervento mantenere.

---

## UC-52 – Collegare una segnalazione a un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15, RF-16, RF-21

| | |
|---|---|
| **Obiettivo** | Associare la segnalazione al lavoro che la risolve. |
| **Precondizioni** | Il responsabile è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La segnalazione (o il suo gruppo) è «collegata a un intervento»; alla verifica positiva dell'intervento potrà essere chiusa. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-56 Creare un intervento manualmente. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Collega a intervento». |
| 2 | Sistema | Mostra gli interventi aperti o programmati sulla stessa zona, a partire da quelli dello stesso tipo. |
| 3 | Responsabile | Seleziona l'intervento e conferma. |
| 4 | Sistema | Collega la segnalazione, aggiorna lo stato e registra l'operazione. |

**Flussi alternativi**
- **A1 – Nessun intervento adatto.** Al passo 2 il responsabile sceglie «Crea nuovo intervento»; si avvia UC-56 con la segnalazione precompilata.

**Eccezioni**
- **E1 – Intervento non più aperto.** Al passo 4, se l'intervento è stato chiuso nel frattempo, il sistema lo segnala.

---

## UC-53 – Chiudere una segnalazione
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15, RF-21

| | |
|---|---|
| **Obiettivo** | Concludere la gestione di una segnalazione. |
| **Precondizioni** | Il responsabile è autenticato ed è visualizzata una segnalazione non chiusa. |
| **Postcondizioni** | La segnalazione (o il gruppo) è «chiusa» con motivazione e data; la data concorre al tempo di risposta; lo stato della zona è ricalcolato. |
| **Use Case inclusi** | UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Chiudi segnalazione». |
| 2 | Sistema | Chiede la motivazione: risolta da intervento, non pertinente, già risolta, duplicata. |
| 3 | Responsabile | Sceglie la motivazione ed eventualmente aggiunge una nota. |
| 4 | Sistema | Chiude la segnalazione, ricalcola lo stato della zona e registra l'operazione. |

**Flussi alternativi**
- **A1 – Chiusura automatica.** Quando un intervento collegato viene verificato con esito positivo (UC-73, UC-74), il sistema propone la chiusura delle segnalazioni collegate con motivazione «risolta da intervento».

**Eccezioni**
- **E1 – Intervento collegato non concluso.** Al passo 3, se si sceglie «risolta da intervento» ma l'intervento non è verificato, il sistema lo segnala e chiede conferma.

---

## UC-54 – Gestire un'emergenza
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-15, RF-07, RF-23

| | |
|---|---|
| **Obiettivo** | Valutare rapidamente un'emergenza segnalata (es. albero pericolante, ramo caduto) e decidere come intervenire. |
| **Precondizioni** | Il responsabile è autenticato; esiste una segnalazione classificata come emergenza, notificata con priorità alta. |
| **Postcondizioni** | L'emergenza è presa in carico e gestita con un intervento urgente oppure chiusa con motivazione; l'evidenza in mappa è rimossa alla chiusura; ogni decisione è registrata. Lo stato della zona non viene modificato automaticamente dall'emergenza. |
| **Use Case inclusi** | UC-49 Prendere in carico una segnalazione. |
| **Use Case estesi** | UC-57 Creare un intervento urgente da un'emergenza; Chiudere l'emergenza. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Apre la notifica di emergenza o seleziona il simbolo di emergenza sulla mappa. |
| 2 | Sistema | Mostra la segnalazione con testo, foto, posizione, elemento interessato, eventuali segnalazioni dello stesso gruppo e interventi già aperti sull'elemento. |
| 3 | Responsabile | Prende in carico l'emergenza (UC-49). |
| 4 | Sistema | Registra la presa in carico e la indica sulla mappa. |
| 5 | Responsabile | Decide di intervenire e avvia UC-57. |
| 6 | Sistema | Collega l'intervento urgente all'emergenza e mantiene l'evidenza in mappa fino alla chiusura dell'intervento. |

**Flussi alternativi**
- **A1 – Emergenza non confermata.** Al passo 5 il responsabile, dopo una verifica, ritiene che non si tratti di un'emergenza: chiude l'emergenza indicando il motivo oppure la riclassifica come segnalazione ordinaria (UC-50); il sistema rimuove l'evidenza in mappa.
- **A2 – Intervento già in corso.** Al passo 2, se esiste già un intervento aperto sull'elemento, il responsabile collega l'emergenza a quell'intervento (UC-52).

**Eccezioni**
- **E1 – Emergenza già gestita.** Al passo 3, se l'emergenza è già stata presa in carico da un altro responsabile, il sistema lo segnala indicando chi la sta gestendo.


# 4. Descrizione testuale degli Use Case – Parte 3 (RF-16 … RF-20)

---

# RF-16 – Creazione di un intervento

## UC-55 – Creare un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-16, RF-26

Use Case generale, specializzato da UC-56 e UC-57 e incluso in UC-36.

| | |
|---|---|
| **Obiettivo** | Registrare un nuovo lavoro su una zona o su specifici elementi. |
| **Precondizioni** | Il responsabile è autenticato; la zona è operativa. |
| **Postcondizioni** | L'intervento esiste nello stato «in attesa di assegnazione» con zona, eventuali elementi, tipo di lavoro, scadenza e richiedente; compare nella dashboard e nel calendario; l'operazione è registrata. |
| **Use Case inclusi** | Verificare interventi sovrapposti. |
| **Use Case estesi** | UC-80 Pianificare un intervento nel calendario; UC-62 Preparare una richiesta alla ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Avvia la creazione di un intervento (da consiglio, manualmente o da emergenza). |
| 2 | Sistema | Mostra il modulo con zona, elementi coinvolti, tipo di lavoro, descrizione, scadenza prevista, segnalazioni collegate e costo stimato. |
| 3 | Responsabile | Compila o verifica i dati e conferma. |
| 4 | Sistema | Verifica i campi obbligatori e la presenza di interventi sovrapposti sulla stessa zona e nello stesso periodo. |
| 5 | Sistema | Salva l'intervento nello stato «in attesa di assegnazione», collega le segnalazioni, aggiorna calendario e dashboard e registra l'operazione. |
| 6 | Sistema | Chiede se preparare subito la richiesta alla ditta (UC-62). |

**Flussi alternativi**
- **A1 – Sovrapposizione rilevata.** Al passo 4, se esiste un intervento sovrapposto, il sistema lo mostra; il responsabile può confermare comunque, modificare il periodo o collegare le segnalazioni all'intervento esistente.

**Eccezioni**
- **E1 – Dati obbligatori mancanti.** Al passo 4 il sistema evidenzia i campi da completare e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 5 il sistema mostra un messaggio di errore e non crea l'intervento.

---

## UC-56 – Creare un intervento manualmente
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-16

| | |
|---|---|
| **Obiettivo** | Avviare un lavoro non proposto dal sistema (es. segnalazione telefonica, decisione del responsabile, anomalia rilevata). |
| **Precondizioni** | Quelle di UC-55. |
| **Postcondizioni** | Quelle di UC-55; l'intervento è contrassegnato come creato manualmente (non da consiglio). |
| **Use Case inclusi** | Quelli di UC-55. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Nuovo intervento» dalla dashboard, dalla scheda zona, da una segnalazione o da un'anomalia. |
| 2 | Sistema | Mostra il modulo precompilando i dati disponibili dal punto di partenza (zona, elemento, segnalazione, anomalia). |
| 3 | Responsabile | Indica tipo di lavoro, descrizione, scadenza ed eventuale origine (es. segnalazione telefonica) e conferma. |
| 4 | Sistema | Prosegue come UC-55 dal passo 4. |

**Flussi alternativi**
- **A1 – Consiglio già presente.** Al passo 2, se per la zona esiste un consiglio attivo dello stesso tipo, il sistema lo segnala e propone di avviare i lavori da quel consiglio (UC-36).

**Eccezioni**
- Quelle di UC-55.

---

## UC-57 – Creare un intervento urgente da un'emergenza
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-16, RF-15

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
| 1 | Responsabile | Nella gestione dell'emergenza seleziona «Crea intervento urgente». |
| 2 | Sistema | Precompila zona, elemento, posizione, descrizione e fotografie dalla segnalazione, propone il tipo di lavoro e una scadenza ravvicinata. |
| 3 | Responsabile | Verifica e conferma. |
| 4 | Sistema | Prosegue come UC-55 dal passo 4, contrassegnando l'intervento come urgente, e propone subito la preparazione della richiesta alla ditta. |

**Flussi alternativi**
- – 

**Eccezioni**
- Quelle di UC-55.

---

# RF-17 – Approvazione degli interventi

Nota: l'attivazione del passaggio di approvazione, le condizioni e il ruolo competente sono da definire con il Comune (CLAR-01). Gli Use Case seguenti descrivono il comportamento quando il passaggio è attivo.

## UC-58 – Sottoporre una richiesta ad approvazione
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-17, RF-23

| | |
|---|---|
| **Obiettivo** | Ottenere l'autorizzazione del dirigente per una richiesta che soddisfa le condizioni di approvazione. |
| **Precondizioni** | Il responsabile ha preparato una richiesta (UC-62) che soddisfa le condizioni configurate (es. spesa prevista oltre soglia). |
| **Postcondizioni** | L'intervento è «in attesa di approvazione»; la richiesta non può essere inviata; il dirigente ha ricevuto una notifica. |
| **Use Case inclusi** | Verificare le condizioni di approvazione. |
| **Use Case estesi** | – (estende UC-62). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Al termine della preparazione della richiesta verifica le condizioni di approvazione configurate. |
| 2 | Sistema | Informa il responsabile che la richiesta richiede l'approvazione del dirigente e ne mostra il motivo. |
| 3 | Responsabile | Aggiunge eventuali note per il dirigente e seleziona «Invia in approvazione». |
| 4 | Sistema | Porta l'intervento nello stato «in attesa di approvazione», notifica il dirigente (UC-83) e registra l'operazione. |

**Flussi alternativi**
- **A1 – Richiesta modificata dopo il rifiuto.** Se la richiesta era stata respinta (UC-61), il responsabile la modifica e la sottopone di nuovo; il sistema conserva la cronologia delle versioni.

**Eccezioni**
- **E1 – Nessun dirigente attivo.** Al passo 4, se non esiste un dirigente con account attivo, il sistema lo segnala e avvisa l'amministratore.

---

## UC-59 – Consultare le richieste in attesa di approvazione
**Attore principale:** Dirigente · **Attori secondari:** – · **RF collegati:** RF-17

| | |
|---|---|
| **Obiettivo** | Sapere quali richieste attendono la propria approvazione. |
| **Precondizioni** | Il dirigente è autenticato. |
| **Postcondizioni** | È visualizzato l'elenco delle richieste in attesa. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-60 Approvare una richiesta; UC-61 Respingere una richiesta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Dirigente | Accede alla sezione «Approvazioni» o apre la notifica ricevuta. |
| 2 | Sistema | Mostra le richieste in attesa con zona, tipo di lavoro, ditta, spesa prevista, data di invio in approvazione e motivo dell'approvazione. |
| 3 | Dirigente | Seleziona una richiesta. |
| 4 | Sistema | Mostra il testo completo della richiesta, l'intervento, il consiglio e le segnalazioni collegate, i documenti allegati e le note del responsabile. |

**Flussi alternativi**
- **A1 – Storico delle approvazioni.** Al passo 2 il dirigente visualizza anche le richieste già approvate o respinte.

**Eccezioni**
- **E1 – Nessuna richiesta in attesa.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-60 – Approvare una richiesta di intervento
**Attore principale:** Dirigente · **Attori secondari:** – · **RF collegati:** RF-17, RF-26

| | |
|---|---|
| **Obiettivo** | Autorizzare l'invio della richiesta alla ditta. |
| **Precondizioni** | Il dirigente sta consultando una richiesta in attesa di approvazione (UC-59). |
| **Postcondizioni** | La richiesta è approvata e può essere inviata; il dirigente risulta come approvatore dell'intervento; il responsabile è notificato; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Dirigente | Seleziona «Approva». |
| 2 | Sistema | Chiede conferma con una nota facoltativa. |
| 3 | Dirigente | Conferma. |
| 4 | Sistema | Registra l'approvazione con autore e data, rende la richiesta inviabile e notifica il responsabile. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Richiesta modificata nel frattempo.** Al passo 4, se la richiesta è stata modificata dopo l'invio in approvazione, il sistema lo segnala e mostra la versione aggiornata.

---

## UC-61 – Respingere una richiesta di intervento
**Attore principale:** Dirigente · **Attori secondari:** – · **RF collegati:** RF-17, RF-26

| | |
|---|---|
| **Obiettivo** | Bloccare l'invio di una richiesta indicando il motivo. |
| **Precondizioni** | Il dirigente sta consultando una richiesta in attesa di approvazione (UC-59). |
| **Postcondizioni** | La richiesta è respinta e non può essere inviata; l'intervento torna «in attesa di assegnazione»; il responsabile è notificato con la motivazione; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Dirigente | Seleziona «Respingi». |
| 2 | Sistema | Chiede la motivazione. |
| 3 | Dirigente | Inserisce la motivazione e conferma. |
| 4 | Sistema | Registra il rifiuto, riporta l'intervento allo stato «in attesa di assegnazione» e notifica il responsabile. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Motivazione mancante.** Al passo 3 il sistema richiede la motivazione e non procede.

---

# RF-18 – Preparazione e invio della richiesta alla ditta

## UC-62 – Preparare una richiesta alla ditta
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-18, RF-17

| | |
|---|---|
| **Obiettivo** | Ottenere una richiesta completa e conforme al modello del Comune, pronta per l'invio. |
| **Precondizioni** | Il responsabile è autenticato; esiste un intervento «in attesa di assegnazione». |
| **Postcondizioni** | La richiesta è salvata come pronta per l'invio oppure, se soggetta ad approvazione, è stata sottoposta al dirigente. |
| **Use Case inclusi** | UC-63 Selezionare la ditta; UC-64 Compilare la richiesta con il supporto del sistema; Verificare la completezza della richiesta. |
| **Use Case estesi** | UC-58 Sottoporre una richiesta ad approvazione; UC-65 Inviare la richiesta alla ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Dall'intervento seleziona «Prepara richiesta». |
| 2 | Sistema | Avvia la selezione della ditta (UC-63). |
| 3 | Sistema | Precompila la richiesta con il modello della tipologia di lavoro (UC-64). |
| 4 | Responsabile | Verifica e modifica la richiesta, allega i documenti richiesti dal modello e seleziona «Salva». |
| 5 | Sistema | Verifica che i campi obbligatori siano compilati e che siano allegati i documenti previsti. |
| 6 | Sistema | Verifica le condizioni di approvazione. |
| 7 | Sistema | Salva la richiesta come pronta per l'invio e propone di inviarla (UC-65). |

**Flussi alternativi**
- **A1 – Approvazione necessaria.** Al passo 6, se le condizioni di approvazione sono soddisfatte, si avvia UC-58.
- **A2 – Salvataggio in bozza.** Al passo 4 il responsabile salva la richiesta incompleta come bozza; il sistema non esegue le verifiche e la richiesta resta modificabile.

**Eccezioni**
- **E1 – Richiesta incompleta.** Al passo 5 il sistema indica i campi e i documenti mancanti e torna al passo 4.
- **E2 – Modello non configurato.** Al passo 3, se per la tipologia di lavoro non esiste un modello, il sistema usa il modello generico e avvisa l'amministratore.

---

## UC-63 – Selezionare la ditta
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-18, RF-25

| | |
|---|---|
| **Obiettivo** | Scegliere una ditta competente per il lavoro e, se presente, titolare del contratto attivo per la zona. |
| **Precondizioni** | È in corso la preparazione di una richiesta (UC-62). |
| **Postcondizioni** | La ditta e il contatto di riferimento sono associati alla richiesta. |
| **Use Case inclusi** | Filtrare le ditte per competenza e contratto. |
| **Use Case estesi** | Consultare il dettaglio di una ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Mostra le ditte attive competenti per il tipo di lavoro, mettendo per prima quella con contratto o appalto attivo per la zona. |
| 2 | Sistema | Per ogni ditta mostra contatti, competenze, contratto e numero di interventi aperti. |
| 3 | Responsabile | Seleziona la ditta e il contatto. |
| 4 | Sistema | Associa la ditta alla richiesta. |

**Flussi alternativi**
- **A1 – Ditta diversa da quella del contratto.** Al passo 3, se il responsabile sceglie una ditta diversa da quella del contratto attivo per la zona, il sistema chiede una motivazione e la registra.

**Eccezioni**
- **E1 – Nessuna ditta competente.** Al passo 1, se nessuna ditta attiva è competente per il lavoro, il sistema lo segnala e suggerisce di contattare l'amministratore per aggiornare l'anagrafica.

---

## UC-64 – Compilare la richiesta con il supporto del sistema
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-18, RF-10

| | |
|---|---|
| **Obiettivo** | Ottenere rapidamente una descrizione completa dell'intervento, controllandone e correggendone il contenuto. |
| **Precondizioni** | È in corso la preparazione di una richiesta e la ditta è stata scelta (UC-63). |
| **Postcondizioni** | La richiesta contiene dati della zona, lavorazioni, scadenza, descrizione e riferimenti, verificati dal responsabile; il sistema conserva la proposta originaria e le modifiche. |
| **Use Case inclusi** | Applicare il modello di richiesta; Proporre lavorazioni e descrizione. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Applica il modello configurato per la tipologia di lavoro (campi obbligatori, documenti, passaggi). |
| 2 | Sistema | Inserisce dati della zona, elementi, lavori consigliati, scadenza proposta e riferimenti (contratto, intervento). |
| 3 | Sistema | Propone le lavorazioni principali e una descrizione dell'intervento sulla base delle segnalazioni e delle previsioni, indicando su quali dati si basa. |
| 4 | Responsabile | Controlla, modifica, aggiunge o elimina lavorazioni e testo. |
| 5 | Sistema | Aggiorna la richiesta e conserva sia la proposta sia la versione modificata. |

**Flussi alternativi**
- **A1 – Proposta rifiutata.** Al passo 4 il responsabile scarta la proposta del sistema e compila la descrizione manualmente.

**Eccezioni**
- **E1 – Proposta non disponibile.** Al passo 3, se il sistema non riesce a generare la proposta, lo segnala e lascia la richiesta con i soli dati del modello, compilabile manualmente.

---

## UC-65 – Inviare la richiesta alla ditta
**Attore principale:** Responsabile · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-18, RF-19

| | |
|---|---|
| **Obiettivo** | Trasmettere alla ditta la richiesta confermata attraverso il canale ufficiale del Comune. |
| **Precondizioni** | La richiesta è pronta per l'invio; se soggetta ad approvazione, è stata approvata (UC-60). |
| **Postcondizioni** | La richiesta è inviata dalla casella istituzionale; l'intervento è nello stato «richiesta inviata» con data di invio; la richiesta è visibile nella corrispondenza dell'intervento; l'operazione è registrata. |
| **Use Case inclusi** | Verificare la completezza della richiesta; Verificare l'approvazione. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Invia» sulla richiesta pronta. |
| 2 | Sistema | Mostra l'anteprima dell'email con destinatario, oggetto con il riferimento dell'intervento, testo e allegati e chiede la conferma esplicita. |
| 3 | Responsabile | Conferma l'invio. |
| 4 | Sistema | Verifica completezza e, se necessaria, approvazione. |
| 5 | Sistema | Invia la richiesta tramite la posta elettronica istituzionale. |
| 6 | Posta elettronica istituzionale | Conferma l'avvenuto invio. |
| 7 | Sistema | Porta l'intervento nello stato «richiesta inviata», archivia il messaggio nella corrispondenza e registra l'operazione. |

**Flussi alternativi**
- **A1 – Invio annullato.** Al passo 3 il responsabile annulla; la richiesta resta pronta per l'invio.

**Eccezioni**
- **E1 – Approvazione mancante.** Al passo 4, se l'approvazione è necessaria ma non è stata concessa, il sistema blocca l'invio e lo segnala.
- **E2 – Invio non riuscito.** Al passo 6, se la posta non conferma l'invio, il sistema lo segnala, lascia l'intervento nello stato precedente e consente di riprovare.

---

# RF-19 – Corrispondenza e avanzamento dell'intervento

## UC-66 – Ricevere una risposta della ditta
**Attore principale:** Posta elettronica istituzionale · **Attori secondari:** – · **RF collegati:** RF-19, RF-23

| | |
|---|---|
| **Obiettivo** | Rendere disponibile nella scheda dell'intervento la risposta inviata da una ditta. |
| **Precondizioni** | Il collegamento con la casella istituzionale è configurato; è arrivata un'email da una ditta in anagrafica. |
| **Postcondizioni** | La risposta è collegata all'intervento corrispondente e visibile nella corrispondenza, oppure è in attesa di associazione manuale; il responsabile è notificato. |
| **Use Case inclusi** | Riconoscere l'intervento di riferimento. |
| **Use Case estesi** | UC-68 Associare manualmente una risposta a un intervento. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Posta elettronica istituzionale | Rende disponibile al sistema un nuovo messaggio ricevuto da una ditta. |
| 2 | Sistema | Riconosce l'intervento di riferimento (riferimento nell'oggetto, mittente, conversazione). |
| 3 | Sistema | Collega il messaggio e gli allegati all'intervento. |
| 4 | Sistema | Notifica il responsabile della risposta ricevuta (UC-83), suggerendo l'eventuale aggiornamento di stato (es. «accettato dalla ditta»). |

**Flussi alternativi**
- **A1 – Intervento non riconosciuto.** Al passo 2, se l'intervento non può essere individuato con certezza, il sistema pone il messaggio tra le risposte da associare e notifica il responsabile (UC-68).

**Eccezioni**
- **E1 – Mittente sconosciuto.** Al passo 1, se il mittente non appartiene a nessuna ditta in anagrafica, il messaggio non viene acquisito dal sistema e resta nella casella istituzionale.
- **E2 – Casella non raggiungibile.** Il sistema registra l'errore, ritenta e, se persiste, avvisa l'amministratore.

---

## UC-67 – Consultare la corrispondenza di un intervento
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-19

| | |
|---|---|
| **Obiettivo** | Leggere in un unico punto tutte le comunicazioni relative a un lavoro. |
| **Precondizioni** | È visualizzato il dettaglio di un intervento (UC-41). |
| **Postcondizioni** | È visualizzata la corrispondenza dell'intervento. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-70 Sollecitare una ditta (solo Responsabile). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona la scheda «Corrispondenza» dell'intervento. |
| 2 | Sistema | Mostra in ordine cronologico richieste, solleciti e risposte con data, mittente, destinatario, testo e allegati. |
| 3 | Utente | Apre un messaggio o un allegato. |

**Flussi alternativi**
- **A1 – Nessuna comunicazione.** Al passo 2 il sistema indica che non sono ancora presenti comunicazioni.

**Eccezioni**
- **E1 – Allegato non disponibile.** Al passo 3 il sistema lo segnala.

---

## UC-68 – Associare manualmente una risposta a un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-19

| | |
|---|---|
| **Obiettivo** | Collegare all'intervento corretto una risposta che il sistema non ha riconosciuto. |
| **Precondizioni** | Il responsabile è autenticato; esiste almeno una risposta da associare. |
| **Postcondizioni** | La risposta è collegata all'intervento scelto ed è visibile nella sua corrispondenza; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-66). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Apre l'elenco «Risposte da associare». |
| 2 | Sistema | Mostra le risposte con mittente, data, oggetto e gli interventi aperti più probabili per quella ditta. |
| 3 | Responsabile | Seleziona una risposta e l'intervento corretto. |
| 4 | Sistema | Collega la risposta all'intervento e registra l'operazione. |

**Flussi alternativi**
- **A1 – Risposta non pertinente.** Al passo 3 il responsabile indica che la risposta non riguarda alcun intervento; il sistema la archivia fra i messaggi non pertinenti.

**Eccezioni**
- – 

---

## UC-69 – Aggiornare lo stato di un intervento
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-19, RF-20

| | |
|---|---|
| **Obiettivo** | Registrare l'avanzamento comunicato dalla ditta (accettazione, inizio, conclusione). |
| **Precondizioni** | Il responsabile è autenticato; l'intervento è almeno nello stato «richiesta inviata». |
| **Postcondizioni** | L'intervento è nel nuovo stato con data e riferimento alla comunicazione; dashboard e calendario sono aggiornati; se concluso, l'intervento è «concluso in attesa di verifica». |
| **Use Case inclusi** | Verificare la transizione di stato. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Nel dettaglio dell'intervento seleziona «Aggiorna stato». |
| 2 | Sistema | Mostra gli stati successivi ammessi (richiesta inviata → accettato dalla ditta → in corso → concluso in attesa di verifica). |
| 3 | Responsabile | Seleziona il nuovo stato, indica la data ed eventualmente collega la comunicazione della ditta. |
| 4 | Sistema | Verifica che la transizione sia ammessa, aggiorna lo stato e registra l'operazione. |
| 5 | Sistema | Se il nuovo stato è «concluso in attesa di verifica», mantiene la zona nello stato precedente con l'indicatore di verifica in corso e notifica il responsabile della verifica da eseguire. |

**Flussi alternativi**
- **A1 – Rifiuto della ditta.** Al passo 3, se la ditta ha rifiutato la richiesta, il responsabile lo indica; l'intervento torna «in attesa di assegnazione» per la scelta di un'altra ditta.
- **A2 – Aggiornamento di date e costi.** Al passo 3 il responsabile aggiorna anche le date effettive di inizio e fine e il costo preventivato comunicato dalla ditta.

**Eccezioni**
- **E1 – Transizione non ammessa.** Al passo 4, se lo stato scelto non è ammesso dallo stato corrente, il sistema lo segnala e non aggiorna l'intervento.

---

## UC-70 – Sollecitare una ditta
**Attore principale:** Responsabile · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-19, RF-20

| | |
|---|---|
| **Obiettivo** | Sollecitare la ditta per un lavoro in ritardo o per le correzioni richieste dopo una verifica negativa. |
| **Precondizioni** | Il responsabile è autenticato; l'intervento è in ritardo, senza risposta oppure respinto in verifica. |
| **Postcondizioni** | Il sollecito è inviato e archiviato nella corrispondenza dell'intervento; l'operazione è registrata. |
| **Use Case inclusi** | Precompilare il sollecito. |
| **Use Case estesi** | – (estende UC-67 e UC-75). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Sollecita» su un intervento (dalla dashboard, dalla corrispondenza o dopo una verifica negativa). |
| 2 | Sistema | Precompila il sollecito con riferimento all'intervento, scadenza superata o correzioni richieste. |
| 3 | Responsabile | Modifica il testo se necessario e conferma l'invio. |
| 4 | Sistema | Invia il sollecito tramite la posta elettronica istituzionale. |
| 5 | Sistema | Archivia il sollecito nella corrispondenza, registra l'operazione e aggiorna il numero di solleciti dell'intervento. |

**Flussi alternativi**
- **A1 – Nuova scadenza.** Al passo 3 il responsabile indica una nuova scadenza concordata; il sistema la aggiorna conservando quella originaria.

**Eccezioni**
- **E1 – Invio non riuscito.** Al passo 4 il sistema lo segnala e consente di riprovare.

---

# RF-20 – Verifica di fine lavori

## UC-71 – Consultare gli interventi in attesa di verifica
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-20

| | |
|---|---|
| **Obiettivo** | Sapere quali lavori conclusi devono essere verificati. |
| **Precondizioni** | Il responsabile è autenticato. |
| **Postcondizioni** | È visualizzato l'elenco degli interventi «concluso in attesa di verifica». |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-72 Registrare l'esito della verifica. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Accede alla sezione «Verifiche» o apre la notifica di lavoro concluso. |
| 2 | Sistema | Mostra gli interventi in attesa di verifica con zona, tipo, ditta, data di conclusione e giorni di attesa. |
| 3 | Responsabile | Seleziona un intervento. |
| 4 | Sistema | Mostra il dettaglio dell'intervento con le comunicazioni della ditta e le eventuali foto inviate. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna verifica in attesa.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-72 – Registrare l'esito della verifica
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-20, RF-26

Use Case generale, specializzato da UC-73, UC-74 e UC-75. La verifica sul posto può essere eseguita dal responsabile o da un tecnico incaricato; l'esito è sempre registrato dal responsabile.

| | |
|---|---|
| **Obiettivo** | Documentare l'esito del controllo dei lavori conclusi. |
| **Precondizioni** | Il responsabile è autenticato; l'intervento è «concluso in attesa di verifica». |
| **Postcondizioni** | L'esito della verifica è registrato con data, autore, esecutore del sopralluogo, fotografie e note; l'intervento e la zona sono aggiornati secondo l'esito. |
| **Use Case inclusi** | UC-43 Allegare documenti e fotografie; Registrare l'esito. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona «Registra verifica» sull'intervento. |
| 2 | Sistema | Mostra il modulo con data del sopralluogo, esecutore (responsabile o tecnico incaricato), esito, note e caricamento delle fotografie. |
| 3 | Responsabile | Compila il modulo, allega le fotografie scattate in loco e sceglie l'esito (vedi UC-73, UC-74, UC-75). |
| 4 | Sistema | Verifica i dati obbligatori e registra la verifica. |

**Flussi alternativi**
- **A1 – Verifica senza fotografie.** Al passo 3, se non vengono allegate fotografie, il sistema chiede conferma e una nota esplicativa.

**Eccezioni**
- **E1 – Dati mancanti.** Al passo 4 il sistema indica i dati mancanti e torna al passo 3.
- **E2 – Errore di salvataggio.** Al passo 4 il sistema mostra un messaggio di errore; l'intervento resta in attesa di verifica.

---

## UC-73 – Approvare i lavori
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-20, RF-09, RF-12

| | |
|---|---|
| **Obiettivo** | Chiudere un intervento eseguito correttamente e aggiornare lo stato reale della zona. |
| **Precondizioni** | Quelle di UC-72. |
| **Postcondizioni** | L'intervento è «verificato» e chiuso, inserito nello storico; la data di fine lavori è il nuovo riferimento per la frequenza di manutenzione; lo stato della zona è ricalcolato; le segnalazioni collegate sono proposte per la chiusura; l'eventuale emergenza collegata è chiusa. |
| **Use Case inclusi** | Quelli di UC-72; UC-30 Aggiornare lo stato delle zone. |
| **Use Case estesi** | UC-53 Chiudere una segnalazione. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Nel modulo di verifica sceglie l'esito «Approvato». |
| 2 | Sistema | Chiede conferma della data di fine lavori e del costo finale. |
| 3 | Responsabile | Conferma o corregge data e costo. |
| 4 | Sistema | Porta l'intervento a «verificato», lo chiude e lo inserisce nello storico. |
| 5 | Sistema | Aggiorna il riferimento per la frequenza di manutenzione, ricalcola lo stato della zona (UC-30) e rimuove l'indicatore di verifica in corso. |
| 6 | Sistema | Propone la chiusura delle segnalazioni collegate (UC-53) e chiude l'eventuale emergenza collegata. |

**Flussi alternativi**
- – 

**Eccezioni**
- Quelle di UC-72.

---

## UC-74 – Approvare i lavori con riserva
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-20

| | |
|---|---|
| **Obiettivo** | Chiudere un intervento sostanzialmente eseguito, annotando le carenze non bloccanti. |
| **Precondizioni** | Quelle di UC-72. |
| **Postcondizioni** | Quelle di UC-73; l'intervento riporta la riserva, visibile nello storico e nel dettaglio. |
| **Use Case inclusi** | Quelli di UC-73. |
| **Use Case estesi** | UC-56 Creare un intervento manualmente (per le carenze). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Nel modulo di verifica sceglie l'esito «Approvato con riserva». |
| 2 | Sistema | Richiede la descrizione della riserva. |
| 3 | Responsabile | Descrive la riserva e conferma. |
| 4 | Sistema | Prosegue come UC-73 dal passo 2, registrando la riserva. |

**Flussi alternativi**
- **A1 – Intervento integrativo.** Al termine il responsabile sceglie di creare un intervento per le carenze rilevate (UC-56).

**Eccezioni**
- **E1 – Riserva non descritta.** Al passo 3 il sistema richiede la descrizione e non procede.

---

## UC-75 – Respingere i lavori
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-20, RF-19

| | |
|---|---|
| **Obiettivo** | Riaprire un intervento non eseguito correttamente e richiedere le correzioni alla ditta. |
| **Precondizioni** | Quelle di UC-72. |
| **Postcondizioni** | L'intervento torna «in corso» con l'esito negativo e le correzioni richieste registrati; la zona mantiene lo stato precedente; la ditta può essere sollecitata. |
| **Use Case inclusi** | Quelli di UC-72. |
| **Use Case estesi** | UC-70 Sollecitare una ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Nel modulo di verifica sceglie l'esito «Respinto». |
| 2 | Sistema | Richiede la descrizione delle correzioni da eseguire e una nuova scadenza. |
| 3 | Responsabile | Descrive le correzioni, indica la scadenza e conferma. |
| 4 | Sistema | Registra l'esito, riporta l'intervento allo stato «in corso» e mantiene la zona nello stato precedente. |
| 5 | Sistema | Propone di inviare subito un sollecito alla ditta con le correzioni richieste (UC-70). |

**Flussi alternativi**
- **A1 – Sollecito rimandato.** Al passo 5 il responsabile rinvia il sollecito; l'intervento compare in dashboard come «correzioni richieste».

**Eccezioni**
- **E1 – Correzioni non descritte.** Al passo 3 il sistema richiede la descrizione e non procede.


# 4. Descrizione testuale degli Use Case – Parte 4 (RF-21 … RF-26)

---

# RF-21 – Dashboard lavori e indicatori

## UC-76 – Consultare la dashboard lavori
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-21, RF-19

| | |
|---|---|
| **Obiettivo** | Avere sotto controllo l'insieme dei lavori, in particolare quelli in ritardo. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | È visualizzata la dashboard con l'elenco dei lavori e il loro stato. |
| **Use Case inclusi** | Individuare i lavori in ritardo. |
| **Use Case estesi** | Filtrare i lavori; UC-41 Consultare il dettaglio di un intervento; UC-70 Sollecitare una ditta (solo Responsabile). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Dashboard lavori». |
| 2 | Sistema | Mostra l'elenco dei lavori con zona, tipo, ditta, date, costo e stato (in attesa di assegnazione, in attesa di approvazione, richiesta inviata, accettato, in corso, concluso in attesa di verifica, verificato). |
| 3 | Sistema | Mette in evidenza, in cima e con apposito simbolo, i lavori in ritardo rispetto alla scadenza. |
| 4 | Sistema | Mostra un riepilogo con il numero di lavori per stato. |
| 5 | Utente | Filtra per stato, zona, ditta o periodo, oppure seleziona un lavoro per aprirne il dettaglio. |

**Flussi alternativi**
- **A1 – Sollecito dal ritardo.** Al passo 5 il responsabile seleziona «Sollecita» su un lavoro in ritardo; si avvia UC-70.
- **A2 – Dirigente.** Per il dirigente i comandi operativi non sono mostrati; sono invece evidenziate le richieste in attesa della sua approvazione.

**Eccezioni**
- **E1 – Nessun lavoro.** Al passo 2 il sistema mostra un messaggio informativo.
- **E2 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-77 – Consultare gli indicatori
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-21, RF-11

| | |
|---|---|
| **Obiettivo** | Disporre di dati affidabili per il controllo dell'attività e la rendicontazione. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | Sono visualizzati gli indicatori calcolati sui dati del periodo predefinito. |
| **Use Case inclusi** | Calcolare gli indicatori. |
| **Use Case estesi** | UC-78 Filtrare gli indicatori; Esportare gli indicatori. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Nella dashboard seleziona la scheda «Indicatori». |
| 2 | Sistema | Calcola e mostra per il periodo predefinito: tempo medio di risposta alle segnalazioni (presa in carico e chiusura), tempo medio di risposta delle ditte, ditte più utilizzate con numero di interventi e spesa, distribuzione delle zone per stato. |
| 3 | Sistema | Mostra la spesa per periodo e per tipologia di lavoro, il numero di interventi programmati rispetto a quelli urgenti, il numero di interventi in ritardo e la percentuale di consigli accettati e giudicati utili. |
| 4 | Utente | Seleziona un indicatore per vederne il dettaglio e i dati da cui è calcolato. |

**Flussi alternativi**
- **A1 – Esportazione.** Al passo 4 l'utente esporta gli indicatori come documento di riepilogo.

**Eccezioni**
- **E1 – Dati insufficienti.** Al passo 2, se per un indicatore non ci sono dati nel periodo, il sistema mostra «dati non disponibili» per quell'indicatore.

---

## UC-78 – Filtrare gli indicatori
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-21

| | |
|---|---|
| **Obiettivo** | Analizzare gli indicatori per un periodo, una zona o una ditta. |
| **Precondizioni** | Sono visualizzati gli indicatori (UC-77). |
| **Postcondizioni** | Gli indicatori sono ricalcolati con i filtri scelti; i filtri attivi sono indicati. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-77). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Imposta periodo, zona e/o ditta. |
| 2 | Sistema | Ricalcola tutti gli indicatori con i filtri scelti e li mostra con l'indicazione dei filtri attivi. |

**Flussi alternativi**
- **A1 – Confronto tra periodi.** Al passo 1 l'utente sceglie un secondo periodo di confronto; il sistema mostra i due valori affiancati.

**Eccezioni**
- **E1 – Periodo non valido.** Al passo 1, se la data di inizio è successiva a quella di fine, il sistema lo segnala.

---

# RF-22 – Calendario della manutenzione

## UC-79 – Consultare il calendario della manutenzione
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-22

| | |
|---|---|
| **Obiettivo** | Vedere i lavori programmati e le attività stagionali ricorrenti di un periodo. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | È visualizzato il calendario del periodo scelto. |
| **Use Case inclusi** | Generare le scadenze attese. |
| **Use Case estesi** | UC-81 Consultare le sovrapposizioni; UC-82 Consultare carico di lavoro e spesa prevista; Filtrare il calendario. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Calendario». |
| 2 | Sistema | Mostra il mese corrente con gli interventi programmati e le scadenze attese generate da frequenze e finestre stagionali (sfalci, potature invernali, trattamenti, controlli, spegnimento e riattivazione delle fontane), distinti per tipo. |
| 3 | Utente | Cambia vista (settimana, mese, anno) o periodo, o filtra per zona e tipo di lavoro. |
| 4 | Sistema | Aggiorna il calendario. |
| 5 | Utente | Seleziona una voce. |
| 6 | Sistema | Mostra il dettaglio dell'intervento o della scadenza attesa, con la zona interessata. |

**Flussi alternativi**
- **A1 – Scadenza attesa non coperta.** Al passo 6, se la scadenza attesa non ha ancora un intervento, il responsabile può creare l'intervento (UC-56) o pianificarlo (UC-80).

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-80 – Pianificare un intervento nel calendario
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-22, RF-16

| | |
|---|---|
| **Obiettivo** | Fissare il periodo di esecuzione di un intervento. |
| **Precondizioni** | Il responsabile è autenticato; esiste un intervento non concluso o una scadenza attesa. |
| **Postcondizioni** | L'intervento ha un periodo programmato visibile nel calendario; le eventuali sovrapposizioni sono state segnalate. |
| **Use Case inclusi** | Verificare interventi sovrapposti. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Seleziona un intervento o una scadenza attesa e sceglie «Pianifica». |
| 2 | Sistema | Mostra il calendario della zona con i lavori già previsti e la finestra stagionale consigliata. |
| 3 | Responsabile | Sceglie il periodo di esecuzione e conferma. |
| 4 | Sistema | Verifica le sovrapposizioni con altri interventi nella stessa zona e nello stesso periodo. |
| 5 | Sistema | Salva la pianificazione e aggiorna calendario e dashboard. |

**Flussi alternativi**
- **A1 – Da scadenza attesa.** Al passo 1, se si parte da una scadenza attesa senza intervento, il sistema crea prima l'intervento (UC-56).
- **A2 – Fuori finestra stagionale.** Al passo 3, se il periodo è fuori dalla finestra stagionale configurata, il sistema lo segnala e chiede conferma.

**Eccezioni**
- **E1 – Sovrapposizione.** Al passo 4 il sistema mostra l'intervento sovrapposto; il responsabile può scegliere un altro periodo o confermare.

---

## UC-81 – Consultare le sovrapposizioni
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-22

| | |
|---|---|
| **Obiettivo** | Individuare lavori in conflitto, ad esempio ditte diverse nella stessa zona nello stesso periodo. |
| **Precondizioni** | È visualizzato il calendario (UC-79). |
| **Postcondizioni** | Sono visualizzate le sovrapposizioni del periodo. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-79). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Attiva la vista «Sovrapposizioni». |
| 2 | Sistema | Evidenzia nel calendario gli interventi sovrapposti e ne mostra l'elenco con zona, periodo e ditte coinvolte. |
| 3 | Responsabile | Seleziona una sovrapposizione e, se necessario, ripianifica uno degli interventi (UC-80). |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna sovrapposizione.** Al passo 2 il sistema indica che nel periodo non ci sono sovrapposizioni.

---

## UC-82 – Consultare carico di lavoro e spesa prevista
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-22, RF-21

| | |
|---|---|
| **Obiettivo** | Valutare quanto lavoro e quanta spesa sono previsti in un periodo, anche per la pianificazione del budget. |
| **Precondizioni** | È visualizzato il calendario (UC-79). |
| **Postcondizioni** | Sono visualizzati numero di interventi e spesa prevista per il periodo. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-79). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona «Carico e spesa» per il periodo visualizzato. |
| 2 | Sistema | Mostra per ogni mese del periodo il numero di interventi programmati e di scadenze attese, suddivisi per tipo di lavoro, e la spesa prevista sulla base dei costi preventivati. |

**Flussi alternativi**
- **A1 – Costi non disponibili.** Al passo 2, per gli interventi senza costo preventivato, il sistema li conteggia separatamente come «costo non stimato».

**Eccezioni**
- – 

---

# RF-23 – Notifiche e scadenze

## UC-83 – Ricevere una notifica
**Attore principale:** Responsabile, Dirigente (beneficiari) · **Attori secondari:** Posta elettronica istituzionale · **RF collegati:** RF-23

La notifica è generata dal sistema al verificarsi di un evento; l'attore principale è chi la riceve.

| | |
|---|---|
| **Obiettivo** | Essere avvisato di ciò che richiede attenzione, distinguendo ciò che è urgente. |
| **Precondizioni** | Si è verificato un evento previsto: per il responsabile intervento prossimo alla scadenza o scaduto, zona passata al rosso, segnalazione di emergenza, risposta di una ditta, lavoro concluso in attesa di verifica, inizio di una finestra stagionale; per il dirigente approvazione in attesa o ritardo significativo. |
| **Postcondizioni** | La notifica è presente nel centro notifiche del destinatario con il livello di importanza; se ad alta priorità è stata evidenziata nell'applicazione e inviata per email. |
| **Use Case inclusi** | Determinare destinatari e livello di importanza. |
| **Use Case estesi** | Inviare la notifica per email. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Sistema | Rileva un evento previsto. |
| 2 | Sistema | Determina i destinatari in base al ruolo e il livello di importanza secondo la configurazione. |
| 3 | Sistema | Crea la notifica con descrizione dell'evento e collegamento all'oggetto (zona, intervento, segnalazione, richiesta). |
| 4 | Sistema | Inserisce la notifica nel centro notifiche e aggiorna il contatore delle notifiche non lette. |
| 5 | Utente | Visualizza l'avviso nell'applicazione. |

**Flussi alternativi**
- **A1 – Alta priorità.** Al passo 4, se la notifica è ad alta priorità (es. emergenza), il sistema la mostra in evidenza a tutto schermo nell'applicazione e la inoltra anche per email tramite la posta elettronica istituzionale.
- **A2 – Utente non collegato.** Al passo 5, se l'utente non è collegato, troverà la notifica al successivo accesso (UC-05 A2); le notifiche ad alta priorità gli arrivano comunque per email.

**Eccezioni**
- **E1 – Invio email non riuscito.** Nell'A1, se l'email non può essere inviata, il sistema registra l'errore, ritenta e mantiene la notifica in evidenza nell'applicazione.

---

## UC-84 – Consultare il centro notifiche
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-23

| | |
|---|---|
| **Obiettivo** | Rivedere tutte le notifiche ricevute. |
| **Precondizioni** | L'utente è autenticato come responsabile o dirigente. |
| **Postcondizioni** | Le notifiche consultate risultano lette. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-85 Aprire l'oggetto di una notifica; Filtrare le notifiche. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Apre il centro notifiche. |
| 2 | Sistema | Mostra le notifiche in ordine di importanza e data, distinguendo con icona e testo il livello di importanza e lo stato letta/non letta. |
| 3 | Utente | Filtra per livello di importanza, tipo di evento o stato, oppure segna una o più notifiche come lette. |
| 4 | Sistema | Aggiorna l'elenco e il contatore. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna notifica.** Al passo 2 il sistema mostra un messaggio informativo.

---

## UC-85 – Aprire l'oggetto di una notifica
**Attore principale:** Responsabile, Dirigente · **Attori secondari:** – · **RF collegati:** RF-23

| | |
|---|---|
| **Obiettivo** | Raggiungere direttamente la zona, l'intervento, la segnalazione o la richiesta a cui la notifica si riferisce. |
| **Precondizioni** | È visualizzata una notifica (UC-83 o UC-84). |
| **Postcondizioni** | È aperta la schermata dell'oggetto della notifica; la notifica è letta. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-84). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Seleziona una notifica. |
| 2 | Sistema | Segna la notifica come letta e apre la schermata dell'oggetto collegato (es. UC-29, UC-41, UC-54, UC-59). |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Oggetto non più disponibile o non consentito.** Al passo 2, se l'oggetto è stato archiviato o non è accessibile al ruolo, il sistema lo segnala.

---

# RF-24 – Configurazione dei parametri

## UC-86 – Configurare il calcolo dello stato delle zone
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
| 1 | Amministratore | Accede a «Configurazione → Stato delle zone». |
| 2 | Sistema | Mostra i pesi dei fattori, le soglie verde/giallo/rosso e il limite oltre il quale i dati sono considerati non aggiornati. |
| 3 | Amministratore | Modifica i valori. |
| 4 | Sistema | Verifica la coerenza (es. soglie crescenti, pesi nell'intervallo ammesso). |
| 5 | Amministratore | Conferma. |
| 6 | Sistema | Salva i parametri, ricalcola lo stato delle zone (UC-30) e registra la modifica. |

**Flussi alternativi**
- **A1 – Simulazione.** Al passo 5 l'amministratore seleziona «Simula»; il sistema mostra quante zone cambierebbero stato senza salvare.
- **A2 – Ripristino.** L'amministratore ripristina una configurazione precedente dallo storico delle modifiche.

**Eccezioni**
- **E1 – Valori incoerenti.** Al passo 4 il sistema indica i valori non validi e torna al passo 3.

---

## UC-87 – Configurare tipologie, frequenze e finestre stagionali
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-24, RF-22, RF-05, RF-06

| | |
|---|---|
| **Obiettivo** | Definire le tipologie di zona e di elemento e le manutenzioni attese per ciascuna. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | Tipologie, frequenze e finestre stagionali sono aggiornate; le scadenze attese nel calendario e lo stato delle zone interessate sono ricalcolati; la modifica è registrata. |
| **Use Case inclusi** | Verificare la coerenza dei parametri. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede a «Configurazione → Tipologie e manutenzioni». |
| 2 | Sistema | Mostra le tipologie di zona e di elemento con, per ciascun tipo di lavoro, frequenza attesa e finestra stagionale (es. spegnimento fontane: dal … al …). |
| 3 | Amministratore | Aggiunge una tipologia o modifica frequenze e finestre e conferma. |
| 4 | Sistema | Verifica i dati, salva, rigenera le scadenze attese, ricalcola lo stato delle zone interessate e registra la modifica. |

**Flussi alternativi**
- **A1 – Tipologia in uso.** Al passo 3, se si tenta di eliminare una tipologia assegnata a zone o elementi, il sistema lo impedisce e propone di disattivarla.

**Eccezioni**
- **E1 – Dati non validi.** Al passo 4 (es. finestra con fine precedente all'inizio) il sistema lo segnala e torna al passo 3.

---

## UC-88 – Configurare i modelli di richiesta
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-24, RF-18, RF-17

| | |
|---|---|
| **Obiettivo** | Definire una sola volta, per ciascuna tipologia di lavoro, la forma della richiesta secondo le procedure del Comune. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | Il modello è salvato e viene utilizzato per le nuove richieste; le richieste già inviate non cambiano; la modifica è registrata. |
| **Use Case inclusi** | Verificare la completezza del modello. |
| **Use Case estesi** | Configurare le condizioni di approvazione (CLAR-01). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede a «Configurazione → Modelli di richiesta» e seleziona una tipologia di lavoro. |
| 2 | Sistema | Mostra il modello con testo base, campi obbligatori, documenti da allegare e passaggi di approvazione. |
| 3 | Amministratore | Modifica il modello e conferma. |
| 4 | Sistema | Verifica che il modello contenga almeno i campi minimi (zona, lavori, scadenza, riferimenti) e lo salva come nuova versione. |

**Flussi alternativi**
- **A1 – Nuovo modello.** Al passo 1 l'amministratore crea un modello per una tipologia che non ne ha, partendo dal modello generico.
- **A2 – Condizioni di approvazione.** Al passo 3 l'amministratore imposta le condizioni (es. soglia di spesa) che attivano l'approvazione del dirigente.

**Eccezioni**
- **E1 – Modello incompleto.** Al passo 4 il sistema indica i campi minimi mancanti.

---

## UC-89 – Configurare acquisizione segnalazioni e notifiche
**Attore principale:** Amministratore · **Attori secondari:** Portale segnalazioni · **RF collegati:** RF-24, RF-14, RF-15, RF-23

| | |
|---|---|
| **Obiettivo** | Impostare periodicità dell'acquisizione, intervallo entro cui la programmazione prevale e livelli di importanza delle notifiche. |
| **Precondizioni** | L'amministratore è autenticato. |
| **Postcondizioni** | I parametri sono aggiornati e si applicano dalle successive acquisizioni e notifiche; la modifica è registrata. |
| **Use Case inclusi** | Verificare la coerenza dei parametri. |
| **Use Case estesi** | Verificare il collegamento con il portale. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Accede a «Configurazione → Segnalazioni e notifiche». |
| 2 | Sistema | Mostra periodo di acquisizione, intervallo di prevalenza della programmazione e, per ogni tipo di evento, il livello di importanza della notifica. |
| 3 | Amministratore | Modifica i valori e conferma. |
| 4 | Sistema | Verifica che il periodo di acquisizione non superi i sette giorni, salva i parametri e registra la modifica. |

**Flussi alternativi**
- **A1 – Verifica del collegamento.** Al passo 3 l'amministratore seleziona «Verifica collegamento»; il sistema interroga il portale delle segnalazioni e ne mostra l'esito.

**Eccezioni**
- **E1 – Periodo non ammesso.** Al passo 4, se il periodo supera i sette giorni, il sistema lo segnala e non salva.

---

## UC-90 – Modificare i parametri operativi consentiti
**Attore principale:** Responsabile · **Attori secondari:** – · **RF collegati:** RF-24

| | |
|---|---|
| **Obiettivo** | Adeguare i parametri operativi a lui consentiti senza dover passare dall'amministratore. |
| **Precondizioni** | Il responsabile è autenticato; l'amministratore ha reso modificabili dal responsabile alcuni parametri (insieme da definire – CLAR-03). |
| **Postcondizioni** | I parametri consentiti sono aggiornati con gli stessi effetti delle modifiche dell'amministratore; la modifica è registrata. |
| **Use Case inclusi** | Verificare la coerenza dei parametri. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Responsabile | Accede a «Impostazioni operative». |
| 2 | Sistema | Mostra solo i parametri che il responsabile può modificare, con i valori correnti. |
| 3 | Responsabile | Modifica i valori e conferma. |
| 4 | Sistema | Verifica la coerenza, salva, applica gli effetti (es. ricalcolo delle scadenze o dello stato) e registra la modifica. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Valori non validi.** Al passo 4 il sistema lo segnala e torna al passo 3.

---

# RF-25 – Anagrafica delle ditte

## UC-91 – Consultare l'anagrafica delle ditte
**Attore principale:** Responsabile, Amministratore · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Conoscere le ditte incaricate dal Comune, i loro contatti, competenze e contratti. |
| **Precondizioni** | L'utente è autenticato come responsabile o amministratore. |
| **Postcondizioni** | È visualizzato l'elenco o il dettaglio delle ditte. |
| **Use Case inclusi** | – |
| **Use Case estesi** | Filtrare le ditte; UC-92, UC-93, UC-94 (solo Amministratore). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Ditte». |
| 2 | Sistema | Mostra l'elenco con ragione sociale, competenze, stato (attiva/disattivata) e contratti attivi. |
| 3 | Utente | Filtra per competenza o cerca per nome e seleziona una ditta. |
| 4 | Sistema | Mostra contatti, competenze, contratti con zone e periodo di validità, interventi aperti e conclusi. |

**Flussi alternativi**
- – 

**Eccezioni**
- **E1 – Nessuna ditta.** Al passo 2 il sistema indica che l'anagrafica è vuota.

---

## UC-92 – Inserire o modificare una ditta
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Registrare o aggiornare i dati di una ditta incaricata dal Comune. |
| **Precondizioni** | L'amministratore è autenticato; dispone dei dati della ditta (individuata dal Comune, es. tramite bando – CLAR-02). |
| **Postcondizioni** | La ditta è registrata o aggiornata ed è selezionabile per le richieste compatibili con le sue competenze; l'operazione è registrata. |
| **Use Case inclusi** | Verificare l'unicità della ditta. |
| **Use Case estesi** | UC-93 Gestire i contratti di una ditta. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Nuova ditta» o «Modifica» su una ditta esistente. |
| 2 | Sistema | Mostra il modulo con ragione sociale, partita IVA, contatti (email per le richieste, telefono, referente) e competenze (tipologie di lavoro). |
| 3 | Amministratore | Compila i dati e conferma. |
| 4 | Sistema | Verifica i campi obbligatori e che non esista già una ditta con la stessa partita IVA. |
| 5 | Sistema | Salva la ditta e registra l'operazione. |

**Flussi alternativi**
- **A1 – Cambio dell'email di contatto.** Al passo 3, se cambia l'email per le richieste, il sistema la usa per i nuovi invii e continua a riconoscere anche l'indirizzo precedente per le risposte già in corso.

**Eccezioni**
- **E1 – Dati mancanti o ditta già presente.** Al passo 4 il sistema lo segnala e torna al passo 3.

---

## UC-93 – Gestire i contratti di una ditta
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-25, RF-18

| | |
|---|---|
| **Obiettivo** | Associare a una ditta gli appalti o contratti attivi, con zone e periodo di validità. |
| **Precondizioni** | L'amministratore è autenticato ed è selezionata una ditta. |
| **Postcondizioni** | Il contratto è registrato; per le zone coperte la ditta viene proposta per prima nelle richieste del tipo di lavoro previsto; l'operazione è registrata. |
| **Use Case inclusi** | Verificare sovrapposizioni tra contratti. |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Nel dettaglio della ditta seleziona «Aggiungi contratto». |
| 2 | Sistema | Mostra il modulo con riferimento del contratto, tipologie di lavoro coperte, zone, data di inizio e di fine. |
| 3 | Amministratore | Compila i dati, seleziona le zone e conferma. |
| 4 | Sistema | Verifica che le date siano coerenti e che le stesse zone e tipologie non siano già coperte da un altro contratto nello stesso periodo. |
| 5 | Sistema | Salva il contratto e registra l'operazione. |

**Flussi alternativi**
- **A1 – Modifica o chiusura anticipata.** Al passo 1 l'amministratore modifica un contratto esistente o ne anticipa la scadenza.

**Eccezioni**
- **E1 – Contratti sovrapposti.** Al passo 4 il sistema mostra il contratto in conflitto e chiede di correggere i dati o confermare esplicitamente.
- **E2 – Date non valide.** Al passo 4 il sistema lo segnala.

---

## UC-94 – Disattivare una ditta
**Attore principale:** Amministratore · **Attori secondari:** – · **RF collegati:** RF-25

| | |
|---|---|
| **Obiettivo** | Escludere una ditta dalle nuove richieste mantenendone lo storico. |
| **Precondizioni** | L'amministratore è autenticato ed è selezionata una ditta attiva. |
| **Postcondizioni** | La ditta è disattivata: non compare tra le ditte selezionabili, ma resta associata agli interventi registrati; l'operazione è registrata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Amministratore | Seleziona «Disattiva» sulla ditta. |
| 2 | Sistema | Chiede conferma e motivazione, segnalando gli eventuali interventi aperti affidati alla ditta. |
| 3 | Amministratore | Inserisce la motivazione e conferma. |
| 4 | Sistema | Disattiva la ditta e registra l'operazione. |

**Flussi alternativi**
- **A1 – Riattivazione.** Su una ditta disattivata l'amministratore seleziona «Riattiva»; il sistema la rende di nuovo selezionabile.

**Eccezioni**
- **E1 – Interventi aperti.** Al passo 2, se la ditta ha interventi non conclusi, il sistema lo segnala; gli interventi restano affidati alla ditta finché il responsabile non li riassegna.

---

# RF-26 – Registro delle azioni

## UC-95 – Consultare il registro delle azioni
**Attore principale:** Dirigente, Amministratore · **Attori secondari:** – · **RF collegati:** RF-26

| | |
|---|---|
| **Obiettivo** | Sapere chi ha fatto cosa e quando, per trasparenza e in caso di contestazioni. |
| **Precondizioni** | L'utente è autenticato come dirigente o amministratore. |
| **Postcondizioni** | Sono visualizzate le voci del registro; nessuna voce può essere modificata o cancellata. |
| **Use Case inclusi** | – |
| **Use Case estesi** | UC-96 Filtrare il registro; Esportare il registro. |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Accede alla sezione «Registro delle azioni». |
| 2 | Sistema | Mostra le voci più recenti con data e ora, autore, tipo di azione e oggetto (zona, elemento, intervento, segnalazione, account, configurazione). |
| 3 | Utente | Seleziona una voce. |
| 4 | Sistema | Mostra il dettaglio dell'azione, inclusi i valori precedenti e successivi quando applicabile, e il collegamento all'oggetto. |

**Flussi alternativi**
- **A1 – Dall'oggetto al registro.** L'utente apre il registro filtrato su un oggetto specifico dalla sua scheda (es. «Cronologia» di una zona).

**Eccezioni**
- **E1 – Errore di caricamento.** Il sistema mostra un messaggio di errore.

---

## UC-96 – Filtrare il registro
**Attore principale:** Dirigente, Amministratore · **Attori secondari:** – · **RF collegati:** RF-26

| | |
|---|---|
| **Obiettivo** | Restringere il registro alle azioni di interesse. |
| **Precondizioni** | È visualizzato il registro (UC-95). |
| **Postcondizioni** | Sono visualizzate solo le voci che soddisfano i filtri. |
| **Use Case inclusi** | – |
| **Use Case estesi** | – (estende UC-95). |

**Flusso principale**

| # | Attore | Azione |
|---|---|---|
| 1 | Utente | Imposta i filtri: autore, periodo, tipo di azione, oggetto. |
| 2 | Sistema | Mostra le voci corrispondenti con l'indicazione dei filtri attivi. |

**Flussi alternativi**
- **A1 – Esportazione.** Al passo 2 l'utente esporta le voci filtrate in forma tabellare; il sistema registra anche l'esportazione.

**Eccezioni**
- **E1 – Nessuna voce.** Al passo 2 il sistema mostra un messaggio informativo.

