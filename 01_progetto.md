# 1. Il progetto Treento

[SLIDES PITCH – da inserire: slide fornite dal team]

## Il problema

Il patrimonio verde del Comune di Trento comprende elementi molto diversi tra loro: parchi e giardini, aiuole, alberate stradali, piazze alberate, fontane, aree giochi e arredi. Tutti richiedono una manutenzione continua: sfalci, potature, trattamenti fitosanitari, sostituzione di piante, riparazioni e, per le fontane, lo spegnimento invernale e la riattivazione primaverile, un tema particolarmente sentito in un territorio esposto al rischio di gelo.

Attualmente le informazioni necessarie per gestire questo patrimonio sono distribuite in luoghi diversi: archivi dei lavori già svolti, comunicazioni via posta elettronica con le ditte esterne, segnalazioni dei cittadini raccolte sul portale comunale, scadenze legate alle stagioni. Il personale comunale non dispone di un quadro complessivo e aggiornato di quali aree siano in ordine, quali richiedano attenzione e quali necessitino di interventi urgenti. La preparazione delle richieste di intervento alle ditte avviene in modo manuale e non uniforme, la corrispondenza non è collegata ai lavori a cui si riferisce, e la verifica di quanto eseguito non è sempre documentata. Ne deriva una gestione orientata all'emergenza più che alla programmazione, con difficoltà nel garantire la tracciabilità di decisioni e spese e nel fornire alla dirigenza dati affidabili per il controllo e la rendicontazione.

## La soluzione proposta

Il progetto ha come obiettivo la realizzazione di Treento, un'applicazione web per la gestione del verde pubblico del Comune di Trento, accessibile via browser e destinata esclusivamente al personale comunale, con tre ruoli: il **responsabile**, che gestisce operativamente le aree verdi e i lavori; il **dirigente**, che supervisiona l'attività, consulta indicatori e costi e approva gli interventi che superano determinate soglie di spesa; e l'**amministratore**, che gestisce gli account del personale e le configurazioni del sistema.

L'unità di lavoro dell'applicazione è la **zona**: un'area (parco, viale alberato, piazza…) che contiene un insieme di elementi (alberi, fontane, aiuole, panchine, giochi) e a cui si collegano interventi e segnalazioni. Le zone vengono costruite inizialmente a partire dai dati disponibili (storico dei lavori, eventuale censimento del verde, cartografia) e validate dal responsabile.

Treento riunisce in un unico ambiente:

- una **mappa** di Trento in cui ogni zona è colorata in base al proprio stato (verde: in ordine; giallo: richiede attenzione; rosso: richiede lavori; grigio: dati insufficienti), con icone e motivi che non affidano l'informazione al solo colore;
- la sezione **Aree verdi**, con la scheda di ogni zona, i consigli del sistema e i comandi con cui il responsabile decide se avviare, rimandare o dichiarare non necessario un intervento;
- lo **storico degli interventi**, con costi, ditte, documenti e fotografie;
- le **segnalazioni** dei cittadini, acquisite periodicamente dal portale comunale esistente, associate automaticamente alle zone e raggruppate quando riguardano lo stesso problema;
- la gestione dell'**avvio dei lavori**, con richieste alle ditte precompilate secondo modelli configurabili e inviate tramite la posta elettronica istituzionale, e la **verifica finale** dei lavori conclusi;
- una **dashboard lavori** con l'avanzamento degli interventi e gli indicatori di sintesi;
- un **calendario della manutenzione** con lavori programmati e attività stagionali ricorrenti;
- un sistema di **notifiche** con livelli di priorità distinti.

A queste funzioni si affianca un'**assistenza basata su intelligenza artificiale**, che analizza storico, segnalazioni, composizione delle zone e andamento meteorologico per valutare lo stato delle zone, proporre quali lavori eseguire, entro quando e con quale priorità, e supportare la compilazione delle richieste. Ogni proposta è accompagnata da una motivazione comprensibile. Il principio guida è che **il sistema propone e la persona decide**: nessuna richiesta viene inviata e nessuna spesa viene avviata senza la conferma esplicita di un operatore, e sia le proposte sia le decisioni vengono registrate.

Le ditte esterne non sono utenti del sistema: continuano a ricevere le richieste e a rispondere tramite posta elettronica, e le loro risposte vengono collegate all'intervento corrispondente. I cittadini continuano a utilizzare il portale delle segnalazioni già esistente.

## Vantaggi per il Comune

- **Visione d'insieme immediata**: la mappa e l'elenco delle zone permettono di individuare rapidamente le situazioni critiche, riducendo il tempo necessario per sapere dove intervenire.
- **Passaggio dall'emergenza alla programmazione**: il calendario delle attività ricorrenti e stagionali, insieme alla regola per cui la programmazione prevale sulle singole segnalazioni, favorisce una manutenzione pianificata.
- **Tracciabilità di decisioni e spese**: ogni intervento, decisione, richiesta e verifica è registrato con autore e data, a tutela dell'amministrazione anche in caso di contestazioni sui pagamenti.
- **Richieste più rapide e uniformi**: i modelli configurabili e la precompilazione assistita riducono il tempo di preparazione delle richieste e rendono omogenea la documentazione verso le ditte.
- **Dati affidabili per la dirigenza**: indicatori su tempi di risposta, spesa per periodo, ditta e tipologia, e quota di lavori programmati rispetto a quelli urgenti supportano il controllo e la rendicontazione.
- **Stato reale delle aree**: la verifica finale dei lavori garantisce che la mappa rappresenti la situazione effettiva e non quella dichiarata dalla ditta.
- **Nessun nuovo strumento imposto ai fornitori**: le ditte continuano a usare la posta elettronica, mentre la corrispondenza resta collegata ai lavori.
- **Adattabilità alle regole del Comune**: soglie, pesi, frequenze di manutenzione e modelli di richiesta sono configurabili dal personale.

## Vantaggi per gli utenti (personale comunale)

- **Un unico punto di accesso** alle informazioni su zone, elementi, interventi, segnalazioni e corrispondenza, senza dover consultare archivi e caselle di posta diversi.
- **Supporto alle decisioni**: i consigli del sistema indicano cosa fare, entro quando e perché, lasciando al responsabile la decisione finale.
- **Meno lavoro ripetitivo**: precompilazione delle richieste, raggruppamento delle segnalazioni duplicate e calcolo automatico dello stato delle zone.
- **Avvisi mirati**: notifiche con livelli di importanza distinti su scadenze, ritardi, segnalazioni urgenti, risposte delle ditte e approvazioni in attesa.
- **Interfaccia pensata per personale non tecnico**, accessibile anche a chi distingue con difficoltà i colori.

## Limiti dell'applicazione

- **Dipendenza dalla qualità dei dati iniziali**: se non esiste un censimento strutturato degli elementi, le zone nascono con una composizione sintetica e l'accuratezza dello stato e dei consigli cresce solo man mano che i dati vengono arricchiti; l'importazione dello storico richiede operazioni di pulizia e normalizzazione.
- **Segnalazioni non in tempo reale**: l'acquisizione dal portale esistente avviene a intervalli regolari (non oltre una settimana); le modalità tecniche di integrazione con il portale sono ancora da concordare con il Comune.
- **Ditte non integrate direttamente**: lo scambio con le ditte avviene via posta elettronica, quindi l'avanzamento dei lavori dipende dalle comunicazioni che le ditte inviano e dal loro corretto collegamento all'intervento.
- **Affidabilità dei consigli dell'IA**: i suggerimenti possono essere imprecisi, soprattutto nella fase iniziale; è necessario un periodo di affiancamento per calibrare soglie e pesi prima di farvi affidamento.
- **Dipendenza da servizi esterni**: le funzioni di valutazione dipendono dalla disponibilità dei dati meteorologici e cartografici forniti da sistemi esterni.
- **Nessuna applicazione mobile dedicata**: le verifiche sul campo non dispongono, in questa versione, di uno strumento specifico per dispositivi mobili.
- **Utenti limitati al personale comunale**: ditte e cittadini non hanno accesso diretto al sistema; l'apertura a questi utenti è lasciata a sviluppi futuri.
- **Costi iniziali**: configurazione, importazione dei dati storici, costruzione e validazione delle zone e formazione del personale richiedono un investimento iniziale.
