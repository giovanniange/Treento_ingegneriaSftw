# 1. Il progetto Treento

[SLIDES PITCH – da inserire: slide fornite dal team]

*Nota.* Dopo il pitch, il confronto con l'ufficio comunale che si occupa del verde (risposte del 27/10/2026 e successive conferme) ha permesso di precisare il progetto: i ruoli del personale (DEC e RUP), l'organizzazione della manutenzione in lotti e contratti d'appalto, i controlli sui lavori e le penali. La descrizione che segue rappresenta il progetto nella sua versione attuale, che costituisce la baseline del D1; le modifiche successive alla baseline sono tracciate nella sezione 8.

## Il problema

Il patrimonio verde del Comune di Trento comprende elementi molto diversi tra loro: parchi e giardini, aiuole, alberate stradali, piazze alberate, fontane, aree giochi e arredi. Tutti richiedono una manutenzione continua: sfalci, potature, trattamenti fitosanitari, sostituzione di piante, riparazioni e, per le fontane, la chiusura invernale e la riapertura primaverile, un tema particolarmente sentito in un territorio esposto al rischio di gelo.

La manutenzione ordinaria è affidata a ditte esterne tramite gare d'appalto. Il servizio di manutenzione delle aree verdi è suddiviso in 7 lotti territoriali, a cui si aggiungono appalti per le potature specializzate e appalti di lavori per le manutenzioni straordinarie. Ogni contratto stabilisce le lavorazioni cicliche da svolgere nell'anno con le relative tempistiche (lavorazioni *a corpo*, come gli sfalci o la chiusura delle fontane) e le lavorazioni da eseguire su indicazione e pagate a prezzo unitario (lavorazioni *a misura*, come la sostituzione di un gioco). L'esecuzione di ciascun contratto è seguita da un funzionario comunale, il **DEC** (direttore dell'esecuzione del contratto), che con i suoi assistenti impartisce le indicazioni alle ditte, controlla i lavori svolti e applica le penali previste per i lavori non eseguiti, previo sollecito. I lavori non previsti dal contratto richiedono invece il coinvolgimento del **RUP** (responsabile unico del progetto) per una variante o un nuovo affidamento.

Le informazioni necessarie per questa attività sono oggi distribuite in luoghi diversi: il software gestionale interno, che conserva lo storico di controlli e interventi solo per una parte degli elementi (giochi e alberi); la cartografia comunale con il censimento del verde; i documenti di gara e i contratti di ciascun lotto; le comunicazioni con le ditte; le segnalazioni dei cittadini raccolte sul portale comunale; le scadenze stagionali previste dai contratti. Il personale non dispone di un quadro complessivo e aggiornato di quali aree siano in ordine, quali richiedano attenzione e quali necessitino di interventi urgenti, né di una visione unica di quali lavorazioni previste dai contratti siano state eseguite, controllate o sollecitate. Ne deriva una gestione orientata all'emergenza più che alla programmazione, con difficoltà nel collegare segnalazioni, lavori e controlli e nel fornire dati affidabili sull'esecuzione dei contratti, sulle ditte e sulla spesa.

## La soluzione proposta

Il progetto ha come obiettivo la realizzazione di Treento, un'applicazione web per la gestione del verde pubblico del Comune di Trento, accessibile via browser e destinata esclusivamente al personale comunale dell'ufficio del verde, con tre ruoli: il **DEC**, che comprende anche i suoi assistenti e gestisce operativamente zone, lavori, controlli e rapporti con le ditte su tutti i lotti; il **RUP**, che inserisce e aggiorna le ditte e i contratti, decide sulle richieste relative ai lavori non previsti dal contratto e per il resto consulta in sola lettura tutte le informazioni e gli indicatori; l'**amministratore**, cioè il gruppo di tecnici informatici che gestisce l'applicazione (account, configurazione, importazione dei dati) e dispone di un accesso tecnico a tutto il sistema per manutenzione e assistenza.

L'unità di lavoro dell'applicazione è la **zona**: un'area (parco, viale alberato, piazza…) che appartiene a un solo lotto, contiene un insieme di elementi (alberi, fontane, aiuole, panchine, giochi) e a cui si collegano interventi, controlli e segnalazioni. Le zone vengono costruite inizialmente a partire dalle aree cartografate e dal censimento del verde della cartografia comunale e dai perimetri dei lotti, e vengono validate dal DEC.

Treento riunisce in un unico ambiente:

- una **mappa** di Trento in cui ogni zona è colorata in base al proprio stato (verde: in ordine; giallo: richiede attenzione; rosso: richiede lavori; grigio: dati insufficienti), con icone e motivi che non affidano l'informazione al solo colore, i confini dei lotti e l'evidenza delle emergenze sui singoli elementi;
- la sezione **Aree verdi**, con la scheda di ogni zona, i contratti attivi e le lavorazioni previste, i consigli del sistema e le decisioni del DEC (avviare, rimandare o dichiarare non necessario un intervento);
- l'**anagrafica delle ditte e dei contratti**, gestita dal RUP, con lotti, zone coperte, lavorazioni a corpo con le relative tempistiche e lavorazioni a misura;
- il **calendario della manutenzione**, generato dalle tempistiche dei contratti di ciascun lotto, con le lavorazioni a corpo e gli interventi programmati;
- la gestione degli **interventi**: per ogni lavoro il sistema individua il contratto e la ditta competenti; per le lavorazioni a misura il DEC prepara e invia alla ditta un **ordine di lavoro** tramite la posta elettronica istituzionale; per i lavori non previsti dal contratto il DEC inoltra al RUP una **richiesta di variante o di nuovo affidamento**;
- i **controlli sui lavori**, registrati ogni volta che vengono svolti, con esito positivo, positivo con riserva o negativo; un esito negativo comporta un **sollecito** alla ditta e, se il lavoro non viene eseguito, la registrazione della **penale**;
- lo **storico degli interventi e dei controlli**, con contratti, ditte, costi delle lavorazioni a misura, documenti e fotografie;
- le **segnalazioni** dei cittadini, acquisite periodicamente dal portale comunale esistente, associate automaticamente alle zone, raggruppate quando riguardano lo stesso problema e notificate subito quando sono emergenze;
- una **dashboard** con l'avanzamento dei lavori e gli indicatori su tempi di risposta, controlli, solleciti e penali per ditta e per lotto, spesa e stato delle zone;
- un sistema di **notifiche** con livelli di priorità distinti.

A queste funzioni si affianca un'**assistenza basata su intelligenza artificiale**, che analizza storico, controlli, segnalazioni, composizione delle zone, tempistiche contrattuali e andamento meteorologico per valutare lo stato delle zone, proporre quali lavori eseguire, entro quando e con quale priorità, indicando se si tratta di una lavorazione già prevista dal contratto (da controllare o sollecitare), di una lavorazione a misura (da ordinare) o di un lavoro non previsto (da sottoporre al RUP), e per supportare la compilazione degli ordini. Ogni proposta è accompagnata da una motivazione comprensibile. Il principio guida è che **il sistema propone e la persona decide**: nessun ordine viene inviato e nessun lavoro viene avviato senza la conferma esplicita del DEC, e sia le proposte sia le decisioni vengono registrate.

Treento e il software gestionale già in uso sono due sistemi separati: Treento non lo sostituisce e ne importa i dati solo quando sono utili alla gestione delle zone; un'integrazione diretta potrà essere valutata in futuro. Le ditte esterne non sono utenti del sistema: ricevono ordini e solleciti e rispondono tramite posta elettronica, e le loro risposte vengono collegate all'intervento corrispondente. I cittadini continuano a utilizzare il portale delle segnalazioni già esistente; Treento ne acquisisce soltanto il contenuto utile alla gestione del verde, senza i dati identificativi dei segnalanti.

## Vantaggi per il Comune

- **Visione d'insieme immediata**: la mappa e l'elenco delle zone, organizzati per lotto, permettono di individuare rapidamente le situazioni critiche e le emergenze, riducendo il tempo necessario per sapere dove intervenire.
- **Controllo dell'esecuzione dei contratti**: per ogni lotto e per ogni ditta il Comune vede quali lavorazioni previste sono state eseguite, controllate o sollecitate, con il numero di controlli negativi, solleciti e penali; i dati sono a disposizione del DEC e del RUP per la gestione e la rendicontazione dei contratti.
- **Passaggio dall'emergenza alla programmazione**: il calendario generato dalle tempistiche contrattuali, insieme alla regola per cui la programmazione prevale sulle singole segnalazioni, favorisce una manutenzione pianificata.
- **Tracciabilità e tutela nei confronti delle ditte**: ogni ordine, controllo, sollecito, penale e decisione del RUP è registrato con autore e data, e i controlli sono documentati con fotografie, a tutela dell'amministrazione in caso di contestazioni.
- **Ordini più rapidi e uniformi**: l'individuazione automatica di contratto e ditta, i modelli configurabili e la precompilazione assistita riducono il tempo di preparazione degli ordini e rendono omogenea la documentazione.
- **Stato reale delle aree**: un lavoro viene considerato concluso solo dopo un controllo con esito positivo, quindi la mappa rappresenta la situazione effettiva e non quella dichiarata dalla ditta.
- **Coerenza con le procedure del Codice dei contratti pubblici**: il sistema distingue i lavori previsti dal contratto, che il DEC dispone direttamente, da quelli non previsti, che vengono sottoposti al RUP, senza sostituirsi alle procedure di affidamento.
- **Nessun nuovo strumento imposto ai fornitori**: le ditte continuano a usare la posta elettronica, mentre la corrispondenza resta collegata ai lavori.
- **Adattabilità ai contratti**: lotti, contratti, tempistiche, soglie e modelli di ordine sono configurabili e possono essere aggiornati a ogni nuova gara senza modificare il software.

## Vantaggi per gli utenti (personale comunale)

- **Un unico punto di accesso** alle informazioni su zone, elementi, contratti, interventi, controlli, segnalazioni e corrispondenza, senza dover consultare strumenti e archivi diversi.
- **Supporto alle decisioni**: i consigli del sistema indicano cosa fare, entro quando, perché e con quale strumento contrattuale, lasciando al DEC la decisione finale.
- **Meno lavoro ripetitivo**: individuazione automatica di contratto e ditta, precompilazione di ordini e solleciti, raggruppamento delle segnalazioni duplicate e calcolo automatico dello stato delle zone.
- **Controlli più semplici da documentare**: per ogni controllo bastano esito, note e fotografie; il sistema aggiorna di conseguenza lavori, zone e indicatori e propone il sollecito quando serve.
- **Avvisi mirati**: notifiche con livelli di importanza distinti su scadenze delle lavorazioni, ritardi, emergenze, risposte delle ditte, lavori da controllare e decisioni del RUP.
- **Interfaccia pensata per personale non tecnico**, accessibile anche a chi distingue con difficoltà i colori.

## Limiti dell'applicazione

- **Segnalazioni non in tempo reale**: le segnalazioni vengono acquisite dal portale comunale ogni 2 giorni; le segnalazioni pervenute tra un'acquisizione e la successiva non sono visibili subito in Treento.
- **Convivenza con il software gestionale**: il DEC utilizza già un gestionale interno anche per comunicare con le ditte. Treento è un sistema separato, che ne importa i dati esportati senza collegarsi in tempo reale, quindi una parte delle informazioni può trovarsi in due strumenti finché non verrà valutata un'integrazione diretta.
- **Storico disponibile solo in parte**: lo storico di controlli e interventi esiste solo per alcuni elementi (giochi, alberi); per le altre zone lo stato potrà risultare inizialmente grigio e l'accuratezza dei consigli crescerà man mano che si accumulano i dati.
- **Ditte non integrate direttamente**: lo scambio con le ditte avviene via posta elettronica, quindi l'avanzamento dei lavori dipende dalle comunicazioni delle ditte e dai controlli registrati dal personale.
- **Procedure di affidamento fuori dal sistema**: varianti e nuovi affidamenti seguono le procedure del Codice dei contratti pubblici, che Treento non gestisce; il sistema ne registra soltanto la richiesta, la decisione del RUP e il contratto risultante. Allo stesso modo, l'importo delle penali non è calcolato dal sistema.
- **Inserimento manuale di contratti e ditte**: i dati di gara e contrattuali vengono inseriti manualmente dal RUP a ogni nuova gara, a partire dalla documentazione del Comune; l'acquisizione automatica dei dati dal documento del contratto è lasciata agli sviluppi futuri.
- **Affidabilità dei consigli dell'IA**: i suggerimenti possono essere imprecisi, soprattutto nella fase iniziale; è necessario un periodo di affiancamento per calibrare soglie e pesi prima di farvi affidamento.
- **Dipendenza da servizi esterni**: le funzioni di valutazione dipendono dalla disponibilità dei dati meteorologici e cartografici forniti da sistemi esterni.
- **Nessun uso da dispositivi mobili**: i controlli sul campo vengono registrati dalla postazione d'ufficio; un'applicazione per tablet e smartphone è lasciata agli sviluppi futuri.
- **Utenti limitati al personale d'ufficio**: ditte, operai giardinieri e cittadini non hanno accesso diretto al sistema; l'apertura a questi utenti è lasciata a sviluppi futuri.
- **Valori assunti dal team**: alcune soglie dei requisiti non funzionali (prestazioni, disponibilità, sicurezza, formazione) non sono state indicate dal Comune e sono state assunte dal team con la relativa motivazione (sezione 3); potranno essere riviste dopo la baseline.
- **Costi iniziali**: configurazione, inserimento di contratti e ditte, importazione dei dati, costruzione e validazione delle zone e formazione del personale richiedono un investimento iniziale.