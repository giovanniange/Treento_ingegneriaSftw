# Requisiti di Treento

> Estratto del D1 (baseline v1.0) per lo sviluppo. Il documento completo, con descrizioni degli Use Case, User Story e mockup, è in `docs/D1/`.
> Se questo file e il D1 non coincidono, vale il D1: ogni modifica passa da una change request (sezione 8 del D1).

## 2. Requisiti Funzionali

I requisiti sono organizzati per area funzionale. Gli identificatori RF-XX sono stabili e vengono mantenuti negli artefatti successivi. Le informazioni fornite dal Comune e le decisioni del team sono riportate con il riferimento CLAR-XX nella tabella in fondo alla sezione.

### Termini del dominio

| Termine | Significato |
|---|---|
| **DEC** | Direttore dell'esecuzione del contratto: funzionario comunale che controlla l'esecuzione dei contratti di manutenzione e impartisce alle ditte le indicazioni sui lavori previsti dal contratto. Nel sistema il ruolo DEC è assegnato sia ai DEC sia ai loro assistenti, che dispongono degli stessi permessi. |
| **RUP** | Responsabile unico del progetto: figura comunale competente per l'appalto, a cui il DEC si rivolge per i lavori non previsti dal contratto (varianti o nuovi affidamenti, secondo il Codice dei contratti pubblici). Nel sistema inserisce e aggiorna le ditte e i contratti. |
| **Amministratore** | Gruppo di tecnici informatici che gestisce l'applicazione: account, configurazione e importazione dei dati, con accesso tecnico a tutto il sistema per manutenzione e assistenza. |
| **Lotto** | Parte del territorio comunale oggetto di un contratto di manutenzione del verde. Il servizio è attualmente suddiviso in 7 lotti. |
| **Contratto** | Appalto affidato a una ditta: servizio di manutenzione del verde di un lotto, appalto per potature specializzate o appalto di lavori e manutenzioni straordinarie. |
| **Lavorazione a corpo** | Lavorazione ciclica compresa nel contratto, da svolgere nell'anno secondo le tempistiche contrattuali (es. sfalci, chiusura delle fontane, apertura degli impianti irrigui). La ditta la esegue senza bisogno di un ordine specifico. |
| **Lavorazione a misura** | Lavorazione prevista dal contratto e pagata a prezzo unitario (es. sostituzione di un gioco). La ditta la esegue su indicazione del DEC. |
| **Zona** | Unità di gestione di Treento: area verde con perimetro, appartenente a un solo lotto, che contiene elementi e a cui si collegano interventi, controlli e segnalazioni. |

### A. Accesso e gestione del personale

- **RF-01: Accesso al sistema.** Il sistema deve consentire al personale autorizzato del Comune di accedere alle funzionalità previste per il proprio ruolo mediante credenziali registrate nel sistema (nome utente e password). Il sistema deve riconoscere il ruolo associato all'utente autenticato (DEC, RUP o amministratore) e rendere disponibili soltanto le funzionalità previste per tale ruolo. Al primo accesso con la password temporanea ricevuta all'attivazione dell'account, valida per un tempo limitato (RNF-07), il sistema deve richiedere obbligatoriamente la definizione di una nuova password. Il sistema deve consentire all'utente che ha dimenticato la password di ottenerne il ripristino tramite un collegamento a validità limitata (RNF-07) inviato all'indirizzo email associato al proprio account. Il sistema deve impedire l'accesso alle funzionalità riservate quando l'autenticazione non va a buon fine, quando l'account è disattivato o quando è temporaneamente bloccato dopo ripetuti tentativi falliti (RNF-07).

- **RF-02: Funzionalità disponibili per ruolo.** Il sistema deve associare a ciascun ruolo un insieme definito di permessi. Il **DEC** deve poter consultare e gestire zone, elementi, segnalazioni, interventi, ordini e comunicazioni con le ditte, controlli, solleciti e penali, calendario e le scadenze delle lavorazioni a corpo, nei limiti previsti dal contratto (RF-24), su tutte le zone e tutti i contratti, indipendentemente dal lotto. Il **RUP** deve poter consultare in sola lettura tutte le informazioni gestite dal DEC (mappa, aree verdi, storico, segnalazioni, interventi, controlli, calendario, corrispondenza), consultare la dashboard e gli indicatori, decidere sulle richieste relative a lavori non previsti dal contratto (RF-17) e gestire l'anagrafica delle ditte e dei contratti (RF-25), che è l'unica informazione che può modificare; non deve poter avviare, modificare o annullare interventi, zone o altre informazioni operative. L'**amministratore**, cioè il gruppo di tecnici informatici che gestisce l'applicazione, deve poter gestire gli account del personale, la configurazione del sistema e l'importazione dei dati, e deve disporre di un accesso tecnico a tutte le funzionalità e a tutti i dati per finalità di manutenzione, assistenza e correzione di errori; le decisioni operative (consigli, ordini, controlli, penali, richieste al RUP) restano di competenza del DEC e del RUP. Ogni operazione dell'amministratore deve essere registrata (RF-26).

- **RF-03: Gestione degli account del personale.** Il sistema deve consentire all'amministratore di creare gli account del personale comunale indicandone almeno nome, cognome, indirizzo email istituzionale e ruolo. Alla creazione il sistema deve inviare all'indirizzo email indicato una password temporanea. Il sistema deve impedire che lo stesso indirizzo email sia associato a più di un account attivo. L'amministratore deve poter modificare i dati di un account, ma non il suo ruolo: per assegnare a una persona un ruolo diverso, l'amministratore disattiva l'account e ne crea uno nuovo con il nuovo ruolo, anche con lo stesso indirizzo email (CLAR-11). L'amministratore deve poter disattivare e riattivare un account e sbloccare, prima della scadenza del blocco, un account bloccato per tentativi di accesso falliti (RNF-07); un account disattivato non deve consentire l'accesso, ma le azioni da esso registrate in precedenza devono restare consultabili.

### B. Zone ed elementi

- **RF-04: Costruzione iniziale delle zone.** Il sistema deve supportare la costruzione iniziale della suddivisione del verde in zone a partire dalle fonti disponibili: censimento del verde e aree cartografate pubblicati nella cartografia comunale, perimetri dei lotti previsti dai contratti, dati del software gestionale interno e basi cartografiche aperte (CLAR-05, CLAR-10). Il sistema deve proporre automaticamente zone candidate utilizzando come perimetro le aree verdi già cartografate e raggruppando gli elementi puntuali (ad esempio le alberate) per prossimità geografica e per appartenenza alla stessa via o piazza. Ogni zona proposta deve ricadere interamente in un solo lotto. Per ogni zona proposta il sistema deve suggerire un nome derivato dal toponimo della via, del parco o della piazza. Per le aree prive di elementi censiti, il sistema deve consentire l'esistenza di una zona con il solo perimetro e una composizione dichiarata in modo sintetico (ad esempio il numero approssimativo di alberi), arricchibile in seguito. Le zone proposte non devono diventare operative finché non vengono approvate dal DEC (RF-05). Le zone per le quali i dati disponibili non sono sufficienti a calcolarne lo stato partono nello stato grigio (RF-09).

- **RF-05: Validazione e modifica delle zone.** Il sistema deve consentire al DEC di validare e correggere la suddivisione in zone: unire zone, dividere una zona, modificarne il perimetro, rinominarla, assegnarle la tipologia (ad esempio parco, viale alberato, piazza) e approvarla. Ogni zona deve avere almeno un nome, un perimetro geografico, una tipologia, il lotto di appartenenza, un insieme di elementi, uno stato corrente e la storia degli stati assunti nel tempo. Il sistema deve impedire che una zona appartenga a più lotti: una modifica che porterebbe una zona a superare il confine del proprio lotto deve essere respinta. Ogni modifica ai confini o alla composizione di una zona deve essere registrata (RF-26).

- **RF-06: Gestione degli elementi e assegnazione alle zone.** Il sistema deve consentire al DEC di gestire gli elementi del verde (alberi, fontane, aiuole, panchine, giochi e simili), con almeno categoria, specie o tipologia quando applicabile, posizione ed eventuali anomalie (ad esempio fontana guasta, controllo di stabilità scaduto). Ogni elemento deve appartenere a una e una sola zona. All'inserimento di un nuovo elemento il sistema deve assegnarlo automaticamente a una zona secondo la seguente regola a priorità decrescente: (1) la zona nel cui perimetro l'elemento ricade; (2) se l'elemento è sul confine o entro una tolleranza configurabile (RF-24), la zona con cui condivide il nome della via o del parco oppure il lotto di appartenenza; (3) la zona che nelle vicinanze contiene più elementi simili per tipologia e specie; (4) in caso di parità, la zona con il centro geometrico più vicino. Il DEC deve poter correggere manualmente l'assegnazione; la correzione deve essere registrata (RF-26).

### C. Mappa e aree verdi

- **RF-07: Mappa delle zone.** Il sistema deve rendere disponibile una mappa di Trento su cui sono rappresentate le zone, identificate dal loro nome e contraddistinte dal loro stato: verde (in ordine), giallo (richiede attenzione), rosso (richiede lavori), grigio (dati insufficienti o non aggiornati). Lo stato deve essere comunicato anche tramite icone o motivi e non solo tramite il colore. A livello di dettaglio ridotto la mappa deve mostrare soltanto le zone; a livello di dettaglio maggiore deve mostrare anche i singoli elementi, distinti per categoria. La mappa deve poter mostrare i confini dei lotti e deve poter essere filtrata per stato, lotto, quartiere, tipo di elemento e tipo di lavoro in corso. Gli elementi o le posizioni contrassegnati come in emergenza (RF-15) devono essere evidenziati in rosso con un simbolo specifico di emergenza, distinguibile dallo stato della zona, visibile a qualsiasi livello di dettaglio; quando sono attivi dei filtri, anche gli elementi in emergenza sono mostrati solo se li soddisfano (CLAR-12). Per ogni zona selezionata il sistema deve rendere disponibile una scheda sintetica con lotto, composizione, stato attuale, ultimi interventi e controlli e segnalazioni aperte, con collegamento alla scheda completa (RF-08).

- **RF-08: Consultazione delle aree verdi.** Il sistema deve rendere disponibile l'elenco di tutte le zone, ciascuna con nome, lotto e stato, ordinabile per gravità, lotto, quartiere e data dell'ultimo intervento. Per ciascuna zona il sistema deve rendere disponibile una scheda completa che presenti, nell'ordine: i consigli di intervento correnti (RF-10) con le decisioni possibili (RF-11); il lotto e i contratti attivi sulla zona con le lavorazioni a corpo previste; la composizione completa della zona con specie e quantità; lo storico degli interventi e dei controlli eseguiti nella zona; le segnalazioni relative alla zona; gli altri elementi presenti.

### D. Stato delle zone e assistenza intelligente

- **RF-09: Calcolo dello stato delle zone.** Il sistema deve calcolare lo stato di ciascuna zona combinando almeno i seguenti fattori: il tempo trascorso dall'ultimo intervento con controllo positivo rispetto alle tempistiche previste dal contratto per la zona o, in assenza, alla frequenza configurata per la tipologia della zona e per il periodo dell'anno; le lavorazioni a corpo scadute e non risultate eseguite; gli esiti negativi dei controlli non ancora risolti; le segnalazioni aperte, considerate per numero, gravità e anzianità; le condizioni meteorologiche recenti (piogge, siccità, nevicate, allerte per vento o temporali), ottenute da un servizio meteorologico esterno; le anomalie registrate sui singoli elementi. I fattori devono essere combinati in un punteggio di criticità, tradotto negli stati verde, giallo e rosso tramite soglie. Pesi e soglie devono essere configurabili (RF-24). Il sistema deve assegnare lo stato grigio quando i dati disponibili sono insufficienti o non aggiornati oltre un limite configurabile. Per una zona grigia perché i dati non sono aggiornati, il DEC deve poter chiedere di calcolarne comunque lo stato con gli ultimi dati disponibili; in questo caso il sistema deve indicare che lo stato si basa su dati non aggiornati. Il sistema deve conservare la storia degli stati assunti da ogni zona.

- **RF-10: Consigli di intervento.** Il sistema deve produrre, per ciascuna zona, proposte di intervento che indichino quali lavori eseguire, entro quale data e con quale livello di gravità, sulla base dei dati meteorologici dei mesi precedenti, della data e del tipo degli ultimi interventi e controlli, delle lavorazioni previste dal contratto, delle segnalazioni ricevute e della tipologia e composizione della zona. Per ogni proposta il sistema deve indicare se il lavoro è una lavorazione a corpo già prevista dal contratto (da controllare o sollecitare), una lavorazione a misura prevista dal contratto (da ordinare) oppure un lavoro non previsto dal contratto (che richiede la decisione del RUP, RF-17). Ogni proposta deve essere accompagnata da una motivazione espressa in linguaggio comune e dai dati su cui si fonda. Il sistema non deve avviare alcuna azione sulla base di una proposta senza la decisione esplicita del DEC (RF-11).

- **RF-11: Decisione sui consigli.** Il sistema deve consentire al DEC di decidere, per ogni proposta di intervento, se avviare i lavori, rimandarli indicando una motivazione e una nuova data di riesame, oppure dichiarare l'intervento non necessario. Il sistema deve registrare sia la proposta sia la decisione presa, con autore e data, anche quando la decisione si discosta dalla proposta. Il DEC deve poter esprimere un giudizio sull'utilità della proposta. Le informazioni raccolte devono essere disponibili per valutare nel tempo la qualità delle proposte (RF-21).

### E. Storico degli interventi

- **RF-12: Storico degli interventi.** Il sistema deve conservare il registro di tutti gli interventi. Per ciascun intervento devono essere conservati almeno: zona ed eventuali elementi coinvolti, tipo di lavoro (sfalcio, potatura, abbattimento, sostituzione, riparazione, trattamento, ecc.), contratto di riferimento e modalità (a corpo, a misura, non previsto dal contratto), ditta esecutrice, date di inizio e fine, costo preventivato e costo finale quando applicabili (lavorazioni a misura e lavori non previsti dal contratto), stato di avanzamento, controlli eseguiti con il loro esito, solleciti e penali, fotografie prima e dopo e documenti allegati (ad esempio preventivi e fatture), accettati soltanto in formato PDF e fino a 10 MB per file (CLAR-12), note, DEC che ha disposto il lavoro ed eventuale decisione del RUP. Il sistema deve consentire la ricerca e il filtro degli interventi per zona, lotto, ditta, contratto, periodo e tipologia, mostrare i totali di spesa dei risultati e consentirne l'esportazione in forma tabellare o come documento.

- **RF-13: Importazione dei dati storici.** Il sistema deve consentire all'amministratore di importare i dati sui lavori e sui controlli già eseguiti in possesso del Comune, in particolare quelli conservati nel software gestionale interno per giochi e alberi, quando risultano utili alla gestione delle zone (CLAR-06, CLAR-10), riconducendoli al formato dello storico (RF-12). Durante l'importazione il sistema deve proporre l'associazione di ciascun record a una zona e, quando possibile, a un elemento, sulla base della posizione o delle informazioni testuali di luogo; deve segnalare i record che non è stato possibile associare o normalizzare e consentirne la correzione prima del consolidamento.

### F. Segnalazioni

- **RF-14: Acquisizione delle segnalazioni.** Il sistema deve acquisire dal portale delle segnalazioni già in uso presso il Comune le segnalazioni che riguardano il verde pubblico, a intervalli regolari con periodo configurabile, inizialmente pari a 2 giorni e comunque non superiore a 7 giorni (CLAR-04). Il sistema deve acquisire soltanto le informazioni utili alla gestione del verde (testo, eventuale fotografia, posizione, data) e non deve acquisire i dati identificativi del segnalante (CLAR-07). Il DEC deve poter richiedere un'acquisizione immediata fuori dal ciclo periodico.

- **RF-15: Gestione e classificazione delle segnalazioni.** Il sistema deve associare automaticamente ogni segnalazione acquisita alla zona corrispondente sulla base della posizione, stimarne la tipologia e valutarne l'urgenza, e riconoscere e raggruppare le segnalazioni che si riferiscono allo stesso problema. Ogni segnalazione deve trovarsi in uno dei seguenti stati: nuova, presa in carico, collegata a un intervento, chiusa. Il DEC deve poter modificare stato, zona e classificazione di una segnalazione e collegarla a uno o più interventi. Deve valere la regola per cui **la programmazione prevale**: una segnalazione relativa a un problema già coperto da un intervento programmato o da una lavorazione a corpo prevista entro un intervallo configurabile deve essere collegata a tale intervento o lavorazione senza generare un nuovo intervento né peggiorare lo stato della zona. Fanno eccezione le segnalazioni classificate come emergenza (ad esempio albero pericolante, ramo caduto sulla strada): appena acquisite, il sistema deve notificarle immediatamente al DEC con priorità alta (RF-23) e contrassegnare come in emergenza il singolo elemento interessato, oppure, se l'elemento non è identificabile, la posizione indicata nella segnalazione. L'emergenza non deve modificare automaticamente lo stato dell'intera zona: è il DEC a decidere come intervenire (ad esempio creando un intervento urgente, RF-16) o a chiudere l'emergenza indicandone il motivo.

### G. Interventi, contratti e rapporti con le ditte

- **RF-16: Creazione di un intervento.** Il sistema deve consentire al DEC di creare un intervento su una zona e, quando serve, su specifici elementi, sia a partire da una proposta del sistema (RF-11) sia in modo autonomo, ad esempio a seguito di una segnalazione pervenuta per altri canali, di un controllo o di una decisione del DEC. Ogni intervento deve avere un tipo di lavoro, una scadenza prevista e uno stato. Alla creazione il sistema deve individuare, in base al lotto della zona e al tipo di lavoro, il contratto attivo che comprende la lavorazione e la relativa ditta, e classificare l'intervento come lavorazione a misura prevista dal contratto oppure come lavoro non previsto dal contratto; il DEC deve poter correggere la classificazione e, se più contratti attivi comprendono la lavorazione, scegliere il contratto. Le lavorazioni a corpo non richiedono la creazione di un intervento: il sistema le genera automaticamente come scadenze previste dal contratto (RF-22).

- **RF-17: Lavori non previsti dal contratto.** Per un intervento classificato come non previsto dal contratto, il sistema deve consentire al DEC di inoltrare al RUP una richiesta di variante o di nuovo affidamento, con descrizione del lavoro, motivazione, stima dei costi ed eventuali documenti. Il RUP deve poter accogliere o respingere la richiesta indicando una motivazione. Finché la richiesta non è accolta, il sistema non deve consentire l'invio dell'ordine alla ditta. In caso di accoglimento, il DEC deve poter associare all'intervento il contratto con cui il lavoro viene affidato (variante del contratto esistente o nuovo contratto, registrati dal RUP secondo RF-25). Le procedure di affidamento previste dal Codice dei contratti pubblici si svolgono al di fuori del sistema, che ne registra soltanto la richiesta, la decisione e l'esito (CLAR-01). I lavori previsti dal contratto non richiedono alcun passaggio di approvazione nel sistema.

- **RF-18: Preparazione e invio dell'ordine alla ditta.** Per gli interventi relativi a lavorazioni a misura previste dal contratto, o a lavori non previsti per i quali la richiesta al RUP è stata accolta, il sistema deve consentire al DEC di preparare e inviare un ordine di lavoro alla ditta titolare del contratto. Il sistema deve precompilare l'ordine secondo il modello configurato per la tipologia di lavoro (RF-24), con i dati della zona, il contratto e le voci di lavorazione interessate, i lavori consigliati, la scadenza proposta e i riferimenti necessari, e proporre le lavorazioni principali e una descrizione dell'intervento sulla base delle segnalazioni e delle previsioni. Il DEC deve poter controllare e modificare l'ordine; il sistema deve impedirne l'invio finché non sono compilati i campi obbligatori e allegati i documenti previsti dal modello, e finché il DEC non conferma esplicitamente. L'invio deve avvenire tramite la casella di posta elettronica istituzionale del Comune all'indirizzo di contatto della ditta.

- **RF-19: Corrispondenza e avanzamento dell'intervento.** Il sistema deve collegare automaticamente all'intervento corrispondente le risposte delle ditte ricevute sulla casella di posta istituzionale e mostrarne il contenuto nella scheda dell'intervento; le risposte che non è possibile collegare devono essere segnalate al DEC per l'associazione manuale. Il sistema deve gestire l'avanzamento dell'intervento attraverso gli stati: da ordinare, in attesa di decisione del RUP (solo per i lavori non previsti dal contratto, RF-17), ordine inviato, accettato dalla ditta, in corso, concluso in attesa di controllo, chiuso, annullato. Il DEC deve poter aggiornare lo stato in base alle comunicazioni ricevute e annullare, indicandone il motivo, un intervento non ancora ordinato. Il sistema deve marcare come in ritardo un intervento o una lavorazione a corpo che ha superato la scadenza prevista senza risultare eseguito; un intervento concluso in attesa di controllo non è considerato in ritardo (CLAR-12), e consentire al DEC di inviare un sollecito alla ditta tramite la posta elettronica istituzionale.

- **RF-20: Controlli sui lavori e penali.** Il sistema deve consentire al DEC di registrare i controlli effettuati sui lavori, ogni volta che un controllo viene svolto: sugli interventi conclusi, sulle lavorazioni a corpo previste dal contratto o su una zona a seguito di una segnalazione. Per ciascun controllo devono essere registrati almeno: data, autore, oggetto del controllo (zona, elementi, intervento o lavorazione a corpo), esito (positivo, positivo con riserva, negativo), note ed eventuali fotografie. Quando un intervento viene dichiarato concluso, il sistema deve porlo nello stato «concluso in attesa di controllo», mantenendo la zona nello stato precedente con un'indicazione di controllo in corso. In caso di esito positivo, anche con riserva, il sistema deve chiudere l'intervento o considerare eseguita la lavorazione a corpo, inserirla nello storico, ricalcolare lo stato della zona e assumere la data di esecuzione come nuovo riferimento per le scadenze successive. In caso di esito negativo il sistema deve mantenere aperto l'intervento o la lavorazione, richiedere l'invio di un sollecito alla ditta (RF-19) e, se a seguito del sollecito il lavoro non viene eseguito, consentire al DEC di registrare l'applicazione di una penale indicandone il motivo e il sollecito a cui si riferisce. Il sistema non deve consentire di registrare una penale senza un sollecito precedente relativo allo stesso lavoro. Il calcolo dell'importo delle penali non è gestito dal sistema.

### H. Controllo e pianificazione

- **RF-21: Dashboard lavori e indicatori.** Il sistema deve rendere disponibile al DEC e al RUP una dashboard con l'elenco degli interventi e delle lavorazioni a corpo in scadenza (zona, lotto, tipo, ditta, contratto, date, costo quando applicabile, stato), evidenziando quelli in ritardo e quelli in attesa di controllo. La dashboard deve mostrare almeno i seguenti indicatori: tempo medio di risposta alle segnalazioni (dall'acquisizione alla presa in carico e alla chiusura); tempo medio di risposta delle ditte agli ordini; numero di interventi, controlli con esito negativo, solleciti e penali per ditta e per lotto; distribuzione delle zone per stato; spesa per lavorazioni a misura e per lavori non previsti dal contratto, per periodo, lotto e tipologia di lavoro, distinguendo la spesa calcolata sui costi finali da quella calcolata sui costi preventivati; numero di interventi programmati rispetto a quelli urgenti; numero di interventi in ritardo; percentuale di proposte del sistema accettate e giudicate utili. Tutti gli indicatori devono essere filtrabili per periodo, lotto, zona e ditta.

- **RF-22: Calendario della manutenzione.** Il sistema deve rendere disponibile un calendario che riporti sia le lavorazioni a corpo previste dai contratti (ad esempio sfalci, potature, trattamenti, chiusura e riapertura delle fontane, apertura e chiusura degli impianti irrigui), sia gli interventi programmati singolarmente. Il sistema deve generare le scadenze attese a partire dalle tempistiche previste dal contratto di ciascun lotto (RF-25) e, per le zone o gli elementi non coperti da tempistiche contrattuali, dalla frequenza e dalla finestra stagionale configurate per la tipologia (RF-24). Il sistema deve segnalare le sovrapposizioni, ad esempio lavori di ditte diverse nella stessa zona nello stesso periodo, e consentire di visualizzare il carico di lavoro e la spesa prevista per periodo e per lotto.

- **RF-23: Notifiche e scadenze.** Il sistema deve notificare al DEC almeno i seguenti eventi: intervento o lavorazione a corpo prossimi alla scadenza, entro un preavviso configurabile, o scaduti; zona passata allo stato rosso; segnalazione di emergenza; risposta di una ditta a un ordine o a un sollecito; intervento concluso in attesa di controllo; decisione del RUP su una richiesta; avvicinarsi dell'inizio di una finestra stagionale. Al RUP il sistema deve notificare almeno le richieste relative a lavori non previsti dal contratto in attesa di decisione (RF-17) e i ritardi superiori a una soglia configurabile. Ogni notifica deve avere un livello di importanza; le notifiche ad alta priorità devono essere evidenziate nell'applicazione e inoltrate anche per posta elettronica, le altre devono essere consultabili in un centro notifiche.

### I. Configurazione, contratti e tracciabilità

- **RF-24: Configurazione dei parametri.** Il sistema deve consentire all'amministratore di configurare: pesi dei fattori e soglie di stato delle zone (RF-09); limite oltre il quale i dati sono considerati non aggiornati; tolleranza dal confine per l'assegnazione automatica degli elementi alle zone (RF-06); tipologie di zona e di elemento con frequenze di manutenzione e finestre stagionali da utilizzare in assenza di tempistiche contrattuali; periodo di acquisizione delle segnalazioni (RF-14) e intervallo entro cui la programmazione prevale (RF-15); modelli di ordine per tipologia di lavoro, con campi obbligatori e documenti da allegare (RF-18); livelli di importanza delle notifiche, preavviso delle notifiche di scadenza e soglia oltre la quale un ritardo è notificato al RUP (RF-23). I valori iniziali dei parametri sono riportati in CLAR-12. Il sistema deve consentire al DEC di modificare la data di una singola scadenza di una lavorazione a corpo solo quando il contratto prevede questa possibilità e soltanto entro il margine da esso stabilito (ad esempio l'anticipo della chiusura delle fontane in caso di gelo precoce), indicandone la motivazione; se il contratto non lo prevede, la scadenza non deve essere modificabile (CLAR-03). Ogni modifica deve essere registrata (RF-26).

- **RF-25: Anagrafica delle ditte e dei contratti.** Il sistema deve mantenere l'anagrafica delle ditte incaricate dal Comune, con almeno ragione sociale, partita IVA, contatti (incluso l'indirizzo email a cui inviare ordini e solleciti) e competenze, e l'anagrafica dei contratti. Per ciascun contratto devono essere registrati almeno: ditta, tipo di contratto (servizio di manutenzione del verde, potature specializzate, lavori o manutenzioni straordinarie), lotto e zone coperte, periodo di validità, DEC di riferimento, lavorazioni a corpo con le relative tempistiche e l'eventuale margine entro cui il DEC può modificarne le scadenze, lavorazioni a misura con le relative voci ed eventuali varianti. Il RUP deve poter inserire, modificare e disattivare ditte e contratti e registrare le varianti, sulla base della documentazione di gara e contrattuale del Comune (CLAR-02); una ditta o un contratto disattivati non devono comparire nella scelta per nuovi interventi, ma devono restare associati agli interventi già registrati. Il sistema deve impedire che la stessa lavorazione sulla stessa zona sia coperta da due contratti dello stesso tipo nello stesso periodo.

- **RF-26: Registro delle azioni.** Il sistema deve registrare ogni azione significativa, indicandone autore, data e ora e oggetto: creazione e modifica di zone, confini ed elementi; decisioni sui consigli; creazione, invio e cambi di stato degli interventi; richieste al RUP e relative decisioni; controlli, solleciti e penali; modifiche della configurazione, dei contratti e degli account; operazioni svolte dall'amministratore con l'accesso tecnico, contrassegnate come tali. Il registro deve essere consultabile dal RUP e dall'amministratore e non deve poter essere modificato da alcun utente.

### Informazioni dal Comune e decisioni del team (CLAR)

Le informazioni indicate come «Confermato dal Comune» derivano dalle risposte dell'ufficio comunale (27/10/2026 e successiva conferma). Le informazioni indicate come «Decisione del team» sono scelte di progetto concordate con il committente. Eventuali modifiche successive alla baseline seguono la gestione delle modifiche (sezione 8).

| ID | Argomento | Stato | Contenuto | Requisiti interessati |
|---|---|---|---|---|
| CLAR-01 | Approvazione dei lavori | Confermato dal Comune | Ogni intervento affidato a ditte esterne è approvato e finanziato tramite la gara d'appalto. Il DEC può disporre i lavori previsti dal contratto che gestisce; per quelli non previsti si confronta con il RUP per una variante, secondo le regole del Codice dei contratti pubblici. Il Capoufficio ha funzioni di supporto e non è un ruolo del sistema. | RF-02, RF-17 |
| CLAR-02 | Ditte e contratti | Confermato dal Comune | Il servizio di manutenzione delle aree verdi è affidato con gara sopra soglia europea suddivisa in 7 lotti territoriali; esistono inoltre appalti per potature specializzate e appalti di lavori o manutenzioni straordinarie. I dati di ditte e contratti sono inseriti manualmente dal RUP a partire dalla documentazione di gara; l'acquisizione automatica dei dati dal documento del contratto è uno sviluppo futuro. | RF-02, RF-25, RF-16, RF-18 |
| CLAR-03 | Modifica delle scadenze | Confermato dal Comune | Le tempistiche delle lavorazioni (es. chiusura fontane, apertura impianti irrigui) sono definite nel contratto. Il DEC può modificare una scadenza solo se il contratto lo consente e nei limiti da esso previsti. | RF-24, RF-25, RF-22 |
| CLAR-04 | Portale delle segnalazioni | Confermato dal Comune | Il portale consente di ottenere le segnalazioni relative al verde con testo, fotografia, posizione e data. Le segnalazioni vengono acquisite ogni 2 giorni. | RF-14 |
| CLAR-05 | Censimento del verde | Confermato dal Comune | Il censimento degli elementi verdi esiste ed è pubblicato nella cartografia comunale; il contratto fa riferimento alle aree cartografate di ciascun lotto. Le zone per le quali non sono disponibili dati sufficienti partono nello stato grigio. | RF-04, RF-06, RF-09 |
| CLAR-06 | Storico dei lavori | Confermato dal Comune / Assunzione del team | Gli storici dei controlli e degli interventi sono conservati nel software gestionale interno per una parte degli elementi (giochi, alberi) e sono esportabili; per gli altri elementi lo storico non è disponibile. Il team assume che i dati siano esportati in formato CSV o Excel; il formato va confermato con i servizi informatici del Comune. | RF-13, RF-09 |
| CLAR-07 | Dati personali | Decisione del team | Treento non acquisisce né conserva i dati identificativi dei segnalanti; per la corrispondenza con le ditte si applicano le regole di conservazione documentale del Comune. | RF-14, RNF-09 |
| CLAR-08 | Personale coinvolto | Confermato dal Comune | L'ufficio conta 18 dipendenti tra amministrativi e tecnici (di cui 4 part-time) e 15 operai giardinieri. Gli utenti di Treento sono il personale d'ufficio. | RF-02, RNF-03 |
| CLAR-10 | Software gestionale interno | Confermato dal Comune | Treento e il software gestionale interno sono due sistemi separati: Treento non lo sostituisce e non vi si integra, ma ne importa i dati (RF-13) solo se utili alla gestione delle zone. Un'integrazione diretta potrà essere valutata in futuro, se necessaria e se ne sarà concesso l'accesso. Le comunicazioni con le ditte gestite da Treento avvengono tramite la posta elettronica istituzionale (decisione del team). | RF-13, RF-18, RF-19 |
| CLAR-11 | Gestione degli account | Decisione del team | Il ruolo di un account non è modificabile: per assegnare a una persona un ruolo diverso l'account viene disattivato e se ne crea uno nuovo. In questo modo nel registro delle azioni ogni account agisce sempre con lo stesso ruolo e le responsabilità di DEC, RUP e amministratore restano distinte. L'indirizzo email deve essere unico soltanto tra gli account attivi. | RF-03 |
| CLAR-12 | Valori iniziali e regole di dettaglio | Decisione del team | Valori iniziali dei parametri configurabili: tolleranza dal confine 2 metri; stesso peso per tutti i fattori dello stato, con soglie calibrate dal team durante lo sviluppo; dati non aggiornati dopo 12 mesi; la programmazione prevale entro 7 giorni; preavviso delle scadenze 3 giorni; ritardo notificato al RUP oltre 15 giorni. Allegati agli interventi solo in PDF, fino a 10 MB per file. Con i filtri attivi anche le emergenze seguono i filtri della mappa. Un intervento concluso in attesa di controllo non è considerato in ritardo. | RF-06, RF-07, RF-09, RF-12, RF-15, RF-19, RF-23, RF-24 |

CLAR-09 (formazione del personale) riguarda i requisiti non funzionali ed è riportato nella sezione 3.

## 3. Requisiti Non Funzionali

I requisiti non funzionali descrivono proprietà dell'intero sistema. Per ciascuno è indicata la motivazione della soglia e la sua origine: dato fornito dal Comune, vincolo normativo, caratteristica del contesto d'uso oppure assunzione del team. Le soglie indicate come assunzione del team non sono state fornite dal Comune e potranno essere riviste dopo la baseline tramite la gestione delle modifiche (sezione 8).

- **RNF-01: Compatibilità.** Il sistema deve essere pienamente utilizzabile, con corretta visualizzazione delle interfacce e funzionamento di tutte le funzionalità, sulle ultime due versioni stabili di Google Chrome, Microsoft Edge e Mozilla Firefox, su personal computer desktop o portatili. L'utilizzo da tablet e smartphone non è previsto in questa versione. **Motivazione:** il sistema è destinato al personale d'ufficio del Comune (CLAR-08), che lo utilizza dalle postazioni di lavoro; gli esiti dei controlli sul campo vengono registrati dalla postazione. I browser indicati sono quelli più diffusi sulle postazioni di lavoro e il supporto alle ultime due versioni è un'**assunzione del team**, non essendo disponibili indicazioni del Comune sui browser installati. L'uso da dispositivi mobili è rimandato agli sviluppi futuri.

- **RNF-02: Lingua.** L'interfaccia, i messaggi, le notifiche e i documenti generati dal sistema (ad esempio ordini e solleciti alle ditte) devono essere disponibili in lingua italiana. **Motivazione:** gli utenti sono esclusivamente personale del Comune di Trento e le comunicazioni con le ditte avvengono in italiano; il committente non ha espresso l'esigenza di altre lingue.

- **RNF-03: Prestazioni.** Le operazioni interattive più frequenti (accesso, apertura della scheda di una zona, ricerca nello storico, consultazione della dashboard, registrazione di un controllo) devono essere completate entro 2 secondi per almeno il 95% delle richieste; il caricamento completo della mappa delle zone deve avvenire entro 4 secondi per almeno il 95% delle richieste. Questi valori devono essere garantiti con almeno 18 utenti contemporaneamente attivi. **Motivazione:** il carico di riferimento di 18 utenti corrisponde all'intero personale amministrativo e tecnico dell'ufficio comunicato dal Comune (CLAR-08), cioè al caso peggiore in cui tutti gli utenti utilizzano il sistema nello stesso momento. Le soglie di 2 e 4 secondi sono un'**assunzione del team**: 2 secondi è considerato il tempo massimo per mantenere fluida l'interazione nelle operazioni quotidiane; per la mappa è ammesso un tempo maggiore perché comporta il caricamento della cartografia e di tutte le zone.

- **RNF-04: Disponibilità.** Il sistema deve garantire una disponibilità minima del 99,5% durante l'orario d'ufficio, dal lunedì al venerdì dalle 7:00 alle 19:00, corrispondente a un'indisponibilità massima di circa 15,6 ore all'anno in tale fascia (circa 1 ora e 18 minuti al mese). Gli interventi di manutenzione pianificati devono essere svolti al di fuori di questa fascia. **Motivazione:** Treento è uno strumento di lavoro interno e non un servizio al pubblico; la continuità è necessaria quando il personale è operativo. Il valore è un'**assunzione del team**, ritenuta adeguata al contesto d'uso; la gestione delle emergenze fuori orario resta affidata alle procedure ordinarie del Comune.

- **RNF-05: Accessibilità.** L'interfaccia deve essere conforme ai criteri di successo delle WCAG 2.1 al livello AA. In particolare, nessuna informazione (stato delle zone, emergenze, ritardi, esiti dei controlli, priorità delle notifiche) deve essere comunicata esclusivamente tramite il colore, ma sempre anche tramite icone, motivi o testo. **Motivazione:** la Legge 4/2004 ("Legge Stanca") e le Linee guida AgID sull'accessibilità degli strumenti informatici, che richiamano la norma EN 301 549, impongono alle Pubbliche Amministrazioni l'adozione di strumenti accessibili con livello di conformità AA; l'uso di icone e motivi accanto ai colori è inoltre un requisito di progetto per gli utenti che distinguono con difficoltà il rosso dal verde.

- **RNF-06: Usabilità.** Un nuovo DEC, senza competenze informatiche specifiche, deve essere in grado di svolgere autonomamente le operazioni principali (consultare la mappa e la scheda di una zona, decidere su un consiglio, preparare e inviare un ordine, registrare un controllo e un sollecito) dopo al massimo 1 ora di affiancamento. **Motivazione:** l'interfaccia è destinata a personale non tecnico e l'adozione del sistema non deve richiedere corsi di formazione onerosi. Il valore di 1 ora è un'**assunzione del team** (CLAR-09), non essendo stato indicato dal Comune un tempo di formazione accettabile.

- **RNF-07: Sicurezza degli accessi.** Il sistema deve: richiedere password di almeno 10 caratteri; bloccare l'accesso a un account per 30 minuti dopo 5 tentativi di accesso consecutivi falliti, sbloccandolo automaticamente allo scadere del blocco (l'amministratore può sbloccarlo prima, RF-03); limitare la validità della password temporanea inviata all'attivazione o alla reimpostazione dell'account a 72 ore e quella del collegamento per il ripristino della password a 10 minuti; terminare automaticamente la sessione dopo 30 minuti di inattività; impedire a ciascun ruolo l'accesso a funzionalità e dati non previsti dai suoi permessi (RF-02), anche tentando di raggiungerli direttamente; trasmettere i dati tra browser e sistema esclusivamente su canale cifrato. **Motivazione:** il sistema gestisce dati amministrativi e contrattuali (ordini, controlli, solleciti, penali) con rilevanza amministrativa. In assenza di indicazioni dei servizi informatici del Comune, i valori sono un'**assunzione del team**, basata sulle pratiche comuni per applicazioni gestionali della Pubblica Amministrazione. Il blocco di 30 minuti coincide con il tempo di inattività dopo il quale la sessione viene chiusa e scoraggia i tentativi ripetuti senza richiedere l'intervento dell'amministratore; il collegamento di ripristino dura 10 minuti perché chi lo richiede lo usa subito, mentre la password temporanea dura 72 ore perché il nuovo dipendente potrebbe non leggere subito l'email di attivazione.

- **RNF-08: Tracciabilità.** Il registro delle azioni (RF-26) deve essere conservato per almeno 10 anni e non deve poter essere modificato o cancellato da alcun utente, compreso l'amministratore. Ogni voce deve riportare autore, data e ora e oggetto dell'azione. **Motivazione:** le informazioni su ordini, controlli, solleciti e penali hanno rilevanza amministrativa e contabile e possono essere oggetto di contestazioni con le ditte; la durata è allineata, per analogia, al termine decennale di conservazione delle scritture contabili (art. 2220 del Codice civile), come assunto dal team.

- **RNF-09: Protezione dei dati personali.** Il trattamento dei dati personali deve essere conforme al Regolamento (UE) 2016/679 (GDPR). Il sistema non deve acquisire dal portale delle segnalazioni i dati identificativi dei segnalanti, ma soltanto testo, fotografia, posizione e data (principio di minimizzazione, RF-14). I dati personali presenti nella corrispondenza con le ditte (ad esempio nomi e recapiti dei referenti) devono essere visibili soltanto ai ruoli che ne hanno bisogno e conservati secondo le regole di conservazione documentale del Comune. **Motivazione:** vincolo normativo. Il team ha deciso di non acquisire né conservare i dati identificativi dei segnalanti (CLAR-07), che non sono necessari alla gestione del verde e restano disponibili sul portale del Comune: in questo modo il sistema non tratta dati personali dei cittadini e non è necessario definire per essi un tempo di conservazione.

- **RNF-10: Configurabilità ed estendibilità.** L'inserimento di un nuovo contratto o di una nuova suddivisione in lotti e di una nuova ditta (da parte del RUP, RF-25), l'aggiunta di una nuova tipologia di zona o di elemento, di un nuovo modello di ordine e la modifica di pesi, soglie, frequenze e finestre stagionali (da parte dell'amministratore, RF-24) devono poter essere effettuati tramite le funzioni del sistema, senza modificare il software né interromperne il servizio. **Motivazione:** le lavorazioni, le tempistiche e i lotti sono stabiliti dai contratti d'appalto, che cambiano a ogni nuova gara (CLAR-02, CLAR-03); il sistema deve adattarsi alle regole del Comune e non il contrario.

- **RNF-11: Salvataggio e ripristino dei dati.** In caso di guasto, la perdita di dati non deve superare le ultime 24 ore di attività e il sistema deve poter essere ripristinato e reso nuovamente disponibile entro un massimo di 2 giorni. **Motivazione:** il tempo massimo di ripristino di 2 giorni coincide con il periodo di acquisizione delle segnalazioni confermato dal Comune (CLAR-04): un'interruzione di questa durata non comporta perdita di segnalazioni, che restano disponibili sul portale del Comune e vengono acquisite al ciclo successivo. La perdita massima di 24 ore è un'**assunzione del team**, ritenuta accettabile per il personale, che può reinserire le operazioni di una giornata.

### Informazioni dal Comune e assunzioni del team (CLAR) – requisiti non funzionali

| ID | Argomento | Stato | Contenuto | Requisiti interessati |
|---|---|---|---|---|
| CLAR-08 | Personale coinvolto | Confermato dal Comune | 18 dipendenti d'ufficio tra amministrativi e tecnici (di cui 4 part-time); 15 operai giardinieri, che non sono utenti del sistema. | RNF-01, RNF-03 |
| CLAR-09 | Formazione del personale | Assunzione del team | Durata massima di affiancamento per un nuovo utente: 1 ora. | RNF-06 |

## 4. Use Case

Elenco degli Use Case con il requisito di riferimento. Le descrizioni complete (flussi principali, alternativi ed eccezioni) sono nella sezione 4 del D1.

| Use Case | Nome | RF |
|---|---|---|
| UC-01 | Effettuare il login | RF-01 |
| UC-02 | Cambiare la password temporanea | RF-01 |
| UC-03 | Recuperare la password | RF-01 |
| UC-04 | Effettuare il logout | RF-01 |
| UC-05 | Visualizzare le funzionalità del proprio ruolo | RF-02 |
| UC-06 | Consultare gli account del personale | RF-03 |
| UC-07 | Creare un account | RF-03 |
| UC-08 | Modificare un account | RF-03 |
| UC-09 | Disattivare o riattivare un account | RF-03 |
| UC-10 | Caricare le fonti dei dati iniziali | RF-04 |
| UC-11 | Generare la proposta di suddivisione in zone | RF-04 |
| UC-12 | Consultare le zone proposte | RF-04 |
| UC-13 | Modificare una zona | RF-05 |
| UC-14 | Unire zone | RF-05 |
| UC-15 | Dividere una zona | RF-05 |
| UC-16 | Modificare il perimetro di una zona | RF-05 |
| UC-17 | Rinominare e classificare una zona | RF-05 |
| UC-18 | Approvare una zona | RF-05 |
| UC-19 | Inserire un elemento | RF-06 |
| UC-20 | Assegnare automaticamente un elemento a una zona | RF-06 |
| UC-21 | Modificare o rimuovere un elemento | RF-06 |
| UC-22 | Correggere l'assegnazione di un elemento | RF-06 |
| UC-23 | Registrare un'anomalia su un elemento | RF-06 |
| UC-24 | Visualizzare la mappa delle zone | RF-07 |
| UC-25 | Filtrare la mappa | RF-07 |
| UC-26 | Visualizzare gli elementi di una zona sulla mappa | RF-07 |
| UC-27 | Visualizzare la scheda sintetica di una zona | RF-07 |
| UC-28 | Consultare l'elenco delle zone | RF-08 |
| UC-29 | Consultare la scheda completa di una zona | RF-08 |
| UC-30 | Aggiornare lo stato delle zone | RF-09 |
| UC-31 | Consultare i fattori dello stato di una zona | RF-09 |
| UC-32 | Consultare la storia degli stati di una zona | RF-09 |
| UC-33 | Consultare i consigli di intervento di una zona | RF-10 |
| UC-34 | Consultare la motivazione di un consiglio | RF-10 |
| UC-35 | Decidere su un consiglio | RF-11 |
| UC-36 | Avviare i lavori da un consiglio | RF-11, RF-16 |
| UC-37 | Rimandare un consiglio | RF-11 |
| UC-38 | Dichiarare non necessario un intervento | RF-11 |
| UC-39 | Valutare l'utilità di un consiglio | RF-11 |
| UC-40 | Ricercare gli interventi nello storico | RF-12 |
| UC-41 | Consultare il dettaglio di un intervento | RF-12 |
| UC-42 | Esportare lo storico | RF-12 |
| UC-43 | Allegare documenti e fotografie a un intervento | RF-12 |
| UC-44 | Importare i dati storici | RF-13 |
| UC-45 | Correggere i record non associati | RF-13 |
| UC-46 | Acquisire le segnalazioni | RF-14 |
| UC-47 | Richiedere un'acquisizione immediata | RF-14 |
| UC-48 | Consultare le segnalazioni | RF-15 |
| UC-49 | Prendere in carico una segnalazione | RF-15 |
| UC-50 | Correggere la classificazione di una segnalazione | RF-15 |
| UC-51 | Gestire un gruppo di segnalazioni duplicate | RF-15 |
| UC-52 | Collegare una segnalazione a un intervento | RF-15 |
| UC-53 | Chiudere una segnalazione | RF-15 |
| UC-54 | Gestire un'emergenza | RF-15 |
| UC-55 | Creare un intervento | RF-16 |
| UC-56 | Creare un intervento manualmente | RF-16 |
| UC-57 | Creare un intervento urgente da un'emergenza | RF-16 |
| UC-58 | Inoltrare una richiesta di variante o di nuovo affidamento | RF-17 |
| UC-59 | Consultare le richieste in attesa di decisione | RF-17 |
| UC-60 | Accogliere una richiesta | RF-17 |
| UC-61 | Respingere una richiesta | RF-17 |
| UC-62 | Associare il contratto di affidamento a un intervento | RF-17 |
| UC-63 | Preparare un ordine di lavoro | RF-18 |
| UC-64 | Individuare contratto e ditta | RF-18 |
| UC-65 | Compilare l'ordine con il supporto del sistema | RF-18 |
| UC-66 | Inviare l'ordine alla ditta | RF-18 |
| UC-67 | Ricevere una risposta della ditta | RF-19 |
| UC-68 | Consultare la corrispondenza di un intervento | RF-19 |
| UC-69 | Associare manualmente una risposta a un intervento | RF-19 |
| UC-70 | Aggiornare lo stato di un intervento | RF-19 |
| UC-71 | Sollecitare una ditta | RF-19 |
| UC-72 | Consultare i lavori da controllare | RF-20 |
| UC-73 | Registrare un controllo | RF-20 |
| UC-74 | Registrare un controllo con esito positivo | RF-20 |
| UC-75 | Registrare un controllo con esito positivo con riserva | RF-20 |
| UC-76 | Registrare un controllo con esito negativo | RF-20 |
| UC-77 | Registrare una penale | RF-20 |
| UC-78 | Consultare la dashboard lavori | RF-21 |
| UC-79 | Consultare gli indicatori | RF-21 |
| UC-80 | Filtrare gli indicatori | RF-21 |
| UC-81 | Consultare il calendario della manutenzione | RF-22 |
| UC-82 | Pianificare un intervento nel calendario | RF-22 |
| UC-83 | Consultare le sovrapposizioni | RF-22 |
| UC-84 | Consultare carico di lavoro e spesa prevista | RF-22 |
| UC-85 | Ricevere una notifica | RF-23 |
| UC-86 | Consultare il centro notifiche | RF-23 |
| UC-87 | Aprire l'oggetto di una notifica | RF-23 |
| UC-88 | Configurare il calcolo dello stato delle zone | RF-24 |
| UC-89 | Configurare tipologie, frequenze e finestre stagionali | RF-24 |
| UC-90 | Configurare i modelli di ordine | RF-24 |
| UC-91 | Configurare acquisizione segnalazioni e notifiche | RF-24 |
| UC-92 | Spostare la scadenza di una lavorazione a corpo | RF-24 |
| UC-93 | Consultare ditte e contratti | RF-25 |
| UC-94 | Inserire o modificare una ditta | RF-25 |
| UC-95 | Gestire i contratti | RF-25 |
| UC-96 | Disattivare una ditta o un contratto | RF-25 |
| UC-97 | Consultare il registro delle azioni | RF-26 |
| UC-98 | Filtrare il registro | RF-26 |

## 5. Criteri di accettazione delle User Story pianificate

Sono riportati gli AC delle User Story nel perimetro di sviluppo (vedi `docs/backlog.md`). Gli AC delle altre storie sono nella sezione 5 del D1. Nella spec di ogni US (`specs/<epica>/us-NN-*/spec.md`) ogni AC viene riscritto in forma Given/When/Then.

### US-01 – Accedere a Treento

**Sprint 1** · 3 SP · Epica accesso-personale · RF-01, RF-02 · UC-01

Come **membro del personale comunale**, voglio **accedere a Treento con il mio nome utente e la mia password**, in modo da **utilizzare le funzionalità previste per il mio ruolo**.

| ID | Criterio di accettazione |
|---|---|
| AC-US01-01 | Il sistema consente l'accesso con nome utente e password a chi possiede un account attivo. |
| AC-US01-02 | Dopo l'accesso il sistema riconosce il ruolo dell'utente (DEC, RUP o amministratore) e avvia la sessione con le funzionalità di quel ruolo (US-05). |
| AC-US01-03 | Se nome utente o password non sono corretti, il sistema nega l'accesso con un messaggio generico, che non indica quale dei due dati è errato. |
| AC-US01-04 | Dopo 5 tentativi consecutivi falliti il sistema blocca l'account per 30 minuti e ne informa l'utente; trascorsi i 30 minuti l'account torna utilizzabile automaticamente (RNF-07). |
| AC-US01-05 | Se l'account è disattivato, il sistema nega l'accesso e invita l'utente a rivolgersi all'amministratore. |
| AC-US01-06 | Ogni accesso riuscito e ogni tentativo fallito è registrato nel registro delle azioni (RF-26). |

### US-02 – Impostare la password personale al primo accesso

**Sprint 1** · 2 SP · Epica accesso-personale · RF-01, RF-03 · UC-02

Come **nuovo membro del personale comunale**, voglio **sostituire la password temporanea ricevuta con una password personale al primo accesso**, in modo da **essere l'unico a conoscere le credenziali del mio account**.

| ID | Criterio di accettazione |
|---|---|
| AC-US02-01 | Al primo accesso con la password temporanea il sistema richiede una nuova password prima di rendere disponibili le funzionalità. |
| AC-US02-02 | Il sistema accetta la nuova password solo se ha almeno 10 caratteri (RNF-07), è confermata correttamente ed è diversa da quella temporanea; altrimenti indica il motivo. |
| AC-US02-03 | Dopo il cambio la password temporanea non è più valida e l'accesso prosegue normalmente. |
| AC-US02-04 | Se l'utente interrompe l'operazione, l'accesso non viene completato e al login successivo il sistema richiede di nuovo il cambio. |
| AC-US02-05 | La password temporanea è valida 72 ore dall'invio; se è scaduta, il sistema non consente l'accesso e invita a chiedere all'amministratore un nuovo invio (US-08). |

### US-05 – Utilizzare solo le funzionalità del proprio ruolo

**Sprint 1** · 5 SP · Epica accesso-personale · RF-02, RF-26 · UC-05

Come **membro del personale comunale**, voglio **avere a disposizione soltanto le funzionalità previste per il mio ruolo**, in modo da **lavorare sulle informazioni di mia competenza senza rischiare di compiere operazioni che non mi spettano**.

| ID | Criterio di accettazione |
|---|---|
| AC-US05-01 | Il DEC può consultare e gestire zone, elementi, segnalazioni, interventi, ordini, comunicazioni con le ditte, controlli, solleciti, penali e calendario, su tutte le zone e tutti i contratti, indipendentemente dal lotto. |
| AC-US05-02 | Il RUP può consultare tutte le informazioni gestite dal DEC, ma non può creare, modificare, inviare o annullare interventi, zone o altre informazioni operative. |
| AC-US05-03 | Il RUP può decidere sulle richieste di variante o di nuovo affidamento e gestire l'anagrafica di ditte e contratti, unica informazione che può modificare. |
| AC-US05-04 | L'amministratore può gestire gli account, la configurazione e l'importazione dei dati e dispone di un accesso tecnico a tutte le funzionalità; ogni sua operazione è registrata. |
| AC-US05-05 | Se un utente tenta di raggiungere direttamente una funzionalità non prevista per il suo ruolo, il sistema nega l'accesso, lo informa e registra il tentativo. |
| AC-US05-06 | Dopo l'accesso il sistema presenta il punto di partenza del ruolo: la mappa delle zone per DEC e RUP, le funzioni di amministrazione per l'amministratore. |

### US-07 – Creare l'account di un membro del personale

**Sprint 1** · 3 SP · Epica accesso-personale · RF-03, RF-01, RF-26 · UC-07

Come **amministratore**, voglio **creare l'account di un nuovo membro del personale assegnandogli un ruolo**, in modo che **possa iniziare a usare Treento con i permessi corretti**.

| ID | Criterio di accettazione |
|---|---|
| AC-US07-01 | Il sistema richiede nome, cognome, indirizzo email istituzionale e ruolo (DEC, RUP o amministratore) e non crea l'account se uno di questi dati manca o non è valido, indicando quale. |
| AC-US07-02 | Il sistema impedisce la creazione di un account con un indirizzo email già associato a un altro account attivo; l'email di un account disattivato può essere usata per un nuovo account. |
| AC-US07-03 | Alla creazione il sistema invia all'indirizzo indicato una password temporanea, valida 72 ore, tramite la posta elettronica istituzionale. |
| AC-US07-04 | Se l'invio della password non riesce, l'account viene comunque creato, il sistema lo segnala e consente di ripetere l'invio. |
| AC-US07-05 | La creazione dell'account è registrata nel registro delle azioni. |

### US-28 – Vedere lo stato del verde sulla mappa

**Sprint 1** · 5 SP · Epica mappa-aree-verdi · RF-07 · UC-24

Come **DEC o RUP**, voglio **vedere su una mappa di Trento tutte le zone con il loro stato e le eventuali emergenze**, in modo da **capire a colpo d'occhio dove il verde richiede attenzione**.

| ID | Criterio di accettazione |
|---|---|
| AC-US28-01 | La mappa mostra tutte le zone operative con il loro nome e lo stato: verde (in ordine), giallo (richiede attenzione), rosso (richiede lavori), grigio (dati insufficienti o non aggiornati). |
| AC-US28-02 | Lo stato di ogni zona è comunicato anche tramite icona o motivo e non solo tramite il colore (RNF-05); il sistema mostra la legenda di stati e simboli. |
| AC-US28-03 | Gli elementi o le posizioni in emergenza sono evidenziati in rosso con un simbolo di emergenza distinto dallo stato della zona, visibile a qualsiasi livello di dettaglio; la zona non cambia stato per effetto dell'emergenza. |
| AC-US28-04 | Le zone con un intervento concluso in attesa di controllo mostrano un indicatore di controllo in corso. |
| AC-US28-05 | L'utente può visualizzare i confini dei 7 lotti con il loro nome. |
| AC-US28-06 | Se il servizio cartografico non risponde, il sistema lo segnala e propone l'elenco delle zone (US-32). |
| AC-US28-07 | Il caricamento completo della mappa avviene entro 4 secondi per almeno il 95% delle richieste (RNF-03). |
| AC-US28-08 | L'utente può esplorare la mappa ingrandendola, riducendola e spostandola; durante l'esplorazione zone, stati ed emergenze restano visibili. |

### US-34 – Conoscere lo stato di ogni zona

**Sprint 2** · 5 SP · Epica stato-consigli · RF-09, RF-24 · UC-30

Come **DEC**, voglio **che il sistema calcoli lo stato di ogni zona combinando lavori, controlli, segnalazioni e anomalie**, in modo da **sapere dove intervenire senza dover verificare a mano ogni zona**.

| ID | Criterio di accettazione |
|---|---|
| AC-US34-01 | Lo stato di ogni zona considera il tempo trascorso dall'ultimo intervento con controllo positivo rispetto alle tempistiche previste dal contratto per la zona o, in assenza, alla frequenza configurata per la tipologia della zona e per il periodo dell'anno. |
| AC-US34-02 | Lo stato considera le lavorazioni a corpo scadute e non risultate eseguite e gli esiti negativi dei controlli non ancora risolti. |
| AC-US34-03 | Lo stato considera le segnalazioni aperte, per numero, gravità e anzianità, e le anomalie registrate sui singoli elementi. |
| AC-US34-04 | I fattori sono combinati, con i pesi configurati, in un punteggio di criticità tradotto in verde, giallo o rosso secondo le soglie configurate (RF-24). |
| AC-US34-05 | Una zona con un intervento concluso in attesa di controllo mantiene lo stato precedente, con l'indicatore di controllo in corso. |
| AC-US34-06 | Le emergenze su singoli elementi e le segnalazioni già coperte dalla programmazione (US-57) non peggiorano lo stato della zona. |
| AC-US34-07 | Per ogni zona il sistema conserva, insieme allo stato, il punteggio e il contributo dei fattori che lo hanno determinato (US-38). |

### US-38 – Capire perché una zona ha un certo stato

**Sprint 2** · 2 SP · Epica stato-consigli · RF-09 · UC-31

Come **DEC o RUP**, voglio **vedere quali fattori determinano lo stato di una zona**, in modo da **capire il motivo del colore e fidarmi della valutazione del sistema**.

| ID | Criterio di accettazione |
|---|---|
| AC-US38-01 | Il sistema mostra il punteggio di criticità della zona, la soglia raggiunta e il contributo di ciascun fattore. |
| AC-US38-02 | Ogni fattore è descritto in linguaggio comune (es. «ultimo sfalcio con controllo positivo 45 giorni fa, previsto ogni 30»). |
| AC-US38-03 | Il sistema indica la data dell'ultimo aggiornamento dello stato. |
| AC-US38-04 | Per una zona grigia il sistema elenca i dati mancanti o non aggiornati. |

### US-36 – Riconoscere le zone con dati insufficienti

**Sprint 2** · 2 SP · Epica stato-consigli · RF-09, RF-04, RF-24 · UC-30

Come **DEC**, voglio **che le zone per cui i dati sono insufficienti o non aggiornati siano indicate in grigio con l'elenco dei dati mancanti**, in modo da **non fidarmi di uno stato calcolato su informazioni incomplete e sapere che cosa completare**.

| ID | Criterio di accettazione |
|---|---|
| AC-US36-01 | Una zona per la quale i dati disponibili non sono sufficienti a calcolare lo stato è grigia. |
| AC-US36-02 | Una zona i cui dati non sono aggiornati oltre il limite configurato (inizialmente 12 mesi, RF-24) è grigia. |
| AC-US36-03 | Per ogni zona grigia il sistema indica quali dati mancano o non sono aggiornati. |
| AC-US36-04 | Quando i dati mancanti vengono completati o aggiornati, al ricalcolo successivo la zona assume lo stato verde, giallo o rosso. |
| AC-US36-05 | Per una zona grigia perché i dati non sono aggiornati, il DEC può chiedere di calcolarne comunque lo stato con gli ultimi dati disponibili; la zona assume lo stato calcolato, con l'indicazione che si basa su dati non aggiornati. |

### US-26 – Registrare un'anomalia su un elemento

**Sprint 2** · 3 SP · Epica zone-elementi · RF-06, RF-09 · UC-23

Come **DEC**, voglio **registrare un'anomalia su un singolo elemento, come una fontana guasta o un controllo di stabilità scaduto**, in modo che **il problema concorra allo stato della zona e non venga dimenticato**.

| ID | Criterio di accettazione |
|---|---|
| AC-US26-01 | Il DEC può registrare un'anomalia su un elemento indicando tipo, gravità, descrizione ed eventuali fotografie; il sistema non la registra se mancano tipo o gravità. |
| AC-US26-02 | L'anomalia è visibile sull'elemento nella mappa e nella scheda della zona. |
| AC-US26-03 | Dopo la registrazione il sistema ricalcola lo stato della zona. |
| AC-US26-04 | Dopo la registrazione il DEC può avviare la creazione di un intervento con elemento e anomalia già indicati (US-67). |

### US-31 – Consultare la scheda sintetica di una zona dalla mappa

**Sprint 2** · 2 SP · Epica mappa-aree-verdi · RF-07, RF-08 · UC-27

Come **DEC o RUP**, voglio **leggere una sintesi della situazione di una zona selezionandola sulla mappa**, in modo da **valutarla rapidamente senza aprirne la scheda completa**.

| ID | Criterio di accettazione |
|---|---|
| AC-US31-01 | Selezionando una zona il sistema mostra nome, tipologia, lotto, stato con una breve motivazione, composizione, ultimi interventi e controlli, prossime lavorazioni a corpo previste, segnalazioni aperte ed eventuali emergenze. |
| AC-US31-02 | Dalla scheda sintetica l'utente può aprire la scheda completa della zona. |
| AC-US31-03 | Se i dati della zona non possono essere caricati, il sistema mostra un messaggio di errore. |

### US-32 – Consultare l'elenco delle zone

**Sprint 2** · 2 SP · Epica mappa-aree-verdi · RF-08 · UC-28

Come **DEC o RUP**, voglio **consultare l'elenco di tutte le zone ordinandolo per gravità, lotto, quartiere o data dell'ultimo intervento**, in modo da **individuare le zone su cui intervenire anche senza usare la mappa**.

| ID | Criterio di accettazione |
|---|---|
| AC-US32-01 | Il sistema mostra l'elenco di tutte le zone operative con nome, lotto, quartiere, tipologia, stato (anche con icona) e data dell'ultimo intervento, ordinato inizialmente per gravità. |
| AC-US32-02 | L'utente può ordinare l'elenco per gravità, lotto, quartiere e data dell'ultimo intervento e cercare una zona per nome. |
| AC-US32-03 | Selezionando una zona l'utente ne apre la scheda completa (US-33). |
| AC-US32-04 | Se nessuna zona corrisponde alla ricerca, il sistema mostra un messaggio informativo. |

### US-04 – Chiudere la sessione di lavoro

**Sprint 2** · 1 SP · Epica accesso-personale · RF-01 · UC-04

Come **membro del personale comunale**, voglio **chiudere la mia sessione quando smetto di lavorare**, in modo che **nessun altro possa usare il mio account dalla postazione**.

| ID | Criterio di accettazione |
|---|---|
| AC-US04-01 | L'utente autenticato può chiudere la sessione in qualsiasi momento; per usare di nuovo il sistema è necessario un nuovo accesso. |
| AC-US04-02 | Se ci sono modifiche non salvate, il sistema chiede conferma prima di chiudere la sessione; se l'utente annulla, la sessione resta aperta. |
| AC-US04-03 | Dopo 30 minuti di inattività il sistema chiude automaticamente la sessione e alla successiva azione informa l'utente che deve accedere di nuovo (RNF-07). |

### US-67 – Creare un intervento

**Sprint 3** · 3 SP · Epica interventi-controlli · RF-16, RF-26 · UC-55, UC-56

Come **DEC**, voglio **creare un intervento su una zona o su specifici elementi anche quando non è proposto dal sistema**, in modo da **disporre i lavori che emergono da una segnalazione telefonica, da un controllo, da un'anomalia o da una mia valutazione**.

| ID | Criterio di accettazione |
|---|---|
| AC-US67-01 | Il DEC può creare un intervento indicando zona, elementi coinvolti, tipo di lavoro, descrizione, scadenza prevista, eventuali segnalazioni collegate, costo stimato ed eventuale origine (es. segnalazione telefonica); il sistema non lo crea se mancano i dati obbligatori. |
| AC-US67-02 | Se la creazione parte da una zona, una segnalazione, un'anomalia o un controllo, il sistema precompila i dati disponibili. |
| AC-US67-03 | Se per la zona esiste un consiglio attivo dello stesso tipo, il sistema lo segnala e propone di avviare i lavori da quel consiglio (US-44). |
| AC-US67-04 | Se il tipo di lavoro è una lavorazione a corpo già prevista dal contratto per la zona, il sistema lo segnala e propone di sollecitare la ditta (US-84) invece di creare un intervento. |
| AC-US67-05 | Se sulla stessa zona e nello stesso periodo esiste un intervento o una lavorazione a corpo sovrapposti, il sistema li mostra; il DEC può confermare comunque, modificare il periodo o collegare le segnalazioni al lavoro esistente. |
| AC-US67-06 | L'intervento creato è nello stato «da ordinare», è contrassegnato come creato manualmente, compare nella dashboard e nel calendario e l'operazione è registrata. |

### US-68 – Sapere con quale contratto e quale ditta eseguire un intervento

**Sprint 3** · 5 SP · Epica interventi-controlli · RF-16, RF-25 · UC-55

Come **DEC**, voglio **che alla creazione di un intervento il sistema individui il contratto attivo e la ditta che possono eseguirlo e lo classifichi come lavorazione a misura o come lavoro non previsto dal contratto**, in modo da **seguire subito la procedura corretta senza consultare i documenti di gara**.

| ID | Criterio di accettazione |
|---|---|
| AC-US68-01 | Alla creazione il sistema individua, in base al lotto della zona e al tipo di lavoro, il contratto attivo che comprende la lavorazione e la ditta titolare, e classifica l'intervento come lavorazione a misura prevista dal contratto. |
| AC-US68-02 | Se nessun contratto attivo comprende la lavorazione, il sistema classifica l'intervento come lavoro non previsto dal contratto e propone di inoltrare la richiesta al RUP (US-70) anziché preparare l'ordine. |
| AC-US68-03 | Se più contratti attivi comprendono la lavorazione (es. contratto di lotto e appalto per potature specializzate), il sistema li mostra e il DEC sceglie il contratto. |
| AC-US68-04 | Il DEC può correggere la classificazione proposta indicandone il motivo (es. la lavorazione supera le quantità previste dal contratto). |
| AC-US68-05 | Contratto, ditta e classificazione sono registrati sull'intervento insieme all'eventuale correzione del DEC. |

### US-75 – Preparare un ordine di lavoro dal modello

**Sprint 3** · 5 SP · Epica interventi-controlli · RF-18, RF-24, RF-25 · UC-63, UC-64

Come **DEC**, voglio **preparare l'ordine di lavoro per un intervento a partire dal modello della tipologia di lavoro, con contratto e ditta già indicati**, in modo da **ottenere un ordine completo e conforme senza riscriverlo ogni volta**.

| ID | Criterio di accettazione |
|---|---|
| AC-US75-01 | Il sistema consente di preparare l'ordine solo per interventi relativi a lavorazioni a misura previste dal contratto o a lavori non previsti accolti dal RUP e associati al contratto di affidamento; negli altri casi ne indica il motivo. |
| AC-US75-02 | Il sistema mostra contratto, ditta, lotto, periodo di validità, DEC di riferimento, voce di lavorazione e indirizzo di contatto della ditta, che il DEC conferma; se più contratti comprendono la lavorazione, il DEC può sceglierne un altro indicandone il motivo. |
| AC-US75-03 | Se il contratto non è più valido o la ditta è disattivata, il sistema lo segnala e chiede di riclassificare l'intervento. |
| AC-US75-04 | Il sistema precompila l'ordine secondo il modello configurato per la tipologia di lavoro; se il modello non esiste, usa il modello generico e avvisa l'amministratore. |
| AC-US75-05 | Il sistema salva l'ordine come pronto per l'invio solo se tutti i campi obbligatori sono compilati e sono allegati i documenti richiesti dal modello; altrimenti indica che cosa manca. |
| AC-US75-06 | Il DEC può salvare un ordine incompleto come bozza e completarlo in seguito. |

### US-77 – Inviare l'ordine alla ditta

**Sprint 3** · 3 SP · Epica interventi-controlli · RF-18, RF-19 · UC-66

Come **DEC**, voglio **inviare alla ditta l'ordine confermato tramite la posta elettronica istituzionale del Comune**, in modo che **l'ordine abbia valore ufficiale e resti archiviato con l'intervento**.

| ID | Criterio di accettazione |
|---|---|
| AC-US77-01 | Prima dell'invio il sistema mostra destinatario, riferimenti dell'intervento e del contratto, testo e allegati e richiede la conferma esplicita del DEC. |
| AC-US77-02 | Il sistema blocca l'invio se l'ordine è incompleto o se l'intervento non è ordinabile (contratto non associato o, per i lavori non previsti, richiesta non accolta dal RUP), indicandone il motivo. |
| AC-US77-03 | L'ordine è inviato dalla casella di posta elettronica istituzionale del Comune all'indirizzo di contatto della ditta. |
| AC-US77-04 | Dopo l'invio confermato l'intervento passa a «ordine inviato» con la data di invio e l'ordine è visibile nella corrispondenza dell'intervento. |
| AC-US77-05 | Se l'invio non riesce, il sistema lo segnala, lascia l'intervento nello stato precedente e consente di riprovare. |
| AC-US77-06 | L'invio è registrato nel registro delle azioni. |

### US-81 – Aggiornare lo stato di un intervento

**Sprint 3** · 3 SP · Epica interventi-controlli · RF-19, RF-20 · UC-70

Come **DEC**, voglio **aggiornare lo stato di un intervento in base a quanto comunicato dalla ditta**, in modo che **dashboard e calendario mostrino sempre l'avanzamento reale dei lavori**.

| ID | Criterio di accettazione |
|---|---|
| AC-US81-01 | Il sistema consente solo le transizioni ammesse: ordine inviato → accettato dalla ditta → in corso → concluso in attesa di controllo; una transizione non ammessa è segnalata e non applicata. |
| AC-US81-02 | Ogni aggiornamento riporta la data ed eventualmente il collegamento alla comunicazione della ditta. |
| AC-US81-03 | Il DEC può aggiornare le date effettive di inizio e fine e, per le lavorazioni a misura, il costo comunicato dalla ditta. |
| AC-US81-04 | Se la ditta ha rifiutato l'ordine, il DEC può indicarlo e l'intervento torna «da ordinare». |
| AC-US81-05 | Quando l'intervento diventa «concluso in attesa di controllo», la zona mantiene lo stato precedente con l'indicatore di controllo in corso e l'intervento compare tra i lavori da controllare (US-85). |
| AC-US81-06 | Ogni aggiornamento è registrato e dashboard e calendario sono aggiornati. |

### US-40 – Ottenere proposte di intervento per una zona

**Sprint 4** · 5 SP · Epica stato-consigli · RF-10 · UC-33

Come **DEC**, voglio **che il sistema mi proponga per ogni zona quali lavori eseguire, entro quando e con quale gravità**, in modo da **pianificare gli interventi prima che i problemi diventino gravi**.

| ID | Criterio di accettazione |
|---|---|
| AC-US40-01 | Per ogni zona il sistema produce proposte di intervento, ciascuna con lavori da eseguire, data entro cui eseguirli e livello di gravità. |
| AC-US40-02 | Le proposte tengono conto di meteo dei mesi precedenti, data e tipo degli ultimi interventi e controlli, lavorazioni previste dal contratto, segnalazioni ricevute, tipologia e composizione della zona. |
| AC-US40-03 | Ogni proposta è accompagnata da una motivazione breve in linguaggio comune (la motivazione completa è trattata in US-43). |
| AC-US40-04 | Le proposte di una zona sono aggiornate quando cambiano i dati su cui si basano. |
| AC-US40-05 | Nessuna proposta produce effetti (interventi, ordini, solleciti) senza una decisione esplicita del DEC. |
| AC-US40-06 | Se le proposte non possono essere generate, il sistema lo segnala e le altre informazioni della zona restano consultabili. |

### US-41 – Consultare i consigli di intervento di una zona

**Sprint 4** · 3 SP · Epica stato-consigli · RF-10, RF-08 · UC-33

Come **DEC o RUP**, voglio **vedere in apertura della scheda di una zona i consigli di intervento correnti**, in modo da **sapere subito che cosa il sistema suggerisce per quella zona**.

| ID | Criterio di accettazione |
|---|---|
| AC-US41-01 | La scheda della zona mostra in apertura i consigli attivi con lavori, scadenza, gravità, collocazione contrattuale (US-42) e motivazione breve. |
| AC-US41-02 | I consigli rimandati sono mostrati separatamente, con data di riesame e motivazione del rinvio. |
| AC-US41-03 | Se non ci sono consigli, il sistema lo comunica e indica la prossima scadenza attesa dal calendario. |
| AC-US41-04 | Da ogni consiglio l'utente può aprire la motivazione completa (US-43). |
| AC-US41-05 | Il RUP può consultare i consigli, ma le decisioni sono disponibili solo al DEC (US-44…US-46). |

### US-44 – Avviare i lavori a partire da un consiglio

**Sprint 4** · 5 SP · Epica stato-consigli · RF-11, RF-16, RF-17 · UC-35, UC-36

Come **DEC**, voglio **dare seguito a un consiglio avviando i lavori nel modo previsto dal contratto**, in modo da **trasformare rapidamente la proposta in un'azione concreta**.

| ID | Criterio di accettazione |
|---|---|
| AC-US44-01 | Per un consiglio relativo a una lavorazione a misura il sistema crea un intervento «da ordinare» con zona, elementi, lavori, scadenza, segnalazioni, contratto e ditta già indicati, che il DEC può modificare prima della conferma. |
| AC-US44-02 | Per un consiglio relativo a un lavoro non previsto dal contratto il sistema crea l'intervento e avvia la richiesta di variante o di nuovo affidamento al RUP (RF-17). |
| AC-US44-03 | Per un consiglio relativo a una lavorazione a corpo il sistema non crea un nuovo intervento ma mostra la lavorazione prevista con la sua scadenza, su cui il DEC può registrare un controllo o inviare un sollecito. |
| AC-US44-04 | Se sulla zona esiste già un intervento aperto dello stesso tipo, il sistema lo segnala e propone di collegarvi il consiglio. |
| AC-US44-05 | La decisione «avviato» è registrata e collegata al consiglio e all'intervento o alla lavorazione corrispondente. |
| AC-US44-06 | Dopo la creazione di un intervento «da ordinare» il DEC può preparare subito l'ordine oppure in seguito. |

### US-86 – Registrare un controllo con esito positivo

**Sprint 4** · 5 SP · Epica interventi-controlli · RF-20, RF-09, RF-12, RF-26 · UC-73, UC-74

Come **DEC**, voglio **registrare l'esito positivo di un controllo su un lavoro**, in modo da **chiudere il lavoro e far tornare lo stato della zona coerente con la situazione reale**.

| ID | Criterio di accettazione |
|---|---|
| AC-US86-01 | Il DEC può registrare un controllo con esito positivo su un intervento, una lavorazione a corpo o una zona, con i dati comuni a tutti i controlli. |
| AC-US86-02 | Il sistema chiede conferma della data di esecuzione e, per le lavorazioni a misura, del costo finale. |
| AC-US86-03 | Dopo la registrazione l'intervento è «chiuso» oppure la lavorazione a corpo è considerata eseguita, e il lavoro è inserito nello storico. |
| AC-US86-04 | La data di esecuzione diventa il riferimento per le scadenze successive; lo stato della zona è ricalcolato e l'indicatore di controllo in corso è rimosso. |
| AC-US86-05 | Il sistema propone la chiusura delle segnalazioni collegate e chiude l'eventuale emergenza collegata. |
| AC-US86-06 | Se il lavoro era stato sollecitato, il sistema registra che è stato eseguito a seguito del sollecito e non consente più di registrare una penale per quel sollecito. |
| AC-US86-07 | Il controllo è registrato entro 2 secondi per almeno il 95% delle richieste (RNF-03) ed è riportato nel registro delle azioni. |

### US-88 – Registrare un controllo con esito negativo

**Sprint 5** · 3 SP · Epica interventi-controlli · RF-20, RF-19 · UC-73, UC-76

Come **DEC**, voglio **registrare l'esito negativo di un controllo con le carenze rilevate e sollecitare subito la ditta**, in modo che **il lavoro resti aperto finché non viene eseguito correttamente**.

| ID | Criterio di accettazione |
|---|---|
| AC-US88-01 | Il sistema richiede la descrizione delle carenze rilevate e non registra il controllo senza di essa. |
| AC-US88-02 | Dopo la registrazione l'intervento torna «in corso» oppure la lavorazione a corpo resta da eseguire. |
| AC-US88-03 | La zona mantiene lo stato precedente e il controllo negativo concorre al calcolo del suo stato. |
| AC-US88-04 | Il sistema avvia l'invio del sollecito alla ditta con le carenze rilevate (US-84). |
| AC-US88-05 | Se l'invio del sollecito non riesce, il controllo resta registrato e il lavoro compare nella dashboard come «sollecito da inviare». |
| AC-US88-06 | Se per lo stesso lavoro era già stato inviato un sollecito con termine scaduto, il sistema propone di registrare una penale (US-89), in alternativa o in aggiunta a un nuovo sollecito. |

### US-84 – Sollecitare una ditta

**Sprint 5** · 3 SP · Epica interventi-controlli · RF-19, RF-20 · UC-71

Come **DEC**, voglio **inviare un sollecito alla ditta per un lavoro in ritardo, senza risposta o con controllo negativo, indicando il termine entro cui eseguirlo**, in modo da **ottenere l'esecuzione del lavoro e documentare formalmente la richiesta**.

| ID | Criterio di accettazione |
|---|---|
| AC-US84-01 | Il DEC può sollecitare la ditta per un intervento o una lavorazione a corpo in ritardo, senza risposta o con controllo negativo. |
| AC-US84-02 | Il sistema precompila il sollecito con riferimento al lavoro e al contratto, scadenza superata o esito del controllo e correzioni richieste; il DEC può modificarne il testo. |
| AC-US84-03 | Il DEC indica il termine entro cui eseguire il lavoro, che diventa la nuova scadenza; il sistema conserva quella originaria. |
| AC-US84-04 | Il sollecito è inviato tramite la posta elettronica istituzionale all'indirizzo di contatto della ditta e archiviato nella corrispondenza del lavoro con data e motivo. |
| AC-US84-05 | Se l'invio non riesce, il sistema lo segnala, non registra il sollecito come inviato e consente di riprovare. |
| AC-US84-06 | Il sollecito inviato è conteggiato per il lavoro e per la ditta e da quel momento è possibile registrare una penale per lo stesso lavoro (US-89). |

### US-83 – Riconoscere i lavori in ritardo

**Sprint 5** · 2 SP · Epica interventi-controlli · RF-19, RF-21 · UC-78

Come **DEC**, voglio **che il sistema contrassegni automaticamente come in ritardo gli interventi e le lavorazioni a corpo che hanno superato la scadenza senza risultare eseguiti**, in modo da **accorgermene subito e sollecitare la ditta**.

| ID | Criterio di accettazione |
|---|---|
| AC-US83-01 | Un intervento non concluso o una lavorazione a corpo non risultata eseguita che ha superato la scadenza prevista è contrassegnato come «in ritardo». |
| AC-US83-02 | L'indicazione di ritardo è visibile nella scheda del lavoro, nella dashboard e nel calendario, con il numero di giorni di ritardo. |
| AC-US83-03 | Il contrassegno di ritardo viene rimosso quando il lavoro risulta concluso o eseguito; se un sollecito fissa un nuovo termine, il ritardo è calcolato rispetto al nuovo termine, conservando la scadenza originaria. |
| AC-US83-04 | Dal lavoro in ritardo il DEC può avviare direttamente un sollecito alla ditta (US-84). |

### US-76 – Ottenere una proposta per il contenuto dell'ordine

**Sprint 5** · 5 SP · Epica interventi-controlli · RF-18, RF-10 · UC-65

Come **DEC**, voglio **che il sistema proponga le lavorazioni principali e la descrizione dell'intervento sulla base di segnalazioni e consigli**, in modo da **compilare l'ordine più rapidamente mantenendo il controllo sul contenuto**.

| ID | Criterio di accettazione |
|---|---|
| AC-US76-01 | L'ordine contiene dati della zona, elementi, contratto e voci di lavorazione, lavori consigliati, scadenza proposta e riferimenti a contratto, intervento ed eventuale decisione del RUP. |
| AC-US76-02 | Il sistema propone le lavorazioni principali e una descrizione dell'intervento sulla base delle segnalazioni e delle previsioni, indicando i dati su cui si basa. |
| AC-US76-03 | Il DEC può modificare, aggiungere o eliminare lavorazioni e testo, oppure scartare la proposta e compilare la descrizione manualmente. |
| AC-US76-04 | Il sistema conserva sia la proposta originaria sia la versione modificata dal DEC. |
| AC-US76-05 | Se la proposta non può essere generata, il sistema lo segnala e l'ordine resta compilabile manualmente con i soli dati del modello. |

### US-29 – Filtrare la mappa

**Sprint 5** · 3 SP · Epica mappa-aree-verdi · RF-07 · UC-25

Come **DEC o RUP**, voglio **filtrare la mappa per stato, lotto, quartiere, tipo di elemento o tipo di lavoro in corso**, in modo da **concentrarmi solo sulle zone che mi interessano**.

| ID | Criterio di accettazione |
|---|---|
| AC-US29-01 | L'utente può filtrare la mappa per stato, lotto, quartiere, tipo di elemento e tipo di lavoro in corso, anche combinando più criteri. |
| AC-US29-02 | La mappa mostra solo zone ed elementi che soddisfano i filtri e indica i filtri attivi. |
| AC-US29-03 | Quando sono attivi dei filtri, anche gli elementi in emergenza sono mostrati solo se soddisfano i filtri; rimuovendo i filtri tornano visibili. |
| AC-US29-04 | Se nessuna zona corrisponde ai filtri, il sistema lo comunica e propone di modificarli. |
| AC-US29-05 | L'utente può rimuovere i filtri e tornare a vedere tutte le zone. |

