# 5. User Story

Ogni User Story utilizza un identificatore stabile US-XX e ogni relativo criterio di accettazione è identificato come AC-USXX-YY (ad esempio US-02 → AC-US02-01, AC-US02-02, …). Gli stessi identificatori vengono mantenuti nella sezione di traceability (sezione 7) e negli artefatti dei deliverable successivi. Le User Story sono state definite in modo da rappresentare gli obiettivi degli utenti e coprire tutti i requisiti funzionali, senza imporre un numero minimo artificiale.

**Convenzioni adottate**

- **Formato.** Ogni User Story ha un titolo ed è scritta nella forma «Come ‹ruolo›, voglio ‹obiettivo›, in modo da ‹beneficio›» (chi, che cosa vuole, perché). È accompagnata da: collegamenti ai requisiti e agli Use Case, Epic di appartenenza, attore, Use Case di riferimento, descrizione, criteri di accettazione, flusso principale, stima in Story Points, valore per l'utente con motivazione, note e aspetti da chiarire.
- **Dai requisiti alle User Story.** Per ogni requisito funzionale una tabella «Dagli Use Case alle User Story» riporta gli Use Case della sezione 4, l'obiettivo dell'utente e le User Story che ne derivano. La corrispondenza non è 1:1: uno Use Case può originare più User Story (quando contiene obiettivi distinti o sarebbe troppo grande) e una User Story può raccogliere più Use Case (ad esempio uno Use Case generale e una sua specializzazione).
- **Criteri INVEST.** Ogni User Story è indipendente (può essere sviluppata senza attendere le altre, salvo i prerequisiti indicati), negoziabile, porta valore a un utente, è stimabile, è piccola e verificabile tramite i criteri di accettazione. Le storie che riunivano due obiettivi distinti («cosa & cosa») e quelle troppo grandi sono state divise in storie più piccole con un valore autonomo.
- **Criteri di accettazione.** Definiscono *che cosa* deve essere vero perché la User Story sia considerata completata, compresi i casi di errore. Non sono casi di test (non usano la forma «dato… quando… allora») e non descrivono elementi dell'interfaccia: i test che li verificano saranno definiti nei deliverable successivi.
- **Flusso principale.** Riassume in pochi passi lo scenario tipico dal punto di vista dell'utente; flussi alternativi ed eccezioni sono descritti negli Use Case di riferimento.
- **Story Points (SP).** Misura relativa di quantità di lavoro, complessità e incertezza, sulla scala di Fibonacci 1, 2, 3, 5, 8, 13. La storia di riferimento è **US-01 – Accedere a Treento = 3 SP**. Le storie più complesse o incerte sono stimate 8 SP; nessuna supera gli 8 SP: una storia più grande viene divisa (ad esempio l'acquisizione delle fonti per la costruzione delle zone, divisa in tre storie). Le stime sono indicative: sono una proposta del team e verranno discusse in una sessione di Planning Poker.
- **Valore.** Importanza per gli utenti e per il Comune, su cinque livelli: ★☆☆☆☆ Molto basso · ★★☆☆☆ Basso · ★★★☆☆ Medio · ★★★★☆ Alto · ★★★★★ Molto alto.
- **Ruoli.** «DEC» indica il direttore dell'esecuzione del contratto (compresi gli assistenti, che hanno gli stessi permessi), «RUP» il responsabile unico del progetto, «amministratore» il gruppo di tecnici informatici che gestisce l'applicazione. Nelle funzioni svolte automaticamente dal sistema (ad esempio il calcolo dello stato o l'acquisizione delle segnalazioni) l'attore è il ruolo che ne beneficia.
- **Aspetti da chiarire.** I comportamenti non ancora definiti nei requisiti sono registrati come GAP-XX nelle note delle User Story e riepilogati alla fine della sezione, con il loro stato (aperto o risolto).

**Epic**

Le User Story sono raggruppate in nove Epic, che corrispondono alle aree funzionali dei requisiti (sezione 2).

| Epic | Requisiti | User Story | Numero | Story Points |
|---|---|---|---|---|
| A – Accesso e gestione del personale | RF-01…RF-03 | US-01…US-09 | 9 | 24 SP |
| B – Zone ed elementi | RF-04…RF-06 | US-10…US-27 | 18 | 70 SP |
| C – Mappa e aree verdi | RF-07…RF-08 | US-28…US-33 | 6 | 20 SP |
| D – Stato delle zone e assistenza intelligente | RF-09…RF-11 | US-34…US-47 | 14 | 41 SP |
| E – Storico degli interventi | RF-12…RF-13 | US-48…US-54 | 7 | 25 SP |
| F – Segnalazioni | RF-14…RF-15 | US-55…US-66 | 12 | 36 SP |
| G – Interventi, contratti e rapporti con le ditte | RF-16…RF-20 | US-67…US-89 | 23 | 69 SP |
| H – Controllo e pianificazione | RF-21…RF-23 | US-90…US-102 | 13 | 44 SP |
| I – Configurazione, contratti e tracciabilità | RF-24…RF-26 | US-103…US-119 | 17 | 48 SP |
| | | **Totale** | **119** | **377 SP** |

---

# Epic A – Accesso e gestione del personale

Requisiti RF-01…RF-03 · User Story US-01…US-09 · 24 SP

## RF-01 – Accesso al sistema

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-01 – Effettuare il login | Accedere alle funzionalità del proprio ruolo | US-01 – Accedere a Treento |
| UC-02 – Cambiare la password temporanea | Impostare una password personale al primo accesso | US-02 – Impostare la password personale al primo accesso |
| UC-03 – Recuperare la password | Ripristinare l'accesso dopo aver dimenticato la password | US-03 – Recuperare la password dimenticata |
| UC-04 – Effettuare il logout | Chiudere la sessione di lavoro | US-04 – Chiudere la sessione di lavoro |

### US-01 – Accedere a Treento
**Collegamenti:** RF-01, RF-02; UC-01  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Personale comunale (DEC, RUP, amministratore)  
**Use Case di riferimento:** UC-01 – Effettuare il login

> Come **membro del personale comunale**, voglio **accedere a Treento con il mio nome utente e la mia password**, in modo da **utilizzare le funzionalità previste per il mio ruolo**.

**Descrizione.** Questa User Story riguarda l'accesso al sistema con le credenziali registrate. Il sistema verifica le credenziali e lo stato dell'account, riconosce il ruolo dell'utente e avvia la sessione. I tentativi falliti sono gestiti in modo sicuro, senza rivelare quale dato è errato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US01-01 | Il sistema consente l'accesso con nome utente e password a chi possiede un account attivo. |
| AC-US01-02 | Dopo l'accesso il sistema riconosce il ruolo dell'utente (DEC, RUP o amministratore) e avvia la sessione con le funzionalità di quel ruolo (US-05). |
| AC-US01-03 | Se nome utente o password non sono corretti, il sistema nega l'accesso con un messaggio generico, che non indica quale dei due dati è errato. |
| AC-US01-04 | Dopo 5 tentativi consecutivi falliti il sistema blocca l'account per 30 minuti e ne informa l'utente; trascorsi i 30 minuti l'account torna utilizzabile automaticamente (RNF-07). |
| AC-US01-05 | Se l'account è disattivato, il sistema nega l'accesso e invita l'utente a rivolgersi all'amministratore. |
| AC-US01-06 | Ogni accesso riuscito e ogni tentativo fallito è registrato nel registro delle azioni (RF-26). |

**Flusso principale**
1. L'utente apre Treento dal browser.
2. L'utente inserisce nome utente e password.
3. Il sistema verifica le credenziali e lo stato dell'account.
4. Il sistema riconosce il ruolo e avvia la sessione.

**Stima:** 3 SP (storia di riferimento) · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** senza l'accesso nessun'altra funzionalità è utilizzabile; protegge dati amministrativi e contrattuali.

**Note e aspetti da chiarire**
- Durata del blocco decisa dal team: 30 minuti, con sblocco automatico; l'amministratore può sbloccare l'account prima (US-09). Decisione riportata in RNF-07 (GAP-02).

---

### US-02 – Impostare la password personale al primo accesso
**Collegamenti:** RF-01, RF-03; UC-02  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Personale comunale  
**Use Case di riferimento:** UC-02 – Cambiare la password temporanea

> Come **nuovo membro del personale comunale**, voglio **sostituire la password temporanea ricevuta con una password personale al primo accesso**, in modo da **essere l'unico a conoscere le credenziali del mio account**.

**Descrizione.** All'attivazione dell'account l'utente riceve una password temporanea, valida 72 ore. Al primo accesso il sistema richiede obbligatoriamente di sostituirla con una password personale conforme ai requisiti di sicurezza; solo dopo rende disponibili le funzionalità.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US02-01 | Al primo accesso con la password temporanea il sistema richiede una nuova password prima di rendere disponibili le funzionalità. |
| AC-US02-02 | Il sistema accetta la nuova password solo se ha almeno 10 caratteri (RNF-07), è confermata correttamente ed è diversa da quella temporanea; altrimenti indica il motivo. |
| AC-US02-03 | Dopo il cambio la password temporanea non è più valida e l'accesso prosegue normalmente. |
| AC-US02-04 | Se l'utente interrompe l'operazione, l'accesso non viene completato e al login successivo il sistema richiede di nuovo il cambio. |
| AC-US02-05 | La password temporanea è valida 72 ore dall'invio; se è scaduta, il sistema non consente l'accesso e invita a chiedere all'amministratore un nuovo invio (US-08). |

**Flusso principale**
1. L'utente accede con la password temporanea.
2. Il sistema richiede la nuova password e ne indica i requisiti.
3. L'utente inserisce e conferma la nuova password.
4. Il sistema la verifica, la salva e invalida quella temporanea.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** la password temporanea viaggia per email; sostituirla subito è necessario per la sicurezza degli account.

**Note e aspetti da chiarire**
- Durata della password temporanea decisa dal team: 72 ore, perché il nuovo dipendente potrebbe non leggere subito l'email (GAP-03).

---

### US-03 – Recuperare la password dimenticata
**Collegamenti:** RF-01; UC-03  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Personale comunale  
**Use Case di riferimento:** UC-03 – Recuperare la password

> Come **membro del personale comunale**, voglio **ripristinare la password dimenticata tramite il mio indirizzo email istituzionale**, in modo da **tornare a lavorare senza attendere l'intervento dell'amministratore**.

**Descrizione.** L'utente che ha dimenticato la password indica il proprio indirizzo email e riceve un collegamento di ripristino valido 10 minuti, con cui definisce una nuova password. Per sicurezza il sistema non rivela se l'indirizzo è registrato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US03-01 | L'utente non autenticato può richiedere il ripristino della password indicando il proprio indirizzo email. |
| AC-US03-02 | Se l'indirizzo corrisponde a un account attivo, il sistema invia tramite la posta elettronica istituzionale un collegamento di ripristino valido 10 minuti. |
| AC-US03-03 | Il sistema mostra lo stesso messaggio di conferma sia quando l'indirizzo è registrato sia quando non lo è. |
| AC-US03-04 | Il collegamento consente di definire una nuova password conforme ai requisiti (RNF-07) e, una volta usato o scaduto, non è più valido; in tal caso il sistema propone di ripetere la richiesta. |
| AC-US03-05 | Se l'invio dell'email non riesce, il sistema mostra un messaggio di errore e invita a riprovare più tardi. |

**Flusso principale**
1. L'utente dichiara di aver dimenticato la password e indica l'email.
2. Il sistema invia il collegamento di ripristino e conferma l'invio.
3. L'utente apre il collegamento e definisce la nuova password.
4. Il sistema salva la password e invalida il collegamento.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita blocchi del lavoro e richieste all'amministratore; in alternativa l'amministratore può comunque reimpostare la password (US-08).

**Note e aspetti da chiarire**
- Durata del collegamento decisa dal team: 10 minuti, perché chi richiede il ripristino lo usa subito (GAP-03).

---

### US-04 – Chiudere la sessione di lavoro
**Collegamenti:** RF-01; UC-04  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Personale comunale  
**Use Case di riferimento:** UC-04 – Effettuare il logout

> Come **membro del personale comunale**, voglio **chiudere la mia sessione quando smetto di lavorare**, in modo che **nessun altro possa usare il mio account dalla postazione**.

**Descrizione.** L'utente può uscire da Treento in qualsiasi momento; se ha modifiche non salvate il sistema chiede conferma. Per lo stesso scopo il sistema chiude automaticamente la sessione dopo un periodo di inattività.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US04-01 | L'utente autenticato può chiudere la sessione in qualsiasi momento; per usare di nuovo il sistema è necessario un nuovo accesso. |
| AC-US04-02 | Se ci sono modifiche non salvate, il sistema chiede conferma prima di chiudere la sessione; se l'utente annulla, la sessione resta aperta. |
| AC-US04-03 | Dopo 30 minuti di inattività il sistema chiude automaticamente la sessione e alla successiva azione informa l'utente che deve accedere di nuovo (RNF-07). |

**Flusso principale**
1. L'utente richiede di uscire.
2. Il sistema chiede conferma se ci sono modifiche non salvate.
3. L'utente conferma.
4. Il sistema chiude la sessione.

**Stima:** 1 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** le postazioni d'ufficio possono essere condivise; la chiusura della sessione protegge gli account e le operazioni registrate a nome dell'utente.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-02 – Funzionalità disponibili per ruolo

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-05 – Visualizzare le funzionalità del proprio ruolo | Avere a disposizione le funzioni previste per il ruolo | US-05 – Utilizzare solo le funzionalità del proprio ruolo |

### US-05 – Utilizzare solo le funzionalità del proprio ruolo
**Collegamenti:** RF-02, RF-26; UC-05  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Personale comunale (DEC, RUP, amministratore)  
**Use Case di riferimento:** UC-05 – Visualizzare le funzionalità del proprio ruolo

> Come **membro del personale comunale**, voglio **avere a disposizione soltanto le funzionalità previste per il mio ruolo**, in modo da **lavorare sulle informazioni di mia competenza senza rischiare di compiere operazioni che non mi spettano**.

**Descrizione.** Dopo l'accesso il sistema rende disponibili a ciascun ruolo le sole funzionalità consentite. Il DEC gestisce l'attività operativa su tutti i lotti. Il RUP consulta tutto in sola lettura, decide sulle richieste di lavori non previsti e gestisce ditte e contratti. L'amministratore gestisce account, configurazione e importazione dei dati, con un accesso tecnico sempre registrato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US05-01 | Il DEC può consultare e gestire zone, elementi, segnalazioni, interventi, ordini, comunicazioni con le ditte, controlli, solleciti, penali e calendario, su tutte le zone e tutti i contratti, indipendentemente dal lotto. |
| AC-US05-02 | Il RUP può consultare tutte le informazioni gestite dal DEC, ma non può creare, modificare, inviare o annullare interventi, zone o altre informazioni operative. |
| AC-US05-03 | Il RUP può decidere sulle richieste di variante o di nuovo affidamento e gestire l'anagrafica di ditte e contratti, unica informazione che può modificare. |
| AC-US05-04 | L'amministratore può gestire gli account, la configurazione e l'importazione dei dati e dispone di un accesso tecnico a tutte le funzionalità; ogni sua operazione è registrata. |
| AC-US05-05 | Se un utente tenta di raggiungere direttamente una funzionalità non prevista per il suo ruolo, il sistema nega l'accesso, lo informa e registra il tentativo. |
| AC-US05-06 | Dopo l'accesso il sistema presenta il punto di partenza del ruolo: la mappa delle zone per DEC e RUP, le funzioni di amministrazione per l'amministratore. |

**Flusso principale**
1. L'utente completa l'accesso (US-01).
2. Il sistema determina i permessi del ruolo.
3. Il sistema rende disponibili le sole funzionalità consentite e presenta il punto di partenza del ruolo.
4. L'utente sceglie la funzionalità da utilizzare.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** garantisce la separazione delle responsabilità tra DEC e RUP prevista dal Codice dei contratti pubblici e impedisce operazioni non autorizzate.

**Note e aspetti da chiarire**
- La messa in evidenza delle notifiche ad alta priorità all'apertura (UC-05 A2) è trattata in US-101 (RF-23).

---

## RF-03 – Gestione degli account del personale

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-06 – Consultare gli account del personale | Avere l'elenco degli utenti con ruolo e stato | US-06 – Consultare gli account del personale |
| UC-07 – Creare un account | Abilitare un nuovo utente con un ruolo | US-07 – Creare l'account di un membro del personale |
| UC-08 – Modificare un account | Aggiornare i dati di un utente (il ruolo non è modificabile) | US-08 – Modificare i dati di un account |
| UC-09 – Disattivare o riattivare un account | Togliere, restituire o sbloccare l'accesso mantenendo lo storico | US-09 – Disattivare o riattivare un account |

### US-06 – Consultare gli account del personale
**Collegamenti:** RF-03; UC-06  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-06 – Consultare gli account del personale

> Come **amministratore**, voglio **consultare l'elenco degli account del personale con il loro ruolo e stato**, in modo da **sapere chi può accedere a Treento e con quali permessi**.

**Descrizione.** L'amministratore consulta tutti gli account con ruolo, stato e ultimo accesso, li filtra o li cerca, e seleziona un account per vederne il dettaglio e le operazioni disponibili.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US06-01 | Il sistema mostra l'elenco degli account con nome, cognome, email, ruolo, stato (attivo, disattivato, bloccato) e data dell'ultimo accesso. |
| AC-US06-02 | L'amministratore può filtrare gli account per ruolo e per stato e cercarli per nome o email. |
| AC-US06-03 | Se nessun account soddisfa i criteri, il sistema mostra un messaggio informativo. |
| AC-US06-04 | Selezionando un account, il sistema ne mostra il dettaglio con le operazioni disponibili. |

**Flusso principale**
1. L'amministratore accede all'elenco degli account.
2. Il sistema mostra gli account con ruolo e stato.
3. L'amministratore filtra o cerca e seleziona un account.
4. Il sistema mostra il dettaglio dell'account.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** è il punto di partenza per la gestione degli account e consente di verificare rapidamente gli accessi esistenti.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-07 – Creare l'account di un membro del personale
**Collegamenti:** RF-03, RF-01, RF-26; UC-07  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-07 – Creare un account

> Come **amministratore**, voglio **creare l'account di un nuovo membro del personale assegnandogli un ruolo**, in modo che **possa iniziare a usare Treento con i permessi corretti**.

**Descrizione.** L'amministratore inserisce i dati della persona e il ruolo. Il sistema verifica che l'email non sia già usata da un account attivo, crea l'account e invia all'indirizzo indicato una password temporanea. Il ruolo assegnato alla creazione non può più essere modificato (US-08).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US07-01 | Il sistema richiede nome, cognome, indirizzo email istituzionale e ruolo (DEC, RUP o amministratore) e non crea l'account se uno di questi dati manca o non è valido, indicando quale. |
| AC-US07-02 | Il sistema impedisce la creazione di un account con un indirizzo email già associato a un altro account attivo; l'email di un account disattivato può essere usata per un nuovo account. |
| AC-US07-03 | Alla creazione il sistema invia all'indirizzo indicato una password temporanea, valida 72 ore, tramite la posta elettronica istituzionale. |
| AC-US07-04 | Se l'invio della password non riesce, l'account viene comunque creato, il sistema lo segnala e consente di ripetere l'invio. |
| AC-US07-05 | La creazione dell'account è registrata nel registro delle azioni. |

**Flusso principale**
1. L'amministratore richiede la creazione di un account.
2. L'amministratore inserisce nome, cognome, email e ruolo.
3. Il sistema verifica i dati e l'unicità dell'email.
4. Il sistema crea l'account, invia la password temporanea e conferma.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** senza account il personale non può usare il sistema; l'assegnazione del ruolo determina permessi e responsabilità.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-08 – Modificare i dati di un account
**Collegamenti:** RF-03, RF-26; UC-08  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-08 – Modificare un account

> Come **amministratore**, voglio **aggiornare nome, cognome ed email di un account**, in modo da **mantenere corretti i dati del personale usati per l'accesso e le comunicazioni**.

**Descrizione.** L'amministratore corregge i dati anagrafici o l'email di un account e, se necessario, reimposta la password inviando una nuova password temporanea. Il ruolo non è modificabile: per assegnare a una persona un ruolo diverso, l'amministratore disattiva il suo account (US-09) e ne crea uno nuovo con il nuovo ruolo (US-07), anche con la stessa email.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US08-01 | L'amministratore può modificare nome, cognome ed email di un account; il sistema verifica i dati e che l'email non sia associata a un altro account attivo. |
| AC-US08-02 | Il ruolo di un account non è modificabile; per un cambio di ruolo il sistema indica di disattivare l'account e crearne uno nuovo con il ruolo richiesto. |
| AC-US08-03 | L'amministratore può reimpostare la password di un account: il sistema invia una nuova password temporanea, valida 72 ore, e invalida quella precedente. |
| AC-US08-04 | Ogni modifica è registrata con i valori precedenti; in caso di errore di salvataggio i dati restano invariati. |

**Flusso principale**
1. L'amministratore seleziona un account e ne richiede la modifica.
2. L'amministratore aggiorna nome, cognome o email.
3. Il sistema verifica i dati e l'unicità dell'email tra gli account attivi.
4. Il sistema salva le modifiche, le registra e conferma.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** l'email è usata per password e notifiche e deve restare corretta; i cambi sono poco frequenti.

**Note e aspetti da chiarire**
- Decisione del team: il ruolo non è modificabile, così nel registro delle azioni ogni account agisce sempre con lo stesso ruolo e le responsabilità di DEC, RUP e amministratore restano distinte. L'email deve essere unica solo tra gli account attivi. Decisione riportata in RF-03, UC-07, UC-08 e UC-09 (CLAR-11).

---

### US-09 – Disattivare o riattivare un account
**Collegamenti:** RF-03, RF-26; UC-09  
**Epic:** A – Accesso e gestione del personale  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-09 – Disattivare o riattivare un account

> Come **amministratore**, voglio **disattivare l'account di chi non deve più accedere a Treento e poterlo riattivare in seguito**, in modo da **controllare gli accessi senza perdere la storia delle azioni svolte**.

**Descrizione.** L'amministratore disattiva un account indicando la motivazione: l'utente non può più accedere, ma le azioni che ha registrato restano consultabili. Un account disattivato può essere riattivato con una nuova password temporanea; un account bloccato per troppi tentativi falliti torna utilizzabile da solo dopo 30 minuti, ma l'amministratore può sbloccarlo prima.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US09-01 | Il sistema richiede conferma e motivazione prima di disattivare un account. |
| AC-US09-02 | Un account disattivato non consente l'accesso e le sue sessioni aperte vengono chiuse. |
| AC-US09-03 | Le azioni registrate in precedenza dall'account disattivato restano consultabili. |
| AC-US09-04 | Se l'utente è DEC di riferimento di contratti attivi o ha disposto interventi non conclusi, il sistema lo segnala prima della disattivazione. |
| AC-US09-05 | La riattivazione di un account disattivato genera una nuova password temporanea, valida 72 ore, inviata all'utente; la riattivazione non è possibile se l'email dell'account è nel frattempo associata a un altro account attivo. |
| AC-US09-06 | L'amministratore può sbloccare un account bloccato per troppi tentativi falliti prima che siano trascorsi i 30 minuti. |
| AC-US09-07 | Il sistema impedisce la disattivazione dell'unico amministratore attivo. |
| AC-US09-08 | Disattivazione, riattivazione e sblocco sono registrati nel registro delle azioni. |

**Flusso principale**
1. L'amministratore seleziona un account e ne richiede la disattivazione.
2. Il sistema chiede conferma e motivazione e segnala eventuali contratti o interventi collegati.
3. L'amministratore conferma.
4. Il sistema disattiva l'account, chiude le sessioni e registra l'operazione.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** chi lascia l'ufficio non deve più accedere, ma ordini, controlli e penali che ha registrato devono restare documentati.

**Note e aspetti da chiarire**
- L'aggiornamento del DEC di riferimento dei contratti è svolto dal RUP (US-114, RF-25).

---

# Epic B – Zone ed elementi

Requisiti RF-04…RF-06 · User Story US-10…US-27 · 70 SP

## RF-04 – Costruzione iniziale delle zone

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-10 – Caricare le fonti dei dati iniziali | Rendere disponibili censimento, aree cartografate, perimetri dei lotti e dati del gestionale | US-10 – Acquisire le aree cartografate e il censimento del verde<br>US-11 – Rendere disponibili i perimetri dei lotti<br>US-12 – Caricare gli elementi esportati dal gestionale |
| UC-11 – Generare la proposta di suddivisione in zone | Ottenere zone candidate con perimetro, nome e lotto | US-13 – Ottenere una proposta di zone dalle aree cartografate<br>US-14 – Raggruppare in zone gli elementi esterni alle aree cartografate |
| UC-12 – Consultare le zone proposte | Esaminare la bozza di suddivisione | US-15 – Esaminare le zone proposte |

### US-10 – Acquisire le aree cartografate e il censimento del verde
**Collegamenti:** RF-04; UC-10  
**Epic:** B – Zone ed elementi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-10 – Caricare le fonti dei dati iniziali

> Come **amministratore**, voglio **acquisire dal servizio cartografico del Comune le aree verdi cartografate, il censimento degli elementi del verde e le basi cartografiche aperte**, in modo che **il sistema disponga dei dati geografici necessari per proporre le zone**.

**Descrizione.** Il sistema acquisisce dal servizio cartografico comunale le aree verdi cartografate, gli elementi del censimento con categoria, specie e posizione, e le basi cartografiche aperte (strade, piazze, toponimi), usate per dare un nome alle zone e raggruppare gli elementi. I perimetri dei lotti sono trattati in US-11 e i dati del gestionale in US-12.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US10-01 | Il sistema acquisisce dal servizio cartografico le aree verdi cartografate con il loro perimetro. |
| AC-US10-02 | Il sistema acquisisce gli elementi del censimento del verde con categoria, specie o tipologia quando disponibile e posizione. |
| AC-US10-03 | Il sistema acquisisce le basi cartografiche aperte con strade, piazze e toponimi. |
| AC-US10-04 | I dati incompleti (ad esempio un elemento senza posizione) sono scartati ed elencati con il motivo, senza interrompere l'acquisizione. |
| AC-US10-05 | Al termine il sistema mostra un riepilogo con numero di aree, numero di elementi per categoria e numero di dati scartati. |
| AC-US10-06 | Ripetendo l'acquisizione il sistema aggiorna i dati senza duplicarli. |
| AC-US10-07 | Se il servizio cartografico non è raggiungibile, il sistema lo segnala, conserva i dati già acquisiti e consente di ripetere l'acquisizione in seguito. |

**Flusso principale**
1. L'amministratore richiede l'acquisizione delle fonti cartografiche.
2. Il sistema acquisisce aree cartografate ed elementi del censimento.
3. Il sistema acquisisce le basi cartografiche aperte.
4. Il sistema verifica i dati e mostra il riepilogo.

**Stima:** 8 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** senza aree cartografate e censimento non è possibile proporre le zone, su cui si basa tutto il sistema.

**Note e aspetti da chiarire**
- Dove si trovano i dati e quanti sono non è ancora noto: la stima di 8 SP comprende questa incertezza e sarà rivista dopo aver esaminato il servizio cartografico del Comune.

---

### US-11 – Rendere disponibili i perimetri dei lotti
**Collegamenti:** RF-04, RF-25; UC-10  
**Epic:** B – Zone ed elementi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-10 – Caricare le fonti dei dati iniziali

> Come **amministratore**, voglio **rendere disponibili al sistema i perimetri dei 7 lotti**, in modo che **ogni zona proposta ricada in un solo lotto**.

**Descrizione.** Il sistema usa i perimetri dei lotti registrati con i contratti (RF-25). Se non sono ancora registrati, l'amministratore li carica come file cartografico, indicando a quale lotto corrisponde ciascun perimetro.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US11-01 | Il sistema utilizza i perimetri dei lotti registrati con i contratti. |
| AC-US11-02 | Se i perimetri non sono ancora registrati, l'amministratore può caricarli come file cartografico, indicando per ciascuno il lotto corrispondente. |
| AC-US11-03 | Il sistema rifiuta perimetri non chiusi o sovrapposti a quelli di altri lotti, indicando i lotti interessati. |
| AC-US11-04 | Il sistema mostra quali lotti hanno un perimetro e quali ne sono ancora privi. |
| AC-US11-05 | Il caricamento è registrato nel registro delle azioni. |

**Flusso principale**
1. L'amministratore richiede i perimetri dei lotti.
2. Il sistema mostra i lotti con e senza perimetro.
3. L'amministratore carica i perimetri mancanti indicando il lotto.
4. Il sistema verifica i perimetri e li salva.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** i lotti determinano a quale contratto e a quale ditta fa capo ogni zona; senza perimetri le zone non possono essere proposte.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-12 – Caricare gli elementi esportati dal gestionale
**Collegamenti:** RF-04, RF-13; UC-10  
**Epic:** B – Zone ed elementi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-10 – Caricare le fonti dei dati iniziali

> Come **amministratore**, voglio **caricare, quando sono utili, gli elementi del verde esportati dal gestionale del Comune**, in modo da **completare il censimento con le informazioni già in possesso dell'ufficio**.

**Descrizione.** Il caricamento è facoltativo (CLAR-10): in assenza di questi file il sistema prosegue con le sole fonti cartografiche. Gli elementi già presenti nel censimento non vengono duplicati. Lo storico dei lavori sarà importato solo dopo l'approvazione delle zone (US-52).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US12-01 | L'amministratore può caricare i file esportati dal gestionale con gli elementi del verde; il caricamento è facoltativo. |
| AC-US12-02 | Il sistema verifica formato (CSV o Excel) e contenuto minimo di ogni file e scarta quelli non validi indicandone il motivo, senza perdere le altre fonti già acquisite. |
| AC-US12-03 | Il sistema segnala gli elementi che risultano già presenti nel censimento e non li duplica. |
| AC-US12-04 | Al termine il sistema mostra un riepilogo con elementi caricati, già presenti e scartati. |
| AC-US12-05 | Il caricamento è registrato nel registro delle azioni. |

**Flusso principale**
1. L'amministratore richiede il caricamento dei dati del gestionale.
2. L'amministratore fornisce i file esportati.
3. Il sistema verifica i file e confronta gli elementi con il censimento.
4. Il sistema salva gli elementi nuovi e mostra il riepilogo.

**Stima:** 5 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** arricchisce il censimento, ma è facoltativo e dipende dall'utilità dei dati del gestionale.

**Note e aspetti da chiarire**
- Il team assume che i file del gestionale siano esportati in formato CSV o Excel; il formato andrà confermato con i servizi informatici del Comune (CLAR-10, GAP-04).

---

### US-13 – Ottenere una proposta di zone dalle aree cartografate
**Collegamenti:** RF-04; UC-11  
**Epic:** B – Zone ed elementi  
**Attore:** Amministratore (beneficiario: DEC)  
**Use Case di riferimento:** UC-11 – Generare la proposta di suddivisione in zone

> Come **amministratore**, voglio **che il sistema trasformi automaticamente le aree verdi cartografate in zone candidate con nome e lotto**, in modo da **fornire al DEC una prima suddivisione del verde senza doverla disegnare a mano**.

**Descrizione.** A partire dalle fonti caricate, il sistema crea una zona candidata per ogni area verde cartografata, la assegna al lotto in cui ricade e le propone un nome dal toponimo. Le zone restano in stato «proposta» finché il DEC non le approva.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US13-01 | Il sistema crea una zona candidata per ogni area verde cartografata, usandone il perimetro. |
| AC-US13-02 | Ogni zona candidata appartiene a un solo lotto; una zona che attraversa il confine tra due lotti viene divisa lungo il confine. |
| AC-US13-03 | Per ogni zona il sistema propone un nome derivato dal toponimo della via, del parco o della piazza. |
| AC-US13-04 | Un'area priva di elementi censiti diventa una zona con il solo perimetro e una composizione sintetica, segnalata come da completare. |
| AC-US13-05 | Le zone generate sono nello stato «proposta» e non sono operative; al termine il sistema mostra un riepilogo per lotto e notifica al DEC che la proposta è pronta. |
| AC-US13-06 | Se mancano le aree cartografate o i perimetri dei lotti, il sistema non genera la proposta e indica le fonti mancanti. |
| AC-US13-07 | Generando una nuova proposta, il sistema chiede se sostituire quella non ancora validata e non modifica le zone già approvate. |

**Flusso principale**
1. L'amministratore richiede la generazione della proposta.
2. Il sistema trasforma le aree cartografate in zone candidate.
3. Il sistema assegna il lotto e propone il nome di ogni zona.
4. Il sistema mostra il riepilogo e notifica il DEC.

**Stima:** 8 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** la suddivisione in zone è alla base di mappa, stati e consigli; generarla automaticamente rende il sistema utilizzabile in tempi brevi.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-14 – Raggruppare in zone gli elementi esterni alle aree cartografate
**Collegamenti:** RF-04; UC-11  
**Epic:** B – Zone ed elementi  
**Attore:** Amministratore (beneficiario: DEC)  
**Use Case di riferimento:** UC-11 – Generare la proposta di suddivisione in zone

> Come **amministratore**, voglio **che il sistema raggruppi in zone candidate gli elementi puntuali che non ricadono in un'area cartografata, come le alberate**, in modo che **anche il verde lungo vie e piazze sia gestito per zone**.

**Descrizione.** Alberi e altri elementi isolati non appartengono a un'area cartografata. Il sistema li raggruppa per prossimità e per appartenenza alla stessa via o piazza, creando ulteriori zone candidate che seguono le stesse regole delle altre (un solo lotto, nome proposto, stato «proposta»).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US14-01 | Il sistema raggruppa gli elementi puntuali esterni alle aree cartografate per prossimità geografica e per appartenenza alla stessa via o piazza. |
| AC-US14-02 | Ogni gruppo diventa una zona candidata con perimetro, nome proposto dal toponimo e lotto di appartenenza. |
| AC-US14-03 | Un gruppo di elementi appartenenti a lotti diversi viene diviso in zone distinte, una per lotto. |
| AC-US14-04 | Le zone così create sono nello stato «proposta» e compaiono nel riepilogo della proposta insieme alle altre. |

**Flusso principale**
1. Durante la generazione della proposta, il sistema individua gli elementi esterni alle aree cartografate.
2. Il sistema li raggruppa per prossimità e per via o piazza.
3. Il sistema crea le zone candidate con nome e lotto.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** le alberate stradali sono una parte rilevante del verde di Trento e senza questa storia resterebbero fuori dalle zone.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-15 – Esaminare le zone proposte
**Collegamenti:** RF-04, RF-05; UC-12  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-12 – Consultare le zone proposte

> Come **DEC**, voglio **esaminare le zone proposte dal sistema prima di validarle**, in modo da **verificare che la suddivisione corrisponda all'organizzazione reale della manutenzione**.

**Descrizione.** Il DEC consulta sulla mappa e in elenco le zone in attesa di validazione, distinte da quelle già approvate, e per ciascuna vede perimetro, nome, lotto, composizione e fonti da cui deriva.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US15-01 | Il sistema mostra sulla mappa, con i confini dei lotti, e in elenco le zone in stato «proposta», distinte da quelle approvate. |
| AC-US15-02 | Per ogni zona proposta il sistema mostra perimetro, nome proposto, lotto, elementi assegnati o composizione sintetica e fonti di origine. |
| AC-US15-03 | Il DEC può restringere le zone proposte per lotto oppure alle sole zone con composizione sintetica o senza elementi. |
| AC-US15-04 | Se non ci sono zone da validare, il sistema lo comunica. |
| AC-US15-05 | Se la cartografia non è disponibile, il sistema mostra comunque l'elenco delle zone proposte e segnala il problema. |

**Flusso principale**
1. Il DEC accede alle zone in attesa di validazione.
2. Il sistema mostra mappa ed elenco delle zone proposte.
3. Il DEC seleziona una zona.
4. Il sistema ne mostra i dettagli.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** permette al DEC di individuare rapidamente le zone da correggere prima di renderle operative.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-05 – Validazione e modifica delle zone

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-13 – Modificare una zona | Correggere la suddivisione nel rispetto dei lotti | US-16 – Unire zone confinanti<br>US-17 – Dividere una zona<br>US-18 – Modificare il perimetro di una zona<br>US-19 – Rinominare e classificare una zona |
| UC-14 – Unire zone | Accorpare zone troppo piccole dello stesso lotto | US-16 – Unire zone confinanti |
| UC-15 – Dividere una zona | Separare zone troppo grandi | US-17 – Dividere una zona |
| UC-16 – Modificare il perimetro di una zona | Spostare un confine senza uscire dal lotto | US-18 – Modificare il perimetro di una zona |
| UC-17 – Rinominare e classificare una zona | Assegnare nome e tipologia | US-19 – Rinominare e classificare una zona |
| UC-18 – Approvare una zona | Rendere la zona operativa | US-20 – Approvare le zone |

Le User Story US-16…US-19 derivano dallo Use Case generale UC-13 e dalle sue specializzazioni; ciascuna eredita le regole comuni di UC-13: la zona risultante appartiene sempre a un solo lotto, gli elementi coinvolti sono riassegnati, lo stato di una zona già approvata viene ricalcolato e la modifica è registrata con autore, data e valori precedenti.

### US-16 – Unire zone confinanti
**Collegamenti:** RF-05, RF-26; UC-13, UC-14  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-13 – Modificare una zona; UC-14 – Unire zone

> Come **DEC**, voglio **unire due o più zone confinanti dello stesso lotto in un'unica zona**, in modo da **evitare zone troppo piccole che non corrispondono a un'area gestita come unità**.

**Descrizione.** Il DEC seleziona zone confinanti dello stesso lotto e ne chiede l'unione. Il sistema calcola il perimetro unito, propone nome e tipologia della zona più estesa e trasferisce nella nuova zona elementi, interventi, controlli e segnalazioni; le zone di origine sono archiviate.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US16-01 | Il DEC può unire due o più zone confinanti appartenenti allo stesso lotto. |
| AC-US16-02 | Il sistema impedisce l'unione di zone non confinanti o appartenenti a lotti diversi e ne indica il motivo. |
| AC-US16-03 | Prima della conferma il sistema propone nome e tipologia della zona più estesa e mostra elementi, interventi, controlli e segnalazioni che confluiranno nella nuova zona; se le tipologie sono diverse chiede di sceglierne una. |
| AC-US16-04 | Dopo l'unione esiste una sola zona con perimetro unito e con elementi, storico, controlli e segnalazioni di tutte le zone di origine. |
| AC-US16-05 | Le zone di origine sono archiviate e la loro storia resta consultabile. |
| AC-US16-06 | L'operazione è registrata con autore, data e zone di origine. |

**Flusso principale**
1. Il DEC seleziona le zone e ne richiede l'unione.
2. Il sistema verifica che siano confinanti e dello stesso lotto e propone nome e tipologia.
3. Il DEC conferma nome, tipologia e unione.
4. Il sistema crea la zona unita, archivia le zone di origine e registra l'operazione.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** la proposta automatica produrrà zone frammentate; unirle è la correzione più frequente.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-17 – Dividere una zona
**Collegamenti:** RF-05, RF-06, RF-26; UC-13, UC-15  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-13 – Modificare una zona; UC-15 – Dividere una zona

> Come **DEC**, voglio **dividere una zona troppo grande in due o più zone**, in modo che **ogni zona corrisponda a un'area con esigenze di manutenzione omogenee**.

**Descrizione.** Il DEC indica sulla mappa come dividere la zona. Il sistema calcola le nuove zone, nello stesso lotto, assegna loro gli elementi e propone un nome per ciascuna. La zona originaria è archiviata e il suo storico resta consultabile dalle nuove zone.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US17-01 | Il DEC può indicare una o più linee di divisione di una zona; il sistema le accetta solo se dividono la zona in parti chiuse. |
| AC-US17-02 | Il sistema crea le nuove zone nello stesso lotto della zona originaria, assegna a ciascuna gli elementi che vi ricadono (US-21) e propone un nome per ognuna. |
| AC-US17-03 | Se sulla zona ci sono interventi non conclusi, il sistema chiede a quale nuova zona associarli; le segnalazioni aperte sono ridistribuite in base alla posizione. |
| AC-US17-04 | La zona originaria è archiviata e il suo storico resta consultabile dalle nuove zone. |
| AC-US17-05 | L'operazione è registrata con autore, data e zona di origine. |

**Flusso principale**
1. Il DEC seleziona una zona e ne richiede la divisione.
2. Il DEC indica le linee di divisione.
3. Il sistema calcola le nuove zone con elementi e nomi proposti.
4. Il DEC verifica nomi e tipologie e conferma.
5. Il sistema crea le nuove zone, archivia la zona originaria e registra l'operazione.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** consente di separare parti di un'area con lavorazioni diverse (es. prato e alberata), rendendo più precisi stato e consigli.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-18 – Modificare il perimetro di una zona
**Collegamenti:** RF-05, RF-06, RF-26; UC-13, UC-16  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-13 – Modificare una zona; UC-16 – Modificare il perimetro di una zona

> Come **DEC**, voglio **modificare il perimetro di una zona senza uscire dal suo lotto**, in modo da **far coincidere la zona con l'area effettivamente gestita**.

**Descrizione.** Il DEC sposta il confine di una zona. Il sistema verifica che il nuovo perimetro resti nel lotto e mostra gli elementi che cambierebbero zona. Se il nuovo perimetro si sovrappone a una zona vicina, il sistema propone di ridurre quella zona, così che nessuna area appartenga a due zone. Alla conferma riassegna gli elementi interessati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US18-01 | Il DEC può modificare il perimetro di una zona; il sistema mostra anche il confine del lotto. |
| AC-US18-02 | Il sistema respinge un perimetro che supera il confine del lotto, indicandone il motivo. |
| AC-US18-03 | Prima della conferma il sistema mostra gli elementi che entrerebbero nella zona o ne uscirebbero. |
| AC-US18-04 | Se il nuovo perimetro si sovrappone a una zona vicina, il sistema mostra la parte sovrapposta e propone di toglierla alla zona vicina, riassegnando gli elementi interessati; se il DEC non accetta, la modifica non viene salvata, perché nessuna area può appartenere a due zone. |
| AC-US18-05 | Alla conferma il sistema salva il nuovo perimetro, riassegna gli elementi interessati (US-21) e registra l'operazione con i valori precedenti. |

**Flusso principale**
1. Il DEC seleziona una zona e ne richiede la modifica del perimetro.
2. Il DEC modifica il confine.
3. Il sistema verifica il perimetro e mostra gli elementi interessati.
4. Il DEC conferma.
5. Il sistema salva, riassegna gli elementi e registra l'operazione.

**Stima:** 5 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** corregge imprecisioni puntuali dei confini; è meno frequente dell'unione e della divisione.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-19 – Rinominare e classificare una zona
**Collegamenti:** RF-05, RF-09, RF-22; UC-13, UC-17  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-13 – Modificare una zona; UC-17 – Rinominare e classificare una zona

> Come **DEC**, voglio **assegnare a una zona un nome chiaro, la tipologia e il quartiere**, in modo da **riconoscerla facilmente e applicarle le regole di manutenzione adatte**.

**Descrizione.** Il DEC modifica nome, tipologia (es. parco, viale alberato, piazza) e quartiere di una zona; il lotto non è modificabile. Se cambia la tipologia, il sistema ricalcola le scadenze attese non coperte dal contratto e lo stato della zona.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US19-01 | Il DEC può modificare nome, tipologia e quartiere di una zona; il lotto non è modificabile con questa operazione. |
| AC-US19-02 | Il sistema impedisce di assegnare un nome già usato da un'altra zona. |
| AC-US19-03 | Se la tipologia cambia, il sistema ricalcola le scadenze attese non coperte da tempistiche contrattuali e lo stato della zona. |
| AC-US19-04 | La modifica è registrata con i valori precedenti. |

**Flusso principale**
1. Il DEC seleziona una zona e ne richiede la modifica di nome e classificazione.
2. Il DEC modifica i dati e conferma.
3. Il sistema verifica il nome, salva i dati e, se necessario, ricalcola scadenze e stato.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** i nomi proposti automaticamente possono essere poco chiari; la tipologia determina le frequenze di manutenzione dove il contratto non le stabilisce.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-20 – Approvare le zone
**Collegamenti:** RF-05, RF-04, RF-09, RF-22; UC-18  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-18 – Approvare una zona

> Come **DEC**, voglio **approvare le zone proposte, anche più di una alla volta**, in modo da **renderle operative e iniziare a monitorarne lo stato**.

**Descrizione.** Il DEC approva una o più zone proposte complete di nome, perimetro, tipologia e lotto. Le zone approvate compaiono nella mappa e nelle aree verdi, il sistema ne calcola lo stato e genera nel calendario le scadenze delle lavorazioni a corpo previste dai contratti del lotto.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US20-01 | Il sistema consente di approvare solo zone in stato «proposta» con nome, perimetro, tipologia e lotto; per una zona incompleta indica che cosa manca e non la approva. |
| AC-US20-02 | Prima dell'approvazione il sistema mostra un riepilogo della zona con i contratti attivi sul lotto. |
| AC-US20-03 | Dopo l'approvazione la zona è operativa: compare nella mappa e nell'elenco delle aree verdi e il sistema ne calcola lo stato. |
| AC-US20-04 | All'approvazione il sistema genera nel calendario le scadenze delle lavorazioni a corpo previste dai contratti del lotto; se sul lotto non ci sono contratti attivi lo segnala e usa le frequenze configurate per la tipologia. |
| AC-US20-05 | Una zona con sola composizione sintetica può essere approvata; il sistema lo segnala e la zona può risultare grigia finché i dati non sono completati. |
| AC-US20-06 | Il DEC può approvare più zone insieme; il sistema indica quali sono state approvate e quali no, con il motivo. |
| AC-US20-07 | Ogni approvazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il DEC seleziona una o più zone proposte e ne richiede l'approvazione.
2. Il sistema verifica la completezza e mostra il riepilogo.
3. Il DEC conferma.
4. Il sistema rende operative le zone, ne calcola lo stato, genera le scadenze e registra l'approvazione.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è il passaggio che rende la zona utilizzabile in tutte le altre funzionalità (mappa, stato, consigli, calendario).

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-06 – Gestione degli elementi e assegnazione alle zone

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-19 – Inserire un elemento | Aggiungere un elemento al patrimonio verde | US-22 – Inserire un nuovo elemento del verde |
| UC-20 – Assegnare automaticamente un elemento a una zona | Ottenere l'assegnazione secondo la regola a priorità | US-21 – Assegnare automaticamente gli elementi a una zona<br>US-22 – Inserire un nuovo elemento del verde |
| UC-21 – Modificare o rimuovere un elemento | Aggiornare dati, posizione o dismettere un elemento | US-24 – Modificare i dati di un elemento<br>US-25 – Dismettere un elemento |
| UC-22 – Correggere l'assegnazione di un elemento | Spostare manualmente l'elemento in un'altra zona | US-23 – Correggere la zona di un elemento |
| UC-23 – Registrare un'anomalia su un elemento | Segnalare un problema (es. fontana guasta) | US-26 – Registrare un'anomalia su un elemento<br>US-27 – Chiudere un'anomalia risolta |

### US-21 – Assegnare automaticamente gli elementi a una zona
**Collegamenti:** RF-06, RF-04; UC-20  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-20 – Assegnare automaticamente un elemento a una zona

> Come **DEC**, voglio **che ogni elemento del verde sia assegnato automaticamente a una sola zona secondo una regola chiara**, in modo da **non doverlo fare a mano e da sapere sempre con quale criterio è stato assegnato**.

**Descrizione.** Ogni volta che un elemento viene caricato, inserito o spostato, oppure che una zona cambia perimetro, il sistema determina la zona dell'elemento applicando la regola a priorità decrescente di RF-06 e conserva il criterio utilizzato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US21-01 | Un elemento che ricade nel perimetro di una sola zona è assegnato a quella zona (criterio 1). |
| AC-US21-02 | Un elemento sul confine o entro la tolleranza (inizialmente 2 metri, configurabile dall'amministratore) è assegnato alla zona con cui condivide il nome della via o del parco oppure il lotto (criterio 2). |
| AC-US21-03 | Se il criterio 2 non individua una sola zona, l'elemento è assegnato alla zona vicina con più elementi simili per tipologia e specie (criterio 3); in caso di ulteriore parità, alla zona con il centro geometrico più vicino (criterio 4). |
| AC-US21-04 | Un elemento non è mai assegnato a più di una zona e il sistema conserva il criterio utilizzato per l'assegnazione. |
| AC-US21-05 | Se l'elemento non ricade in alcuna zona né entro la tolleranza, il sistema non lo assegna e lo segnala, chiedendo di correggerne la posizione. |
| AC-US21-06 | Gli elementi assegnati manualmente dal DEC (US-23) non vengono più riassegnati automaticamente. |

**Flusso principale**
1. Un elemento viene caricato, inserito o spostato, oppure una zona cambia perimetro.
2. Il sistema verifica in quali perimetri ricade l'elemento.
3. Il sistema applica i criteri nell'ordine previsto fino a individuare una sola zona.
4. Il sistema assegna l'elemento e conserva il criterio.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** garantisce composizioni delle zone corrette e coerenti, da cui dipendono stato e consigli.

**Note e aspetti da chiarire**
- Tolleranza decisa dal team: 2 metri, compatibile con la precisione della cartografia e delle posizioni rilevate; il valore è configurabile dall'amministratore. Decisione riportata in RF-06, RF-24, UC-20 e UC-89 (CLAR-12, GAP-01).

---

### US-22 – Inserire un nuovo elemento del verde
**Collegamenti:** RF-06, RF-26; UC-19, UC-20  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-19 – Inserire un elemento; UC-20 – Assegnare automaticamente un elemento a una zona

> Come **DEC**, voglio **inserire un nuovo elemento del verde indicandone categoria, specie e posizione**, in modo da **mantenere aggiornato il patrimonio verde quando viene piantato un albero o installata un'attrezzatura**.

**Descrizione.** Il DEC inserisce i dati di un nuovo elemento (albero, fontana, aiuola, panchina, gioco…) e ne indica la posizione. Il sistema lo assegna automaticamente a una zona (US-21), mostra la zona e il criterio usato e, alla conferma, aggiorna la composizione della zona.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US22-01 | Il DEC può inserire un elemento indicando categoria, specie o tipologia quando applicabile, posizione ed eventuali note; il sistema non lo salva se mancano i dati obbligatori. |
| AC-US22-02 | Prima della conferma il sistema mostra la zona assegnata automaticamente e il criterio utilizzato. |
| AC-US22-03 | Se l'inserimento parte da una zona e la posizione ricade in essa, il sistema propone direttamente quella zona. |
| AC-US22-04 | Se la posizione non ricade in nessuna zona né in prossimità di una zona, il sistema lo segnala e chiede di correggerla. |
| AC-US22-05 | Dopo la conferma l'elemento appartiene a una sola zona, la composizione della zona è aggiornata e l'operazione è registrata. |

**Flusso principale**
1. Il DEC richiede l'inserimento di un elemento.
2. Il DEC inserisce i dati e indica la posizione.
3. Il sistema assegna l'elemento a una zona e la mostra con il criterio.
4. Il DEC conferma.
5. Il sistema salva l'elemento e aggiorna la composizione della zona.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** nuove piantumazioni e attrezzature devono comparire subito nelle zone per essere considerate nello stato e nei consigli.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-23 – Correggere la zona di un elemento
**Collegamenti:** RF-06, RF-26; UC-22  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-22 – Correggere l'assegnazione di un elemento

> Come **DEC**, voglio **spostare manualmente un elemento in un'altra zona quando l'assegnazione automatica non è corretta**, in modo che **la composizione delle zone rispecchi la realtà**.

**Descrizione.** Il DEC indica la zona corretta per un elemento e la motivazione. L'assegnazione manuale prevale su quella automatica e non viene più modificata dal sistema.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US23-01 | Il sistema mostra la zona corrente dell'elemento con il criterio usato e le zone vicine tra cui scegliere. |
| AC-US23-02 | Il sistema richiede una motivazione e non procede senza di essa. |
| AC-US23-03 | Dopo lo spostamento l'elemento appartiene alla nuova zona e le composizioni delle due zone sono aggiornate. |
| AC-US23-04 | L'assegnazione manuale è registrata con la motivazione e non viene più modificata automaticamente. |

**Flusso principale**
1. Il DEC richiede di cambiare la zona di un elemento.
2. Il sistema mostra la zona corrente, il criterio e le zone vicine.
3. Il DEC sceglie la nuova zona e inserisce la motivazione.
4. Il sistema sposta l'elemento e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** permette di correggere i casi in cui la regola automatica non basta, senza che il sistema annulli la correzione.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-24 – Modificare i dati di un elemento
**Collegamenti:** RF-06, RF-26; UC-21  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-21 – Modificare o rimuovere un elemento

> Come **DEC**, voglio **aggiornare i dati di un elemento del verde**, in modo da **mantenere corrette le informazioni su specie, tipologia e posizione**.

**Descrizione.** Il DEC modifica i dati di un elemento. Se cambia la posizione, il sistema ripete l'assegnazione automatica alla zona e aggiorna la composizione delle zone interessate.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US24-01 | Il DEC può modificare categoria, specie o tipologia, posizione e note di un elemento; il sistema segnala i dati non validi e non li salva. |
| AC-US24-02 | Se la posizione cambia, il sistema riassegna l'elemento alla zona corretta (US-21), salvo che l'assegnazione sia stata fissata manualmente. |
| AC-US24-03 | Dopo la modifica le composizioni delle zone interessate sono aggiornate e l'operazione è registrata con i valori precedenti. |

**Flusso principale**
1. Il DEC seleziona un elemento e ne richiede la modifica.
2. Il DEC aggiorna i dati e conferma.
3. Il sistema verifica i dati e, se la posizione è cambiata, riassegna la zona.
4. Il sistema salva e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** i dati del censimento possono contenere errori che influenzano consigli e lavorazioni.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-25 – Dismettere un elemento
**Collegamenti:** RF-06, RF-26; UC-21  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-21 – Modificare o rimuovere un elemento

> Come **DEC**, voglio **dismettere un elemento non più presente, come un albero abbattuto o un gioco rimosso**, in modo che **non sia più considerato nella zona ma resti nello storico**.

**Descrizione.** Il DEC indica motivo e data della dismissione, eventualmente con riferimento all'intervento che l'ha causata. L'elemento non è più conteggiato nella composizione della zona, ma resta consultabile nello storico.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US25-01 | Il DEC può dismettere un elemento indicando motivo e data ed eventualmente l'intervento collegato. |
| AC-US25-02 | Se l'elemento è coinvolto in interventi non conclusi, il sistema lo segnala e chiede conferma. |
| AC-US25-03 | L'elemento dismesso non è più conteggiato nella composizione della zona ma resta consultabile nello storico. |
| AC-US25-04 | La dismissione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il DEC seleziona un elemento e ne richiede la dismissione.
2. Il DEC indica motivo e data.
3. Il sistema segnala eventuali interventi aperti e chiede conferma.
4. Il sistema dismette l'elemento e aggiorna la composizione della zona.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita consigli e lavorazioni su elementi che non esistono più, mantenendone la traccia storica.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-26 – Registrare un'anomalia su un elemento
**Collegamenti:** RF-06, RF-09; UC-23  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-23 – Registrare un'anomalia su un elemento

> Come **DEC**, voglio **registrare un'anomalia su un singolo elemento, come una fontana guasta o un controllo di stabilità scaduto**, in modo che **il problema concorra allo stato della zona e non venga dimenticato**.

**Descrizione.** Il DEC registra tipo, gravità, descrizione ed eventuali fotografie dell'anomalia. L'anomalia è visibile sulla mappa e nella scheda della zona e il sistema ricalcola lo stato della zona. Se necessario, il DEC può creare subito un intervento sull'elemento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US26-01 | Il DEC può registrare un'anomalia su un elemento indicando tipo, gravità, descrizione ed eventuali fotografie; il sistema non la registra se mancano tipo o gravità. |
| AC-US26-02 | L'anomalia è visibile sull'elemento nella mappa e nella scheda della zona. |
| AC-US26-03 | Dopo la registrazione il sistema ricalcola lo stato della zona. |
| AC-US26-04 | Dopo la registrazione il DEC può avviare la creazione di un intervento con elemento e anomalia già indicati (US-67). |

**Flusso principale**
1. Il DEC seleziona un elemento e richiede di registrare un'anomalia.
2. Il DEC indica tipo, gravità, descrizione ed eventuali fotografie.
3. Il sistema registra l'anomalia e ricalcola lo stato della zona.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** problemi puntuali come guasti e controlli scaduti incidono sulla sicurezza e devono emergere nello stato della zona.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-27 – Chiudere un'anomalia risolta
**Collegamenti:** RF-06, RF-09; UC-23  
**Epic:** B – Zone ed elementi  
**Attore:** DEC  
**Use Case di riferimento:** UC-23 – Registrare un'anomalia su un elemento

> Come **DEC**, voglio **dichiarare risolta un'anomalia indicando l'intervento che l'ha risolta**, in modo che **lo stato della zona torni a rispecchiare la situazione reale**.

**Descrizione.** Quando un'anomalia è stata risolta, il DEC la chiude indicando l'eventuale intervento collegato; il sistema ricalcola lo stato della zona.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US27-01 | Il DEC può dichiarare risolta un'anomalia aperta, indicando l'eventuale intervento che l'ha risolta. |
| AC-US27-02 | L'anomalia chiusa non concorre più allo stato della zona, che viene ricalcolato. |
| AC-US27-03 | L'anomalia chiusa resta consultabile nello storico dell'elemento. |

**Flusso principale**
1. Il DEC seleziona un elemento con anomalia aperta.
2. Il DEC dichiara risolta l'anomalia e indica l'intervento.
3. Il sistema chiude l'anomalia e ricalcola lo stato.

**Stima:** 1 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** senza la chiusura le anomalie già risolte manterrebbero le zone in uno stato peggiore di quello reale.

**Note e aspetti da chiarire**
- Nessuno.

---

# Epic C – Mappa e aree verdi

Requisiti RF-07…RF-08 · User Story US-28…US-33 · 20 SP

## RF-07 – Mappa delle zone

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-24 – Visualizzare la mappa delle zone | Vedere zone, stati e lotti su Trento | US-28 – Vedere lo stato del verde sulla mappa |
| UC-25 – Filtrare la mappa | Restringere per stato, lotto, quartiere, elemento, lavoro | US-29 – Filtrare la mappa |
| UC-26 – Visualizzare gli elementi di una zona sulla mappa | Vedere i singoli elementi aumentando il dettaglio | US-30 – Vedere i singoli elementi sulla mappa |
| UC-27 – Visualizzare la scheda sintetica di una zona | Leggere lotto, composizione, stato, ultimi interventi e controlli, segnalazioni | US-31 – Consultare la scheda sintetica di una zona dalla mappa |

### US-28 – Vedere lo stato del verde sulla mappa
**Collegamenti:** RF-07, RNF-05; UC-24  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-24 – Visualizzare la mappa delle zone

> Come **DEC o RUP**, voglio **vedere su una mappa di Trento tutte le zone con il loro stato e le eventuali emergenze**, in modo da **capire a colpo d'occhio dove il verde richiede attenzione**.

**Descrizione.** La mappa mostra le zone operative con il loro nome e lo stato (verde, giallo, rosso, grigio), comunicato con colore, icona e motivo. Gli elementi in emergenza sono evidenziati in rosso con un simbolo specifico, distinto dallo stato della zona. Su richiesta la mappa mostra i confini dei 7 lotti.

**Criteri di accettazione**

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

**Flusso principale**
1. L'utente accede alla mappa delle zone.
2. Il sistema mostra le zone con il loro stato e le emergenze.
3. L'utente sposta e ingrandisce la mappa per esplorarla.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è la funzionalità centrale di Treento e il punto di partenza di DEC e RUP.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-29 – Filtrare la mappa
**Collegamenti:** RF-07; UC-25  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-25 – Filtrare la mappa

> Come **DEC o RUP**, voglio **filtrare la mappa per stato, lotto, quartiere, tipo di elemento o tipo di lavoro in corso**, in modo da **concentrarmi solo sulle zone che mi interessano**.

**Descrizione.** L'utente sceglie uno o più criteri di filtro; la mappa mostra solo zone ed elementi corrispondenti e indica i filtri attivi, che possono essere rimossi in qualsiasi momento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US29-01 | L'utente può filtrare la mappa per stato, lotto, quartiere, tipo di elemento e tipo di lavoro in corso, anche combinando più criteri. |
| AC-US29-02 | La mappa mostra solo zone ed elementi che soddisfano i filtri e indica i filtri attivi. |
| AC-US29-03 | Quando sono attivi dei filtri, anche gli elementi in emergenza sono mostrati solo se soddisfano i filtri; rimuovendo i filtri tornano visibili. |
| AC-US29-04 | Se nessuna zona corrisponde ai filtri, il sistema lo comunica e propone di modificarli. |
| AC-US29-05 | L'utente può rimuovere i filtri e tornare a vedere tutte le zone. |

**Flusso principale**
1. L'utente richiede di filtrare la mappa.
2. L'utente sceglie uno o più criteri.
3. Il sistema aggiorna la mappa e indica i filtri attivi.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** con centinaia di zone il filtro velocizza la consultazione, ad esempio per vedere solo le zone rosse di un lotto.

**Note e aspetti da chiarire**
- Decisione del team: quando la mappa è filtrata anche le emergenze seguono i filtri. Resta valido RF-07: senza filtri, il simbolo di emergenza è visibile a qualsiasi livello di dettaglio (GAP-05).

---

### US-30 – Vedere i singoli elementi sulla mappa
**Collegamenti:** RF-07; UC-26  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-26 – Visualizzare gli elementi di una zona sulla mappa

> Come **DEC o RUP**, voglio **vedere i singoli elementi di una zona ingrandendo la mappa**, in modo da **sapere dove si trovano alberi, fontane, aiuole e giochi e in che condizioni sono**.

**Descrizione.** Oltre un certo livello di dettaglio la mappa mostra i singoli elementi con simboli diversi per categoria. Selezionando un elemento l'utente ne vede i dati principali, le anomalie e l'eventuale emergenza.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US30-01 | A livello di dettaglio ridotto la mappa mostra soltanto le zone; a livello di dettaglio maggiore mostra anche i singoli elementi, distinti per categoria. |
| AC-US30-02 | Selezionando un elemento il sistema mostra categoria, specie o tipologia, zona di appartenenza, anomalie aperte ed eventuale emergenza. |
| AC-US30-03 | Per una zona senza elementi censiti il sistema mostra la composizione sintetica. |
| AC-US30-04 | Se gli elementi non possono essere caricati, la mappa mostra solo le zone e il sistema segnala il problema. |

**Flusso principale**
1. L'utente ingrandisce la mappa su un'area.
2. Il sistema mostra i singoli elementi per categoria.
3. L'utente seleziona un elemento.
4. Il sistema ne mostra i dati.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** permette di localizzare con precisione gli elementi oggetto di anomalie, segnalazioni o lavori.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-31 – Consultare la scheda sintetica di una zona dalla mappa
**Collegamenti:** RF-07, RF-08; UC-27  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-27 – Visualizzare la scheda sintetica di una zona

> Come **DEC o RUP**, voglio **leggere una sintesi della situazione di una zona selezionandola sulla mappa**, in modo da **valutarla rapidamente senza aprirne la scheda completa**.

**Descrizione.** Selezionando una zona sulla mappa l'utente vede una scheda sintetica con le informazioni principali e può passare alla scheda completa (US-33).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US31-01 | Selezionando una zona il sistema mostra nome, tipologia, lotto, stato con una breve motivazione, composizione, ultimi interventi e controlli, prossime lavorazioni a corpo previste, segnalazioni aperte ed eventuali emergenze. |
| AC-US31-02 | Dalla scheda sintetica l'utente può aprire la scheda completa della zona. |
| AC-US31-03 | Se i dati della zona non possono essere caricati, il sistema mostra un messaggio di errore. |

**Flusso principale**
1. L'utente seleziona una zona sulla mappa.
2. Il sistema mostra la scheda sintetica.
3. L'utente, se necessario, apre la scheda completa.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** è il modo più rapido per capire perché una zona è gialla o rossa e che cosa è previsto.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-08 – Consultazione delle aree verdi

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-28 – Consultare l'elenco delle zone | Avere l'elenco ordinabile delle zone | US-32 – Consultare l'elenco delle zone |
| UC-29 – Consultare la scheda completa di una zona | Vedere consigli, contratti, composizione, storico, controlli e segnalazioni della zona | US-33 – Consultare la scheda completa di una zona |

### US-32 – Consultare l'elenco delle zone
**Collegamenti:** RF-08; UC-28  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-28 – Consultare l'elenco delle zone

> Come **DEC o RUP**, voglio **consultare l'elenco di tutte le zone ordinandolo per gravità, lotto, quartiere o data dell'ultimo intervento**, in modo da **individuare le zone su cui intervenire anche senza usare la mappa**.

**Descrizione.** L'elenco delle aree verdi mostra tutte le zone con i dati principali, ordinate per gravità; l'utente può cambiare ordinamento, cercare una zona per nome e aprirne la scheda completa.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US32-01 | Il sistema mostra l'elenco di tutte le zone operative con nome, lotto, quartiere, tipologia, stato (anche con icona) e data dell'ultimo intervento, ordinato inizialmente per gravità. |
| AC-US32-02 | L'utente può ordinare l'elenco per gravità, lotto, quartiere e data dell'ultimo intervento e cercare una zona per nome. |
| AC-US32-03 | Selezionando una zona l'utente ne apre la scheda completa (US-33). |
| AC-US32-04 | Se nessuna zona corrisponde alla ricerca, il sistema mostra un messaggio informativo. |

**Flusso principale**
1. L'utente accede all'elenco delle aree verdi.
2. Il sistema mostra le zone ordinate per gravità.
3. L'utente cambia ordinamento o cerca una zona.
4. L'utente seleziona una zona e ne apre la scheda.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** offre una vista ordinata delle priorità ed è l'alternativa alla mappa quando la cartografia non è disponibile.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-33 – Consultare la scheda completa di una zona
**Collegamenti:** RF-08, RF-09, RF-10, RF-25; UC-29  
**Epic:** C – Mappa e aree verdi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-29 – Consultare la scheda completa di una zona

> Come **DEC o RUP**, voglio **avere in un'unica scheda tutte le informazioni su una zona**, in modo da **disporre di quanto serve per decidere come intervenire**.

**Descrizione.** La scheda completa presenta, nell'ordine: i consigli di intervento correnti con le decisioni possibili; il lotto e i contratti attivi con le lavorazioni a corpo previste; la composizione completa; lo storico di interventi e controlli; le segnalazioni; gli altri elementi presenti. Le decisioni sui consigli sono disponibili solo al DEC.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US33-01 | La scheda mostra in apertura stato, gravità e consigli di intervento correnti con la loro motivazione; se non ci sono consigli lo indica. |
| AC-US33-02 | Per il DEC, accanto a ogni consiglio sono disponibili le decisioni possibili (avviare i lavori, rimandarli, dichiararli non necessari); per il RUP le decisioni non sono disponibili. |
| AC-US33-03 | La scheda mostra il lotto e i contratti attivi sulla zona con le lavorazioni a corpo previste e le relative scadenze. |
| AC-US33-04 | La scheda mostra la composizione completa con specie e quantità, lo storico degli interventi e dei controlli, le segnalazioni della zona e gli altri elementi presenti. |
| AC-US33-05 | Per una zona grigia la scheda indica quali dati mancano o non sono aggiornati. |
| AC-US33-06 | La scheda si apre entro 2 secondi per almeno il 95% delle richieste (RNF-03). |

**Flusso principale**
1. L'utente apre la scheda di una zona dall'elenco o dalla mappa.
2. Il sistema mostra stato e consigli di intervento.
3. Il sistema mostra contratti, composizione, storico, controlli e segnalazioni.
4. L'utente consulta le informazioni di interesse.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** riunisce in un solo punto le informazioni oggi sparse tra gestionale, cartografia e corrispondenza.

**Note e aspetti da chiarire**
- I consigli di intervento e le decisioni sono realizzati da US-40…US-46 (RF-10, RF-11): la scheda li mostra quando queste sono disponibili.

---

## Riepilogo delle User Story – RF-01…RF-08

| ID | User Story | Attore | Use Case di riferimento | SP | Valore | Motivazione |
|---|---|---|---|---|---|---|
| US-01 | Accedere a Treento | Personale comunale | UC-01 | 3 | ★★★★★ Molto alto | Senza l'accesso nessun'altra funzionalità è utilizzabile; protegge dati amministrativi e contrattuali. |
| US-02 | Impostare la password personale al primo accesso | Personale comunale | UC-02 | 2 | ★★★★☆ Alto | La password temporanea viaggia per email; sostituirla subito è necessario per la sicurezza degli account. |
| US-03 | Recuperare la password dimenticata | Personale comunale | UC-03 | 3 | ★★★☆☆ Medio | Evita blocchi del lavoro e richieste all'amministratore; in alternativa l'amministratore può comunque reimpostare la password (US-08). |
| US-04 | Chiudere la sessione di lavoro | Personale comunale | UC-04 | 1 | ★★★☆☆ Medio | Le postazioni d'ufficio possono essere condivise; la chiusura della sessione protegge gli account e le operazioni registrate a nome dell'utente. |
| US-05 | Utilizzare solo le funzionalità del proprio ruolo | Personale comunale | UC-05 | 5 | ★★★★★ Molto alto | Garantisce la separazione delle responsabilità tra DEC e RUP prevista dal Codice dei contratti pubblici e impedisce operazioni non autorizzate. |
| US-06 | Consultare gli account del personale | Amministratore | UC-06 | 2 | ★★★☆☆ Medio | È il punto di partenza per la gestione degli account e consente di verificare rapidamente gli accessi esistenti. |
| US-07 | Creare l'account di un membro del personale | Amministratore | UC-07 | 3 | ★★★★★ Molto alto | Senza account il personale non può usare il sistema; l'assegnazione del ruolo determina permessi e responsabilità. |
| US-08 | Modificare i dati di un account | Amministratore | UC-08 | 2 | ★★★☆☆ Medio | L'email è usata per password e notifiche e deve restare corretta; i cambi sono poco frequenti. |
| US-09 | Disattivare o riattivare un account | Amministratore | UC-09 | 3 | ★★★★☆ Alto | Chi lascia l'ufficio non deve più accedere, ma ordini, controlli e penali che ha registrato devono restare documentati. |
| US-10 | Acquisire le aree cartografate e il censimento del verde | Amministratore | UC-10 | 8 | ★★★★★ Molto alto | Senza aree cartografate e censimento non è possibile proporre le zone, su cui si basa tutto il sistema. |
| US-11 | Rendere disponibili i perimetri dei lotti | Amministratore | UC-10 | 3 | ★★★★☆ Alto | I lotti determinano a quale contratto e a quale ditta fa capo ogni zona; senza perimetri le zone non possono essere proposte. |
| US-12 | Caricare gli elementi esportati dal gestionale | Amministratore | UC-10 | 5 | ★★★☆☆ Medio | Arricchisce il censimento, ma è facoltativo e dipende dall'utilità dei dati del gestionale. |
| US-13 | Ottenere una proposta di zone dalle aree cartografate | Amministratore | UC-11 | 8 | ★★★★★ Molto alto | La suddivisione in zone è alla base di mappa, stati e consigli; generarla automaticamente rende il sistema utilizzabile in tempi brevi. |
| US-14 | Raggruppare in zone gli elementi esterni alle aree cartografate | Amministratore | UC-11 | 3 | ★★★★☆ Alto | Le alberate stradali sono una parte rilevante del verde di Trento e senza questa storia resterebbero fuori dalle zone. |
| US-15 | Esaminare le zone proposte | DEC | UC-12 | 3 | ★★★★☆ Alto | Permette al DEC di individuare rapidamente le zone da correggere prima di renderle operative. |
| US-16 | Unire zone confinanti | DEC | UC-13, UC-14 | 5 | ★★★★☆ Alto | La proposta automatica produrrà zone frammentate; unirle è la correzione più frequente. |
| US-17 | Dividere una zona | DEC | UC-13, UC-15 | 5 | ★★★★☆ Alto | Consente di separare parti di un'area con lavorazioni diverse (es. prato e alberata), rendendo più precisi stato e consigli. |
| US-18 | Modificare il perimetro di una zona | DEC | UC-13, UC-16 | 5 | ★★★☆☆ Medio | Corregge imprecisioni puntuali dei confini; è meno frequente dell'unione e della divisione. |
| US-19 | Rinominare e classificare una zona | DEC | UC-13, UC-17 | 2 | ★★★☆☆ Medio | I nomi proposti automaticamente possono essere poco chiari; la tipologia determina le frequenze di manutenzione dove il contratto non le stabilisce. |
| US-20 | Approvare le zone | DEC | UC-18 | 5 | ★★★★★ Molto alto | È il passaggio che rende la zona utilizzabile in tutte le altre funzionalità (mappa, stato, consigli, calendario). |
| US-21 | Assegnare automaticamente gli elementi a una zona | DEC | UC-20 | 5 | ★★★★☆ Alto | Garantisce composizioni delle zone corrette e coerenti, da cui dipendono stato e consigli. |
| US-22 | Inserire un nuovo elemento del verde | DEC | UC-19, UC-20 | 3 | ★★★★☆ Alto | Nuove piantumazioni e attrezzature devono comparire subito nelle zone per essere considerate nello stato e nei consigli. |
| US-23 | Correggere la zona di un elemento | DEC | UC-22 | 2 | ★★★☆☆ Medio | Permette di correggere i casi in cui la regola automatica non basta, senza che il sistema annulli la correzione. |
| US-24 | Modificare i dati di un elemento | DEC | UC-21 | 2 | ★★★☆☆ Medio | I dati del censimento possono contenere errori che influenzano consigli e lavorazioni. |
| US-25 | Dismettere un elemento | DEC | UC-21 | 2 | ★★★☆☆ Medio | Evita consigli e lavorazioni su elementi che non esistono più, mantenendone la traccia storica. |
| US-26 | Registrare un'anomalia su un elemento | DEC | UC-23 | 3 | ★★★★☆ Alto | Problemi puntuali come guasti e controlli scaduti incidono sulla sicurezza e devono emergere nello stato della zona. |
| US-27 | Chiudere un'anomalia risolta | DEC | UC-23 | 1 | ★★★☆☆ Medio | Senza la chiusura le anomalie già risolte manterrebbero le zone in uno stato peggiore di quello reale. |
| US-28 | Vedere lo stato del verde sulla mappa | DEC, RUP | UC-24 | 5 | ★★★★★ Molto alto | È la funzionalità centrale di Treento e il punto di partenza di DEC e RUP. |
| US-29 | Filtrare la mappa | DEC, RUP | UC-25 | 3 | ★★★☆☆ Medio | Con centinaia di zone il filtro velocizza la consultazione, ad esempio per vedere solo le zone rosse di un lotto. |
| US-30 | Vedere i singoli elementi sulla mappa | DEC, RUP | UC-26 | 3 | ★★★☆☆ Medio | Permette di localizzare con precisione gli elementi oggetto di anomalie, segnalazioni o lavori. |
| US-31 | Consultare la scheda sintetica di una zona dalla mappa | DEC, RUP | UC-27 | 2 | ★★★★☆ Alto | È il modo più rapido per capire perché una zona è gialla o rossa e che cosa è previsto. |
| US-32 | Consultare l'elenco delle zone | DEC, RUP | UC-28 | 2 | ★★★★☆ Alto | Offre una vista ordinata delle priorità ed è l'alternativa alla mappa quando la cartografia non è disponibile. |
| US-33 | Consultare la scheda completa di una zona | DEC, RUP | UC-29 | 5 | ★★★★★ Molto alto | Riunisce in un solo punto le informazioni oggi sparse tra gestionale, cartografia e corrispondenza. |
| | **Totale stimato** | | | **114 SP** | | |

---

# Epic D – Stato delle zone e assistenza intelligente

Requisiti RF-09…RF-11 · User Story US-34…US-47 · 41 SP

## RF-09 – Calcolo dello stato delle zone

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-30 – Aggiornare lo stato delle zone | Ricalcolare lo stato in base ai fattori, comprese le tempistiche contrattuali | US-34 – Conoscere lo stato di ogni zona<br>US-35 – Avere lo stato delle zone sempre aggiornato<br>US-36 – Riconoscere le zone con dati insufficienti<br>US-37 – Tenere conto del meteo nello stato delle zone<br>US-57 – Collegare automaticamente le segnalazioni ai lavori già programmati |
| UC-31 – Consultare i fattori dello stato di una zona | Capire perché la zona ha quello stato | US-38 – Capire perché una zona ha un certo stato |
| UC-32 – Consultare la storia degli stati di una zona | Vedere come è cambiata la zona nel tempo | US-39 – Consultare la storia degli stati di una zona |

### US-34 – Conoscere lo stato di ogni zona
**Collegamenti:** RF-09, RF-24; UC-30  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-30 – Aggiornare lo stato delle zone

> Come **DEC**, voglio **che il sistema calcoli lo stato di ogni zona combinando lavori, controlli, segnalazioni e anomalie**, in modo da **sapere dove intervenire senza dover verificare a mano ogni zona**.

**Descrizione.** Il sistema calcola per ogni zona un punteggio di criticità combinando i fattori di RF-09 con i pesi configurati e lo traduce negli stati verde, giallo e rosso tramite le soglie. Lo stato è mostrato su mappa, elenco delle aree verdi e dashboard. Il fattore meteo è trattato in US-37, le zone grigie in US-36 e l'aggiornamento nel tempo in US-35.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US34-01 | Lo stato di ogni zona considera il tempo trascorso dall'ultimo intervento con controllo positivo rispetto alle tempistiche previste dal contratto per la zona o, in assenza, alla frequenza configurata per la tipologia della zona e per il periodo dell'anno. |
| AC-US34-02 | Lo stato considera le lavorazioni a corpo scadute e non risultate eseguite e gli esiti negativi dei controlli non ancora risolti. |
| AC-US34-03 | Lo stato considera le segnalazioni aperte, per numero, gravità e anzianità, e le anomalie registrate sui singoli elementi. |
| AC-US34-04 | I fattori sono combinati, con i pesi configurati, in un punteggio di criticità tradotto in verde, giallo o rosso secondo le soglie configurate (RF-24). |
| AC-US34-05 | Una zona con un intervento concluso in attesa di controllo mantiene lo stato precedente, con l'indicatore di controllo in corso. |
| AC-US34-06 | Le emergenze su singoli elementi e le segnalazioni già coperte dalla programmazione (US-57) non peggiorano lo stato della zona. |
| AC-US34-07 | Per ogni zona il sistema conserva, insieme allo stato, il punteggio e il contributo dei fattori che lo hanno determinato (US-38). |

**Flusso principale**
1. Il sistema raccoglie per la zona i fattori previsti.
2. Il sistema combina i fattori nel punteggio di criticità con i pesi configurati.
3. Il sistema traduce il punteggio nello stato secondo le soglie.
4. Il sistema rende disponibile lo stato su mappa, elenco e dashboard.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** lo stato delle zone è il cuore di Treento: senza di esso mappa, elenco e dashboard non indicano le priorità.

**Note e aspetti da chiarire**
- Valori iniziali decisi dal team: stesso peso per tutti i fattori; le soglie verde/giallo/rosso saranno calibrate dal team durante lo sviluppo. Tutti i valori restano configurabili (RF-24, GAP-06).

---

### US-35 – Avere lo stato delle zone sempre aggiornato
**Collegamenti:** RF-09; UC-30  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-30 – Aggiornare lo stato delle zone

> Come **DEC**, voglio **che lo stato delle zone sia ricalcolato automaticamente ogni volta che cambia qualcosa**, in modo da **lavorare sempre su una situazione aggiornata**.

**Descrizione.** Il sistema ripete il calcolo dello stato periodicamente e ogni volta che accade un evento rilevante per una zona; il DEC può anche richiederlo per una singola zona. Ogni cambio di stato è conservato nella storia della zona.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US35-01 | Lo stato di tutte le zone operative è ricalcolato periodicamente. |
| AC-US35-02 | Lo stato di una zona è ricalcolato quando si verifica un evento che la riguarda: acquisizione di segnalazioni, cambio di stato di un intervento, registrazione di un controllo, registrazione o chiusura di un'anomalia, scadenza di una lavorazione a corpo, approvazione o modifica della zona. |
| AC-US35-03 | Il DEC può richiedere il ricalcolo dello stato di una singola zona. |
| AC-US35-04 | Ogni cambio di stato è conservato nella storia della zona con la data e i fattori che lo hanno determinato (US-39). |
| AC-US35-05 | Dopo il ricalcolo, mappa, elenco delle aree verdi e dashboard mostrano il nuovo stato. |
| AC-US35-06 | Se il calcolo non può essere completato per una zona, la zona mantiene lo stato precedente, segnalato come non aggiornato. |

**Flusso principale**
1. Scade il periodo di aggiornamento o si verifica un evento rilevante per una zona.
2. Il sistema ricalcola lo stato delle zone interessate (US-34).
3. Il sistema registra nella storia gli eventuali cambi di stato.
4. Il sistema aggiorna mappa, elenco e dashboard.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** uno stato non aggiornato porterebbe a decisioni sbagliate; l'aggiornamento automatico evita al DEC di doverlo richiedere.

**Note e aspetti da chiarire**
- La notifica al DEC delle zone passate al rosso è trattata in US-100 (RF-23).

---

### US-36 – Riconoscere le zone con dati insufficienti
**Collegamenti:** RF-09, RF-04, RF-24; UC-30  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-30 – Aggiornare lo stato delle zone

> Come **DEC**, voglio **che le zone per cui i dati sono insufficienti o non aggiornati siano indicate in grigio con l'elenco dei dati mancanti**, in modo da **non fidarmi di uno stato calcolato su informazioni incomplete e sapere che cosa completare**.

**Descrizione.** Quando i dati di una zona non bastano a calcolarne lo stato, oppure non sono aggiornati oltre il limite configurato, il sistema assegna lo stato grigio e indica quali dati mancano. Le zone senza dati sufficienti partono quindi in grigio (CLAR-05) e assumono uno degli altri stati quando i dati vengono completati. Se i dati ci sono ma sono vecchi, il DEC può scegliere di usarli comunque.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US36-01 | Una zona per la quale i dati disponibili non sono sufficienti a calcolare lo stato è grigia. |
| AC-US36-02 | Una zona i cui dati non sono aggiornati oltre il limite configurato (inizialmente 12 mesi, RF-24) è grigia. |
| AC-US36-03 | Per ogni zona grigia il sistema indica quali dati mancano o non sono aggiornati. |
| AC-US36-04 | Quando i dati mancanti vengono completati o aggiornati, al ricalcolo successivo la zona assume lo stato verde, giallo o rosso. |
| AC-US36-05 | Per una zona grigia perché i dati non sono aggiornati, il DEC può chiedere di calcolarne comunque lo stato con gli ultimi dati disponibili; la zona assume lo stato calcolato, con l'indicazione che si basa su dati non aggiornati. |

**Flusso principale**
1. Il sistema verifica completezza e aggiornamento dei dati della zona.
2. Se i dati sono insufficienti o non aggiornati, il sistema assegna lo stato grigio e annota i dati mancanti.
3. Il DEC consulta i dati mancanti della zona.
4. Quando i dati vengono completati, il sistema ricalcola lo stato.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** lo storico è disponibile solo per una parte degli elementi (CLAR-06): molte zone partiranno senza dati e non devono apparire «in ordine» per errore.

**Note e aspetti da chiarire**
- Limite deciso dal team: 12 mesi, configurabile; il DEC può scegliere di usare comunque i dati precedenti (GAP-06).

---

### US-37 – Tenere conto del meteo nello stato delle zone
**Collegamenti:** RF-09; UC-30  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-30 – Aggiornare lo stato delle zone

> Come **DEC**, voglio **che lo stato delle zone tenga conto delle condizioni meteorologiche recenti**, in modo da **accorgermi in tempo degli effetti di piogge, siccità, nevicate o allerte su prati e alberi**.

**Descrizione.** Il sistema acquisisce da un servizio meteorologico esterno i dati recenti su Trento e li usa come fattore dello stato. Se il servizio non risponde, usa gli ultimi dati disponibili e lo dichiara; se i dati sono troppo vecchi esclude il fattore meteo.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US37-01 | Il sistema acquisisce dal servizio meteorologico i dati recenti su Trento: piogge, siccità, nevicate, allerte per vento o temporali. |
| AC-US37-02 | Le condizioni meteorologiche recenti concorrono al punteggio di criticità con il peso configurato. |
| AC-US37-03 | Se il servizio non è disponibile, il sistema usa gli ultimi dati acquisiti e indica nella motivazione dello stato che non sono aggiornati. |
| AC-US37-04 | Se i dati meteo superano il limite di aggiornamento configurato, il fattore meteo è escluso dal calcolo e il sistema lo segnala. |

**Flusso principale**
1. All'aggiornamento dello stato il sistema richiede i dati meteo recenti.
2. Il servizio meteorologico restituisce i dati.
3. Il sistema li usa come fattore del punteggio di ogni zona.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** il meteo cambia rapidamente le esigenze del verde (es. crescita dell'erba dopo piogge, rischio di caduta rami con vento forte).

**Note e aspetti da chiarire**
- Nessuno.

---

### US-38 – Capire perché una zona ha un certo stato
**Collegamenti:** RF-09; UC-31  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-31 – Consultare i fattori dello stato di una zona

> Come **DEC o RUP**, voglio **vedere quali fattori determinano lo stato di una zona**, in modo da **capire il motivo del colore e fidarmi della valutazione del sistema**.

**Descrizione.** Dalla scheda di una zona l'utente vede il punteggio di criticità, la soglia raggiunta e il contributo di ciascun fattore, spiegati in linguaggio comune, con la data dell'ultimo aggiornamento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US38-01 | Il sistema mostra il punteggio di criticità della zona, la soglia raggiunta e il contributo di ciascun fattore. |
| AC-US38-02 | Ogni fattore è descritto in linguaggio comune (es. «ultimo sfalcio con controllo positivo 45 giorni fa, previsto ogni 30»). |
| AC-US38-03 | Il sistema indica la data dell'ultimo aggiornamento dello stato. |
| AC-US38-04 | Per una zona grigia il sistema elenca i dati mancanti o non aggiornati. |

**Flusso principale**
1. L'utente, nella scheda di una zona, chiede perché la zona ha quello stato.
2. Il sistema mostra punteggio, soglia e fattori.
3. L'utente consulta i fattori.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** rende trasparente il calcolo e aiuta il DEC a decidere quali azioni migliorano lo stato.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-39 – Consultare la storia degli stati di una zona
**Collegamenti:** RF-09; UC-32  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-32 – Consultare la storia degli stati di una zona

> Come **DEC o RUP**, voglio **vedere come è cambiato nel tempo lo stato di una zona**, in modo da **valutare se la manutenzione della zona sta migliorando o peggiorando**.

**Descrizione.** L'utente consulta in ordine cronologico i cambi di stato di una zona, con data, stato precedente e nuovo, e causa principale, eventualmente per un periodo scelto.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US39-01 | Il sistema mostra in ordine cronologico i cambi di stato della zona con data, stato precedente, nuovo stato e causa principale. |
| AC-US39-02 | L'utente può limitare la consultazione a un periodo. |
| AC-US39-03 | Se lo stato non è mai cambiato dall'approvazione della zona, il sistema lo indica. |

**Flusso principale**
1. L'utente, nella scheda di una zona, chiede la storia degli stati.
2. Il sistema mostra i cambi di stato.
3. L'utente sceglie, se vuole, un periodo.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** utile per valutare nel tempo l'efficacia dei lavori e l'operato delle ditte.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-10 – Consigli di intervento

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-33 – Consultare i consigli di intervento di una zona | Conoscere lavori, scadenza, gravità e collocazione contrattuale proposti | US-40 – Ottenere proposte di intervento per una zona<br>US-41 – Consultare i consigli di intervento di una zona<br>US-42 – Sapere come un consiglio si colloca nel contratto |
| UC-34 – Consultare la motivazione di un consiglio | Vedere motivazione e dati di supporto | US-43 – Leggere la motivazione completa di un consiglio |

### US-40 – Ottenere proposte di intervento per una zona
**Collegamenti:** RF-10; UC-33  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-33 – Consultare i consigli di intervento di una zona

> Come **DEC**, voglio **che il sistema mi proponga per ogni zona quali lavori eseguire, entro quando e con quale gravità**, in modo da **pianificare gli interventi prima che i problemi diventino gravi**.

**Descrizione.** Il sistema genera per ogni zona proposte di intervento basate su meteo dei mesi precedenti, ultimi interventi e controlli, lavorazioni previste dal contratto, segnalazioni, tipologia e composizione della zona. Ogni proposta ha una motivazione in linguaggio comune. Il sistema non avvia nessuna azione senza la decisione del DEC.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US40-01 | Per ogni zona il sistema produce proposte di intervento, ciascuna con lavori da eseguire, data entro cui eseguirli e livello di gravità. |
| AC-US40-02 | Le proposte tengono conto di meteo dei mesi precedenti, data e tipo degli ultimi interventi e controlli, lavorazioni previste dal contratto, segnalazioni ricevute, tipologia e composizione della zona. |
| AC-US40-03 | Ogni proposta è accompagnata da una motivazione breve in linguaggio comune (la motivazione completa è trattata in US-43). |
| AC-US40-04 | Le proposte di una zona sono aggiornate quando cambiano i dati su cui si basano. |
| AC-US40-05 | Nessuna proposta produce effetti (interventi, ordini, solleciti) senza una decisione esplicita del DEC. |
| AC-US40-06 | Se le proposte non possono essere generate, il sistema lo segnala e le altre informazioni della zona restano consultabili. |

**Flusso principale**
1. Il sistema raccoglie i dati della zona.
2. Il sistema individua i lavori opportuni con scadenza e gravità.
3. Il sistema associa a ogni proposta la motivazione.
4. Il sistema rende disponibili le proposte nella scheda della zona.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è la funzionalità che distingue Treento da un semplice archivio: suggerisce che cosa fare, applicando il principio «il sistema propone, la persona decide».

**Note e aspetti da chiarire**
- Le regole con cui vengono generate le proposte appartengono ai deliverable successivi; nel D1 sono fissati solo i dati utilizzati e il risultato atteso.

---

### US-41 – Consultare i consigli di intervento di una zona
**Collegamenti:** RF-10, RF-08; UC-33  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-33 – Consultare i consigli di intervento di una zona

> Come **DEC o RUP**, voglio **vedere in apertura della scheda di una zona i consigli di intervento correnti**, in modo da **sapere subito che cosa il sistema suggerisce per quella zona**.

**Descrizione.** Aprendo la scheda di una zona l'utente trova per primi i consigli attivi, ciascuno con lavori, scadenza, gravità, collocazione contrattuale e motivazione breve. I consigli rimandati sono mostrati a parte. Il RUP può consultarli ma non decidere.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US41-01 | La scheda della zona mostra in apertura i consigli attivi con lavori, scadenza, gravità, collocazione contrattuale (US-42) e motivazione breve. |
| AC-US41-02 | I consigli rimandati sono mostrati separatamente, con data di riesame e motivazione del rinvio. |
| AC-US41-03 | Se non ci sono consigli, il sistema lo comunica e indica la prossima scadenza attesa dal calendario. |
| AC-US41-04 | Da ogni consiglio l'utente può aprire la motivazione completa (US-43). |
| AC-US41-05 | Il RUP può consultare i consigli, ma le decisioni sono disponibili solo al DEC (US-44…US-46). |

**Flusso principale**
1. L'utente apre la scheda di una zona.
2. Il sistema mostra i consigli attivi della zona.
3. Il sistema mostra separatamente i consigli rimandati.
4. L'utente seleziona un consiglio per approfondirlo.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** rende i consigli immediatamente visibili nel punto in cui il DEC decide come intervenire.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-42 – Sapere come un consiglio si colloca nel contratto
**Collegamenti:** RF-10, RF-17; UC-33  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-33 – Consultare i consigli di intervento di una zona

> Come **DEC**, voglio **sapere per ogni consiglio se il lavoro è una lavorazione a corpo già prevista, una lavorazione a misura da ordinare o un lavoro non previsto dal contratto**, in modo da **capire subito quale procedura seguire**.

**Descrizione.** Per ogni proposta il sistema individua, in base al lotto della zona e al tipo di lavoro, se il lavoro è già compreso nel contratto a corpo (da controllare o sollecitare), è una lavorazione a misura prevista (da ordinare) oppure non è previsto (richiede la decisione del RUP).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US42-01 | Ogni consiglio indica una delle tre collocazioni: lavorazione a corpo prevista dal contratto, lavorazione a misura prevista dal contratto, lavoro non previsto dal contratto. |
| AC-US42-02 | Per le lavorazioni previste il consiglio indica il contratto e la voce contrattuale di riferimento; per le lavorazioni a corpo indica anche la scadenza prevista. |
| AC-US42-03 | Se nessun contratto attivo sul lotto comprende il lavoro, il consiglio è classificato come lavoro non previsto dal contratto. |

**Flusso principale**
1. Il sistema genera un consiglio per una zona.
2. Il sistema confronta il lavoro con i contratti attivi sul lotto.
3. Il sistema indica la collocazione contrattuale del consiglio.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** evita al DEC di ordinare lavori già pagati a corpo o di ordinare lavori non previsti senza passare dal RUP.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-43 – Leggere la motivazione completa di un consiglio
**Collegamenti:** RF-10; UC-34  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-34 – Consultare la motivazione di un consiglio

> Come **DEC o RUP**, voglio **leggere la motivazione completa di un consiglio con i dati su cui si basa**, in modo da **seguirlo o contraddirlo con cognizione di causa**.

**Descrizione.** L'utente apre un consiglio e vede la motivazione completa in linguaggio comune e i dati di supporto, con il collegamento a ciascuno di essi.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US43-01 | Il sistema mostra la motivazione completa in linguaggio comune (es. «l'ultimo sfalcio risale a oltre due mesi fa, sono pervenute 3 segnalazioni di erba alta, il periodo è stato molto piovoso»). |
| AC-US43-02 | Il sistema mostra i dati di supporto: ultimi interventi e controlli, segnalazioni considerate, dati meteo del periodo, tempistiche del contratto o frequenza configurata e voce contrattuale. |
| AC-US43-03 | Dai dati di supporto l'utente può aprire il relativo intervento, controllo, segnalazione o contratto. |
| AC-US43-04 | Se un dato di supporto è stato modificato o archiviato, il sistema lo indica. |

**Flusso principale**
1. L'utente seleziona un consiglio e ne chiede la motivazione.
2. Il sistema mostra motivazione e dati di supporto.
3. L'utente apre, se vuole, uno dei dati collegati.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** la fiducia nei consigli dipende dalla possibilità di verificarne le ragioni.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-11 – Decisione sui consigli

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-35 – Decidere su un consiglio | Registrare una decisione sulla proposta | US-44 – Avviare i lavori a partire da un consiglio<br>US-45 – Rimandare un consiglio<br>US-46 – Dichiarare non necessario un intervento consigliato |
| UC-36 – Avviare i lavori da un consiglio | Dare seguito al consiglio secondo la sua collocazione contrattuale | US-44 – Avviare i lavori a partire da un consiglio |
| UC-37 – Rimandare un consiglio | Posticipare con motivazione e data di riesame | US-45 – Rimandare un consiglio |
| UC-38 – Dichiarare non necessario un intervento | Scartare il consiglio con motivazione | US-46 – Dichiarare non necessario un intervento consigliato |
| UC-39 – Valutare l'utilità di un consiglio | Esprimere un giudizio sul consiglio | US-47 – Valutare l'utilità di un consiglio |

Le User Story US-44…US-46 derivano dallo Use Case generale UC-35 e dalle sue specializzazioni. Per tutte valgono le regole comuni di UC-35: le decisioni sono disponibili solo al DEC; il sistema registra la proposta originaria e la decisione presa, con autore e data, anche quando la decisione si discosta dalla proposta; se il consiglio è stato aggiornato o è già stato deciso, il sistema lo segnala e mostra il consiglio aggiornato.

### US-44 – Avviare i lavori a partire da un consiglio
**Collegamenti:** RF-11, RF-16, RF-17; UC-35, UC-36  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-35 – Decidere su un consiglio; UC-36 – Avviare i lavori da un consiglio

> Come **DEC**, voglio **dare seguito a un consiglio avviando i lavori nel modo previsto dal contratto**, in modo da **trasformare rapidamente la proposta in un'azione concreta**.

**Descrizione.** Il DEC decide di avviare i lavori su un consiglio. Per una lavorazione a misura il sistema prepara la bozza dell'intervento da ordinare; per un lavoro non previsto dal contratto crea l'intervento e avvia la richiesta al RUP; per una lavorazione a corpo non crea un intervento ma mostra la lavorazione prevista, su cui il DEC può registrare un controllo o sollecitare la ditta.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US44-01 | Per un consiglio relativo a una lavorazione a misura il sistema crea un intervento «da ordinare» con zona, elementi, lavori, scadenza, segnalazioni, contratto e ditta già indicati, che il DEC può modificare prima della conferma. |
| AC-US44-02 | Per un consiglio relativo a un lavoro non previsto dal contratto il sistema crea l'intervento e avvia la richiesta di variante o di nuovo affidamento al RUP (RF-17). |
| AC-US44-03 | Per un consiglio relativo a una lavorazione a corpo il sistema non crea un nuovo intervento ma mostra la lavorazione prevista con la sua scadenza, su cui il DEC può registrare un controllo o inviare un sollecito. |
| AC-US44-04 | Se sulla zona esiste già un intervento aperto dello stesso tipo, il sistema lo segnala e propone di collegarvi il consiglio. |
| AC-US44-05 | La decisione «avviato» è registrata e collegata al consiglio e all'intervento o alla lavorazione corrispondente. |
| AC-US44-06 | Dopo la creazione di un intervento «da ordinare» il DEC può preparare subito l'ordine oppure in seguito. |

**Flusso principale**
1. Il DEC decide di avviare i lavori su un consiglio.
2. Il sistema propone l'azione coerente con la collocazione contrattuale.
3. Il DEC verifica i dati e conferma.
4. Il sistema crea l'intervento o mostra la lavorazione a corpo e registra la decisione.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** collega i consigli al lavoro operativo e assicura che ogni lavoro segua la procedura contrattuale corretta.

**Note e aspetti da chiarire**
- La creazione dell'intervento, l'ordine, la richiesta al RUP, il controllo e il sollecito sono descritti in US-67…US-89 (RF-16…RF-20).

---

### US-45 – Rimandare un consiglio
**Collegamenti:** RF-11; UC-35, UC-37  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-35 – Decidere su un consiglio; UC-37 – Rimandare un consiglio

> Come **DEC**, voglio **rimandare un consiglio indicando il motivo e quando riesaminarlo**, in modo da **posticipare un lavoro non urgente senza dimenticarlo**.

**Descrizione.** Il DEC indica motivazione e data di riesame; il sistema propone una data coerente con la scadenza consigliata e ripropone il consiglio alla data indicata.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US45-01 | Il sistema richiede motivazione e data di riesame e non registra la decisione se manca uno dei due dati. |
| AC-US45-02 | Il sistema propone una data di riesame coerente con la scadenza consigliata; se il DEC indica una data successiva alla scadenza, lo segnala e chiede conferma. |
| AC-US45-03 | Il consiglio rimandato non è più tra quelli in attesa di decisione e alla data di riesame il sistema lo ripropone. |
| AC-US45-04 | La decisione è registrata con autore, data, motivazione e data di riesame. |

**Flusso principale**
1. Il DEC decide di rimandare un consiglio.
2. Il DEC indica motivazione e data di riesame.
3. Il sistema registra la decisione e pianifica la riproposizione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** permette di gestire le priorità (ad esempio rinviare un lavoro in attesa di condizioni meteo favorevoli) mantenendone traccia.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-46 – Dichiarare non necessario un intervento consigliato
**Collegamenti:** RF-11; UC-35, UC-38  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-35 – Decidere su un consiglio; UC-38 – Dichiarare non necessario un intervento

> Come **DEC**, voglio **scartare un consiglio che ritengo non necessario indicandone il motivo**, in modo da **non vederlo più tra le cose da fare lasciando comunque traccia della scelta**.

**Descrizione.** Il DEC dichiara non necessario l'intervento consigliato con una motivazione. Se il lavoro è già stato eseguito fuori dal sistema, può registrarlo nello storico.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US46-01 | Il sistema richiede una motivazione e non procede senza di essa. |
| AC-US46-02 | Il consiglio dichiarato non necessario è rimosso da quelli attivi e non viene riproposto finché i dati della zona non cambiano in modo significativo. |
| AC-US46-03 | Se il DEC indica che il lavoro è già stato eseguito, il sistema propone di registrarlo nello storico con la relativa data. |
| AC-US46-04 | La decisione è registrata con autore, data e motivazione. |

**Flusso principale**
1. Il DEC decide che l'intervento consigliato non è necessario.
2. Il DEC indica la motivazione.
3. Il sistema registra la decisione e rimuove il consiglio da quelli attivi.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** mantiene pulito l'elenco dei consigli e documenta le scelte del DEC.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-47 – Valutare l'utilità di un consiglio
**Collegamenti:** RF-11, RF-21; UC-39  
**Epic:** D – Stato delle zone e assistenza intelligente  
**Attore:** DEC  
**Use Case di riferimento:** UC-39 – Valutare l'utilità di un consiglio

> Come **DEC**, voglio **esprimere un giudizio sull'utilità di un consiglio dopo averlo deciso**, in modo da **contribuire a misurare e migliorare nel tempo la qualità dei consigli**.

**Descrizione.** Dopo la decisione il sistema chiede al DEC se il consiglio è stato utile, con un commento facoltativo. Il giudizio può essere dato anche in seguito e alimenta l'indicatore di qualità dei consigli.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US47-01 | Dopo una decisione su un consiglio il sistema chiede al DEC un giudizio di utilità (utile, poco utile, non utile) con un commento facoltativo. |
| AC-US47-02 | Il DEC può saltare la valutazione ed esprimerla in seguito. |
| AC-US47-03 | Il giudizio è registrato con il consiglio ed è utilizzato per l'indicatore di qualità dei consigli (RF-21). |

**Flusso principale**
1. Il DEC prende una decisione su un consiglio.
2. Il sistema chiede il giudizio di utilità.
3. Il DEC esprime il giudizio o lo rimanda.
4. Il sistema registra il giudizio.

**Stima:** 1 SP · **Valore:** ★★☆☆☆ Basso  
**Motivazione del valore:** non serve al lavoro quotidiano, ma è necessaria per valutare se i consigli sono affidabili.

**Note e aspetti da chiarire**
- Nessuno.

---

# Epic E – Storico degli interventi

Requisiti RF-12…RF-13 · User Story US-48…US-54 · 25 SP

## RF-12 – Storico degli interventi

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-40 – Ricercare gli interventi nello storico | Trovare interventi per zona, lotto, ditta, contratto, periodo, tipologia con totali | US-48 – Ricercare gli interventi nello storico |
| UC-41 – Consultare il dettaglio di un intervento | Vedere dati, contratto, costi, controlli, solleciti, penali, foto e documenti | US-49 – Consultare il dettaglio di un intervento |
| UC-42 – Esportare lo storico | Ottenere i risultati in forma tabellare o come documento | US-50 – Esportare i risultati dello storico |
| UC-43 – Allegare documenti e fotografie a un intervento | Completare la documentazione (preventivi, fatture, foto) | US-51 – Allegare documenti e fotografie a un intervento |

### US-48 – Ricercare gli interventi nello storico
**Collegamenti:** RF-12, RNF-03; UC-40  
**Epic:** E – Storico degli interventi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-40 – Ricercare gli interventi nello storico

> Come **DEC o RUP**, voglio **cercare gli interventi passati per zona, lotto, ditta, contratto, periodo e tipologia e conoscerne i totali di spesa**, in modo da **ricostruire che cosa è stato fatto e quanto è costato**.

**Descrizione.** L'utente imposta uno o più filtri e il sistema mostra gli interventi corrispondenti con i dati principali e i totali di spesa preventivata e finale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US48-01 | L'utente può filtrare gli interventi per zona, lotto, ditta, contratto, periodo, tipologia di lavoro e stato, combinando più criteri, e cercare per parola chiave nelle note e descrizioni. |
| AC-US48-02 | Per ogni intervento trovato il sistema mostra zona, lotto, tipo di lavoro, contratto e modalità (a corpo, a misura, non previsto dal contratto), ditta, date, costo preventivato e finale quando applicabile, stato. |
| AC-US48-03 | Il sistema mostra i totali di spesa preventivata e finale degli interventi trovati. |
| AC-US48-04 | Se nessun intervento corrisponde, il sistema lo comunica e propone di modificare i filtri. |
| AC-US48-05 | La ricerca restituisce i risultati entro 2 secondi per almeno il 95% delle richieste (RNF-03). |

**Flusso principale**
1. L'utente accede allo storico degli interventi.
2. L'utente imposta i filtri.
3. Il sistema mostra gli interventi corrispondenti e i totali di spesa.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** oggi queste informazioni sono sparse e difficili da ricostruire; lo storico è indispensabile per la rendicontazione e per le contestazioni con le ditte.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-49 – Consultare il dettaglio di un intervento
**Collegamenti:** RF-12, RF-19; UC-41  
**Epic:** E – Storico degli interventi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-41 – Consultare il dettaglio di un intervento

> Come **DEC o RUP**, voglio **vedere in un'unica scheda tutte le informazioni di un intervento**, in modo da **conoscerne la storia completa, dall'ordine al controllo**.

**Descrizione.** La scheda dell'intervento riunisce dati, contratto, ditta, date, costi, stato con la sua cronologia, controlli, solleciti, penali, fotografie, documenti, segnalazioni e consiglio collegati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US49-01 | Il sistema mostra zona ed elementi coinvolti, tipo di lavoro, contratto e modalità, ditta, date di inizio e fine, scadenza, costo preventivato e finale quando applicabile, stato e cronologia degli stati. |
| AC-US49-02 | Il sistema mostra controlli con esito, solleciti, penali, fotografie prima e dopo, documenti allegati, note, segnalazioni e consiglio collegati, DEC che ha disposto il lavoro ed eventuale decisione del RUP. |
| AC-US49-03 | Dalla scheda l'utente può aprire documenti, fotografie e corrispondenza con la ditta; se un allegato non è disponibile, il sistema lo segnala. |
| AC-US49-04 | Per gli interventi importati dallo storico precedente il sistema indica l'origine dei dati e i campi non disponibili. |

**Flusso principale**
1. L'utente seleziona un intervento dallo storico, dalla scheda di una zona, dalla dashboard o da una notifica.
2. Il sistema mostra la scheda dell'intervento.
3. L'utente apre, se vuole, documenti, fotografie o corrispondenza.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** riunisce in un solo punto informazioni oggi distribuite tra email, fogli di calcolo e gestionale.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-50 – Esportare i risultati dello storico
**Collegamenti:** RF-12; UC-42  
**Epic:** E – Storico degli interventi  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-42 – Esportare lo storico

> Come **DEC o RUP**, voglio **esportare i risultati di una ricerca nello storico come tabella o come documento di riepilogo**, in modo da **usarli per la rendicontazione dei contratti o per un riepilogo da condividere**.

**Descrizione.** L'utente esporta gli interventi trovati, con i filtri applicati e i totali di spesa, nella forma scelta.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US50-01 | L'utente può esportare i risultati di una ricerca in forma tabellare oppure come documento di riepilogo. |
| AC-US50-02 | Il file contiene gli interventi trovati, i filtri applicati e i totali di spesa. |
| AC-US50-03 | Se l'elenco è vuoto, il sistema non genera il file e lo segnala. |
| AC-US50-04 | L'esportazione è registrata nel registro delle azioni. |

**Flusso principale**
1. L'utente, dopo una ricerca, richiede l'esportazione.
2. L'utente sceglie la forma.
3. Il sistema genera il file e lo rende disponibile.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita di ricopiare a mano i dati per rendiconti e comunicazioni.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-51 – Allegare documenti e fotografie a un intervento
**Collegamenti:** RF-12, RF-20; UC-43  
**Epic:** E – Storico degli interventi  
**Attore:** DEC  
**Use Case di riferimento:** UC-43 – Allegare documenti e fotografie a un intervento

> Come **DEC**, voglio **allegare a un intervento preventivi, fatture e fotografie prima e dopo il lavoro**, in modo da **conservare la documentazione completa del lavoro svolto**.

**Descrizione.** Il DEC allega un file indicandone il tipo. Se allega una fattura, il sistema propone di aggiornare il costo finale dell'intervento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US51-01 | Il DEC può allegare a un intervento file PDF indicandone il tipo: preventivo, fattura, foto prima, foto dopo o altro documento. |
| AC-US51-02 | Il sistema accetta solo file PDF di dimensione non superiore a 10 MB e rifiuta gli altri indicandone il motivo. |
| AC-US51-03 | Ogni allegato è associato all'intervento con tipo, data e autore del caricamento. |
| AC-US51-04 | Allegando una fattura il sistema propone di aggiornare il costo finale dell'intervento. |

**Flusso principale**
1. Il DEC, dalla scheda di un intervento, richiede di allegare un file.
2. Il DEC indica tipo e file.
3. Il sistema verifica il file, lo associa all'intervento e registra l'operazione.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** le fotografie e i documenti sono le prove dell'esecuzione dei lavori, utili nei controlli e nelle contestazioni.

**Note e aspetti da chiarire**
- Decisione del team: sono ammessi solo file PDF fino a 10 MB; anche le fotografie vanno quindi allegate in un PDF (GAP-08).

---

## RF-13 – Importazione dei dati storici

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-44 – Importare i dati storici | Caricare i lavori e i controlli passati nel formato dello storico | US-52 – Preparare l'importazione dello storico dal gestionale<br>US-53 – Consolidare lo storico importato |
| UC-45 – Correggere i record non associati | Associare o normalizzare i record problematici | US-54 – Correggere i record non associati durante l'importazione |

### US-52 – Preparare l'importazione dello storico dal gestionale
**Collegamenti:** RF-13; UC-44  
**Epic:** E – Storico degli interventi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-44 – Importare i dati storici

> Come **amministratore**, voglio **caricare il file esportato dal gestionale del Comune e far riconoscere al sistema i lavori, i controlli e le zone a cui si riferiscono**, in modo da **verificare che cosa verrà importato prima di modificare lo storico**.

**Descrizione.** Dopo l'approvazione delle zone, l'amministratore carica il file esportato dal gestionale (es. storico di giochi e alberi), quando è utile alla gestione delle zone. Il sistema propone la corrispondenza tra le colonne del file e i campi dello storico, normalizza i record e propone per ciascuno la zona e, quando possibile, l'elemento. Lo storico non viene modificato finché l'importazione non è confermata (US-53).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US52-01 | Il sistema verifica il formato del file (CSV o Excel) e rifiuta un file non leggibile indicandone il motivo. |
| AC-US52-02 | Il sistema propone la corrispondenza tra le colonne del file e i campi dello storico, che l'amministratore può correggere. |
| AC-US52-03 | Il sistema normalizza date, importi, tipologie di lavoro e nomi delle ditte. |
| AC-US52-04 | Il sistema propone per ogni record la zona e, quando possibile, l'elemento, in base alla posizione o alle indicazioni testuali di luogo. |
| AC-US52-05 | Il sistema mostra il riepilogo dei record associati, incerti e non associati o non validi. |
| AC-US52-06 | I record già presenti nello storico sono segnalati come duplicati e non vengono importati salvo conferma. |
| AC-US52-07 | Finché l'amministratore non conferma il consolidamento, lo storico non viene modificato. |

**Flusso principale**
1. L'amministratore fornisce il file esportato dal gestionale.
2. Il sistema propone la corrispondenza dei campi e l'amministratore la conferma.
3. Il sistema normalizza i record e propone zona ed elemento.
4. Il sistema mostra il riepilogo dei record.

**Stima:** 5 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** lo storico è disponibile solo per una parte degli elementi (giochi e alberi, CLAR-06); è utile ma non indispensabile all'avvio del sistema.

**Note e aspetti da chiarire**
- Il team assume che i file del gestionale siano esportati in formato CSV o Excel; il formato andrà confermato con i servizi informatici del Comune (CLAR-10, GAP-04).

---

### US-53 – Consolidare lo storico importato
**Collegamenti:** RF-13, RF-12, RF-09; UC-44  
**Epic:** E – Storico degli interventi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-44 – Importare i dati storici

> Come **amministratore**, voglio **confermare l'importazione dei record verificati**, in modo che **le zone partano con uno storico e uno stato più affidabili**.

**Descrizione.** Dopo aver verificato il riepilogo (US-52) ed eventualmente corretto i record problematici (US-54), l'amministratore conferma il consolidamento: i record associati entrano nello storico e lo stato delle zone interessate viene ricalcolato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US53-01 | Alla conferma i record associati sono inseriti nello storico come lavori e controlli, collegati alle zone e, quando possibile, agli elementi. |
| AC-US53-02 | I record incerti o non associati restano esclusi finché non vengono corretti (US-54). |
| AC-US53-03 | Dopo il consolidamento lo stato delle zone interessate è ricalcolato. |
| AC-US53-04 | Gli interventi importati riportano l'origine dei dati e i campi non disponibili. |
| AC-US53-05 | Se il consolidamento non riesce, l'intera importazione è annullata e lo storico resta invariato. |
| AC-US53-06 | L'importazione è registrata nel registro delle azioni. |

**Flusso principale**
1. L'amministratore verifica il riepilogo dei record.
2. L'amministratore conferma il consolidamento.
3. Il sistema inserisce i record nello storico.
4. Il sistema ricalcola lo stato delle zone e registra l'importazione.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** con lo storico importato una parte delle zone può uscire subito dallo stato grigio.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-54 – Correggere i record non associati durante l'importazione
**Collegamenti:** RF-13; UC-45  
**Epic:** E – Storico degli interventi  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-45 – Correggere i record non associati

> Come **amministratore**, voglio **correggere o scartare i record che il sistema non è riuscito ad associare a una zona**, in modo da **importare il maggior numero possibile di dati corretti**.

**Descrizione.** Prima del consolidamento l'amministratore esamina i record incerti o non associati, sceglie la zona corretta o corregge i campi non validi, oppure li scarta con una motivazione.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US54-01 | Per ogni record da correggere il sistema mostra il testo originale, l'eventuale zona proposta e il problema riscontrato. |
| AC-US54-02 | L'amministratore può scegliere la zona corretta e correggere i campi non validi; il sistema segna il record come pronto solo se è valido. |
| AC-US54-03 | L'amministratore può applicare la stessa zona a tutti i record con la stessa descrizione di luogo. |
| AC-US54-04 | L'amministratore può scartare un record indicandone il motivo; i record scartati sono esclusi dall'importazione. |

**Flusso principale**
1. L'amministratore apre l'elenco dei record da correggere.
2. L'amministratore corregge o scarta ogni record.
3. Il sistema valida i record corretti.
4. L'amministratore torna al consolidamento (US-53).

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** i dati del gestionale hanno spesso indicazioni di luogo testuali; senza correzione molti record andrebbero persi.

**Note e aspetti da chiarire**
- Nessuno.

---

# Epic F – Segnalazioni

Requisiti RF-14…RF-15 · User Story US-55…US-66 · 36 SP

## RF-14 – Acquisizione delle segnalazioni

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-46 – Acquisire le segnalazioni | Ricevere ogni 2 giorni le segnalazioni sul verde | US-55 – Ricevere periodicamente le segnalazioni dei cittadini<br>US-56 – Avere le segnalazioni già associate e classificate<br>US-57 – Collegare automaticamente le segnalazioni ai lavori già programmati<br>US-65 – Essere avvisato subito di un'emergenza |
| UC-47 – Richiedere un'acquisizione immediata | Aggiornare le segnalazioni fuori dal ciclo | US-58 – Richiedere un'acquisizione immediata delle segnalazioni |

### US-55 – Ricevere periodicamente le segnalazioni dei cittadini
**Collegamenti:** RF-14, RNF-09; UC-46  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-46 – Acquisire le segnalazioni

> Come **DEC**, voglio **che le segnalazioni dei cittadini sul verde arrivino automaticamente in Treento dal portale del Comune**, in modo da **non doverle cercare e ricopiare a mano**.

**Descrizione.** Ogni 2 giorni il sistema acquisisce dal portale delle segnalazioni quelle pervenute dall'ultima acquisizione, seleziona quelle sul verde e ne conserva solo testo, fotografia, posizione e data, senza i dati del segnalante.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US55-01 | Il sistema acquisisce dal portale le segnalazioni pervenute dall'ultima acquisizione con il periodo configurato, inizialmente di 2 giorni e mai superiore a 7 giorni (CLAR-04). |
| AC-US55-02 | Il sistema conserva solo le segnalazioni relative al verde. |
| AC-US55-03 | Per ogni segnalazione il sistema conserva solo testo, eventuale fotografia, posizione e data e non acquisisce i dati identificativi del segnalante (RNF-09). |
| AC-US55-04 | Le nuove segnalazioni entrano nello stato «nuova» e il DEC riceve una notifica con il loro numero. |
| AC-US55-05 | Una segnalazione incompleta o non interpretabile è acquisita come «da classificare» e segnalata al DEC. |
| AC-US55-06 | Se il portale non è raggiungibile, il sistema ritenta; se l'errore persiste avvisa il DEC e l'amministratore, e l'acquisizione successiva recupera tutte le segnalazioni non ancora acquisite. |
| AC-US55-07 | Ogni acquisizione è registrata con il numero di segnalazioni acquisite. |

**Flusso principale**
1. Allo scadere del periodo il sistema richiede al portale le nuove segnalazioni.
2. Il portale restituisce le segnalazioni.
3. Il sistema seleziona quelle sul verde e ne conserva i soli dati utili.
4. Il sistema registra l'acquisizione e notifica il DEC.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** le segnalazioni sono una fonte primaria sullo stato reale del verde e oggi richiedono una consultazione manuale del portale.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-56 – Avere le segnalazioni già associate e classificate
**Collegamenti:** RF-15; UC-46  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-46 – Acquisire le segnalazioni

> Come **DEC**, voglio **che ogni segnalazione acquisita sia già associata alla zona, classificata per tipologia e urgenza e raggruppata con quelle sullo stesso problema**, in modo da **capire subito di che cosa si tratta e non gestire due volte lo stesso problema**.

**Descrizione.** Per ogni segnalazione acquisita il sistema individua la zona e, se possibile, l'elemento dalla posizione, stima tipologia e urgenza e riconosce le segnalazioni che riguardano lo stesso problema. Dopo la classificazione lo stato delle zone interessate è aggiornato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US56-01 | Ogni segnalazione è associata alla zona in cui ricade la sua posizione e, se possibile, all'elemento interessato. |
| AC-US56-02 | Una segnalazione la cui posizione non ricade in alcuna zona resta senza zona ed è evidenziata al DEC per l'associazione manuale. |
| AC-US56-03 | Per ogni segnalazione il sistema stima tipologia e urgenza. |
| AC-US56-04 | Le segnalazioni che riguardano lo stesso problema sono raggruppate e il sistema indica il motivo del raggruppamento. |
| AC-US56-05 | Dopo la classificazione il sistema aggiorna lo stato delle zone interessate. |

**Flusso principale**
1. Il sistema acquisisce nuove segnalazioni (US-55).
2. Il sistema associa ciascuna alla zona e all'elemento.
3. Il sistema stima tipologia e urgenza e raggruppa i duplicati.
4. Il sistema aggiorna lo stato delle zone.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** riduce il lavoro di smistamento e fa emergere i problemi segnalati da più cittadini.

**Note e aspetti da chiarire**
- La correzione della classificazione da parte del DEC è trattata in US-61.

---

### US-57 – Collegare automaticamente le segnalazioni ai lavori già programmati
**Collegamenti:** RF-15, RF-09; UC-46, UC-30  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-46 – Acquisire le segnalazioni; UC-30 – Aggiornare lo stato delle zone

> Come **DEC**, voglio **che una segnalazione su un problema già coperto da un lavoro programmato venga collegata a quel lavoro senza peggiorare lo stato della zona**, in modo da **non creare interventi doppi né allarmi inutili** («la programmazione prevale»).

**Descrizione.** Se una segnalazione riguarda un problema già coperto da un intervento programmato o da una lavorazione a corpo prevista entro l'intervallo configurato, il sistema la collega a quel lavoro e non la considera nel peggioramento dello stato della zona. La regola non si applica alle emergenze.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US57-01 | Una segnalazione relativa a un problema coperto da un intervento programmato o da una lavorazione a corpo prevista entro l'intervallo configurato (inizialmente 7 giorni) è collegata automaticamente a quel lavoro e passa a «collegata a un intervento». |
| AC-US57-02 | Le segnalazioni collegate in questo modo non generano nuovi interventi né peggiorano lo stato della zona. |
| AC-US57-03 | Il DEC vede a quale lavoro è stata collegata la segnalazione e può modificare il collegamento (US-63). |
| AC-US57-04 | La regola non si applica alle segnalazioni classificate come emergenza (US-65). |

**Flusso principale**
1. Il sistema classifica una nuova segnalazione (US-56).
2. Il sistema cerca interventi programmati e lavorazioni a corpo previste sulla stessa zona per lo stesso problema.
3. Se ne trova uno entro l'intervallo configurato, collega la segnalazione al lavoro.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** evita, ad esempio, che le segnalazioni di erba alta pochi giorni prima dello sfalcio previsto dal contratto facciano diventare rossa la zona.

**Note e aspetti da chiarire**
- Intervallo deciso dal team: 7 giorni, configurabile dall'amministratore (RF-24, GAP-07).

---

### US-58 – Richiedere un'acquisizione immediata delle segnalazioni
**Collegamenti:** RF-14; UC-47  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-47 – Richiedere un'acquisizione immediata

> Come **DEC**, voglio **acquisire subito le nuove segnalazioni senza attendere il ciclo periodico**, in modo da **avere un quadro aggiornato dopo un evento come un temporale**.

**Descrizione.** Il DEC richiede un'acquisizione fuori ciclo; il sistema la esegue con le stesse regole di quella periodica e il ciclo riparte da quel momento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US58-01 | Il DEC può richiedere un'acquisizione immediata; il sistema mostra la data dell'ultima acquisizione e chiede conferma. |
| AC-US58-02 | L'acquisizione immediata segue le stesse regole di quella periodica (US-55, US-56, US-57). |
| AC-US58-03 | Al termine il sistema mostra il numero di nuove segnalazioni ed evidenzia le eventuali emergenze. |
| AC-US58-04 | Il ciclo periodico riparte dalla data dell'acquisizione immediata. |
| AC-US58-05 | Se è già in corso un'acquisizione, il sistema lo comunica e non ne avvia un'altra. |

**Flusso principale**
1. Il DEC richiede un'acquisizione immediata.
2. Il sistema mostra la data dell'ultima acquisizione e chiede conferma.
3. Il DEC conferma.
4. Il sistema esegue l'acquisizione e mostra il risultato.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** con un ciclo di 2 giorni serve un modo per anticipare l'acquisizione nei momenti critici.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-15 – Gestione e classificazione delle segnalazioni

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-48 – Consultare le segnalazioni | Vedere segnalazioni per zona, stato, tipologia, urgenza | US-59 – Consultare le segnalazioni |
| UC-49 – Prendere in carico una segnalazione | Indicare che la segnalazione è in gestione | US-60 – Prendere in carico una segnalazione |
| UC-50 – Correggere la classificazione di una segnalazione | Modificare zona, tipologia o urgenza stimate | US-61 – Correggere la classificazione di una segnalazione |
| UC-51 – Gestire un gruppo di segnalazioni duplicate | Confermare, separare o unire segnalazioni sullo stesso problema | US-62 – Gestire le segnalazioni duplicate |
| UC-52 – Collegare una segnalazione a un intervento | Associare la segnalazione al lavoro o alla lavorazione a corpo che la risolve | US-63 – Collegare una segnalazione al lavoro che la risolve |
| UC-53 – Chiudere una segnalazione | Concludere la gestione della segnalazione | US-64 – Chiudere una segnalazione |
| UC-54 – Gestire un'emergenza | Valutare l'emergenza e decidere come intervenire | US-66 – Gestire un'emergenza |

### US-59 – Consultare le segnalazioni
**Collegamenti:** RF-15, RNF-09; UC-48  
**Epic:** F – Segnalazioni  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-48 – Consultare le segnalazioni

> Come **DEC o RUP**, voglio **consultare le segnalazioni dei cittadini filtrandole per zona, stato, tipologia, urgenza e periodo**, in modo da **sapere quali problemi vengono segnalati, dove e con quale urgenza**.

**Descrizione.** L'elenco delle segnalazioni mostra i dati principali con stato e gruppi di duplicati; le emergenze sono in evidenza. Il dettaglio mostra testo, fotografia, posizione, classificazione, segnalazioni dello stesso gruppo e interventi collegati, senza dati del segnalante.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US59-01 | Il sistema mostra le segnalazioni con data, zona, tipologia stimata, urgenza, stato (nuova, presa in carico, collegata a un intervento, chiusa) e indicazione dei gruppi di duplicati; le emergenze sono in evidenza. |
| AC-US59-02 | L'utente può filtrare le segnalazioni per zona, stato, tipologia, urgenza e periodo. |
| AC-US59-03 | Il dettaglio di una segnalazione mostra testo, fotografia, posizione sulla mappa, data, classificazione, segnalazioni dello stesso gruppo e interventi collegati. |
| AC-US59-04 | Il sistema non mostra dati del segnalante, perché non vengono acquisiti. |
| AC-US59-05 | Per il RUP le operazioni di gestione delle segnalazioni non sono disponibili. |

**Flusso principale**
1. L'utente accede all'elenco delle segnalazioni.
2. L'utente imposta, se vuole, i filtri.
3. L'utente seleziona una segnalazione.
4. Il sistema ne mostra il dettaglio.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** è il punto di partenza della gestione delle segnalazioni per il DEC e di controllo per il RUP.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-60 – Prendere in carico una segnalazione
**Collegamenti:** RF-15, RF-21; UC-49  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-49 – Prendere in carico una segnalazione

> Come **DEC**, voglio **indicare che sto gestendo una segnalazione**, in modo che **sia chiaro che il problema è stato visto e da quando**.

**Descrizione.** Il DEC prende in carico una o più segnalazioni nuove; lo stato si applica all'intero gruppo di duplicati e la data concorre al calcolo del tempo di risposta.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US60-01 | Il DEC può prendere in carico una segnalazione in stato «nuova», che passa a «presa in carico» con data e autore. |
| AC-US60-02 | La presa in carico si applica a tutte le segnalazioni dello stesso gruppo di duplicati. |
| AC-US60-03 | Il DEC può prendere in carico più segnalazioni insieme. |
| AC-US60-04 | Se la segnalazione è già presa in carico, il sistema indica da chi e quando. |
| AC-US60-05 | Dopo la presa in carico il sistema propone di collegare la segnalazione a un intervento esistente o di crearne uno nuovo. |

**Flusso principale**
1. Il DEC seleziona una o più segnalazioni nuove.
2. Il DEC le prende in carico.
3. Il sistema aggiorna lo stato e registra data e autore.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** permette di distinguere i problemi non ancora visti da quelli in gestione e misura il tempo di risposta.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-61 – Correggere la classificazione di una segnalazione
**Collegamenti:** RF-15, RF-09; UC-50  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-50 – Correggere la classificazione di una segnalazione

> Come **DEC**, voglio **correggere zona, elemento, tipologia o urgenza stimati dal sistema per una segnalazione**, in modo che **la segnalazione sia gestita correttamente e concorra allo stato della zona giusta**.

**Descrizione.** Il DEC corregge la classificazione automatica. Il sistema conserva anche quella proposta, ricalcola lo stato delle zone interessate e, se l'urgenza diventa «emergenza», contrassegna l'elemento come in emergenza.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US61-01 | Il DEC può modificare zona, elemento, tipologia e urgenza di una segnalazione non chiusa. |
| AC-US61-02 | Il sistema conserva la classificazione proposta originariamente insieme a quella corretta. |
| AC-US61-03 | Dopo la correzione il sistema ricalcola lo stato delle zone interessate. |
| AC-US61-04 | Se la posizione della segnalazione non è compatibile con la zona scelta, il sistema chiede conferma. |
| AC-US61-05 | Se il DEC imposta l'urgenza a «emergenza», il sistema contrassegna l'elemento o la posizione come in emergenza e propone di gestirla (US-66). |
| AC-US61-06 | Se il DEC indica che la segnalazione non riguarda il verde, il sistema propone di chiuderla (US-64). |

**Flusso principale**
1. Il DEC richiede di modificare la classificazione di una segnalazione.
2. Il DEC modifica i valori e conferma.
3. Il sistema salva la classificazione, ricalcola lo stato e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** la classificazione automatica può sbagliare; la correzione evita errori nello stato e nella priorità.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-62 – Gestire le segnalazioni duplicate
**Collegamenti:** RF-15; UC-51  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-51 – Gestire un gruppo di segnalazioni duplicate

> Come **DEC**, voglio **confermare, separare o creare gruppi di segnalazioni che riguardano lo stesso problema**, in modo da **gestire una sola volta un problema segnalato da più cittadini**.

**Descrizione.** Il DEC esamina un gruppo proposto dal sistema e lo conferma, ne esclude alcune segnalazioni oppure raggruppa manualmente segnalazioni non riconosciute come duplicate. Le segnalazioni del gruppo condividono stato e interventi collegati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US62-01 | Per ogni gruppo il sistema mostra le segnalazioni con testo, foto e posizione e il motivo del raggruppamento. |
| AC-US62-02 | Il DEC può confermare il gruppo; da quel momento le segnalazioni del gruppo condividono stato e interventi collegati. |
| AC-US62-03 | Il DEC può escludere una o più segnalazioni dal gruppo, che diventano indipendenti. |
| AC-US62-04 | Il DEC può raggruppare manualmente più segnalazioni riferite allo stesso problema. |
| AC-US62-05 | Se le segnalazioni da raggruppare sono collegate a interventi diversi, il sistema chiede quale intervento mantenere. |

**Flusso principale**
1. Il DEC apre un gruppo di segnalazioni.
2. Il sistema mostra le segnalazioni e il motivo del raggruppamento.
3. Il DEC conferma o modifica il gruppo.
4. Il sistema registra il gruppo.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** dopo eventi diffusi (es. un temporale) molti cittadini segnalano lo stesso problema; raggrupparli evita lavoro doppio.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-63 – Collegare una segnalazione al lavoro che la risolve
**Collegamenti:** RF-15, RF-16, RF-21; UC-52  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-52 – Collegare una segnalazione a un intervento

> Come **DEC**, voglio **collegare una segnalazione all'intervento o alla lavorazione a corpo che la risolve**, in modo da **sapere come verrà risolto il problema e chiudere la segnalazione quando il lavoro è verificato**.

**Descrizione.** Il DEC collega la segnalazione (o il suo gruppo) a un intervento aperto o programmato o a una lavorazione a corpo prevista sulla stessa zona; se non ce n'è uno adatto, può crearne uno nuovo.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US63-01 | Il sistema mostra gli interventi aperti o programmati e le lavorazioni a corpo previste sulla stessa zona, a partire da quelli dello stesso tipo. |
| AC-US63-02 | Dopo il collegamento la segnalazione (o il gruppo) passa a «collegata a un intervento», anche quando il lavoro è una lavorazione a corpo. |
| AC-US63-03 | Se non esiste un lavoro adatto, il DEC può creare un nuovo intervento con la segnalazione già indicata (RF-16). |
| AC-US63-04 | Se l'intervento scelto non è più aperto, il sistema lo segnala e non esegue il collegamento. |
| AC-US63-05 | Il collegamento è registrato nel registro delle azioni. |

**Flusso principale**
1. Il DEC richiede di collegare la segnalazione a un lavoro.
2. Il sistema mostra i lavori aperti e previsti sulla zona.
3. Il DEC sceglie il lavoro e conferma.
4. Il sistema collega la segnalazione e ne aggiorna lo stato.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** collega i problemi segnalati ai lavori, permettendo di misurare il tempo di risoluzione.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-64 – Chiudere una segnalazione
**Collegamenti:** RF-15, RF-21; UC-53  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-53 – Chiudere una segnalazione

> Come **DEC**, voglio **chiudere una segnalazione indicando il motivo**, in modo da **concluderne la gestione e mantenere aggiornato lo stato della zona**.

**Descrizione.** Il DEC chiude una segnalazione (o il suo gruppo) scegliendo il motivo. Quando il lavoro collegato riceve un controllo con esito positivo, il sistema propone di chiudere le segnalazioni collegate.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US64-01 | Il DEC può chiudere una segnalazione indicando il motivo (risolta da intervento, non pertinente, già risolta, duplicata) e una nota facoltativa. |
| AC-US64-02 | Se il DEC sceglie «risolta da intervento» ma il lavoro collegato non ha ancora un controllo con esito positivo, il sistema lo segnala e chiede conferma. |
| AC-US64-03 | Quando un intervento o una lavorazione a corpo collegati ricevono un controllo con esito positivo o positivo con riserva, il sistema propone di chiudere le segnalazioni collegate come «risolta da intervento». |
| AC-US64-04 | La chiusura si applica a tutto il gruppo di duplicati, è registrata con data e motivo e comporta il ricalcolo dello stato della zona. |

**Flusso principale**
1. Il DEC richiede la chiusura di una segnalazione.
2. Il DEC sceglie il motivo.
3. Il sistema chiude la segnalazione, ricalcola lo stato della zona e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** senza la chiusura le segnalazioni già risolte peggiorerebbero lo stato delle zone e falserebbero il tempo di risposta.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-65 – Essere avvisato subito di un'emergenza
**Collegamenti:** RF-15, RF-07, RF-23; UC-46  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-46 – Acquisire le segnalazioni

> Come **DEC**, voglio **essere avvisato immediatamente quando una segnalazione riguarda un'emergenza, come un albero pericolante o un ramo caduto sulla strada**, in modo da **intervenire subito per la sicurezza delle persone**.

**Descrizione.** Appena una segnalazione è classificata come emergenza, il sistema la notifica al DEC con priorità alta e contrassegna come in emergenza l'elemento interessato o, se non è identificabile, la posizione segnalata. Lo stato della zona non cambia: è il DEC a decidere come intervenire.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US65-01 | Appena acquisita, una segnalazione classificata come emergenza è notificata al DEC con priorità alta. |
| AC-US65-02 | Il sistema contrassegna come in emergenza l'elemento interessato oppure, se l'elemento non è identificabile, la posizione indicata nella segnalazione. |
| AC-US65-03 | L'elemento o la posizione in emergenza è evidenziato in rosso con il simbolo di emergenza sulla mappa (US-28). |
| AC-US65-04 | L'emergenza non modifica automaticamente lo stato della zona. |

**Flusso principale**
1. Il sistema classifica una segnalazione come emergenza.
2. Il sistema contrassegna l'elemento o la posizione in emergenza.
3. Il sistema notifica subito il DEC con priorità alta.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** riguarda la sicurezza pubblica: un'emergenza non può attendere la consultazione ordinaria delle segnalazioni.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-66 – Gestire un'emergenza
**Collegamenti:** RF-15, RF-16, RF-07; UC-54  
**Epic:** F – Segnalazioni  
**Attore:** DEC  
**Use Case di riferimento:** UC-54 – Gestire un'emergenza

> Come **DEC**, voglio **valutare un'emergenza segnalata e decidere se intervenire con urgenza o chiuderla**, in modo da **mettere in sicurezza la situazione e lasciare traccia di ogni decisione**.

**Descrizione.** A partire dalla notifica o dalla mappa, il DEC consulta l'emergenza e la prende in carico. Può creare un intervento urgente, collegarla a un intervento già aperto sull'elemento oppure, se l'emergenza non è confermata, chiuderla o riclassificarla come segnalazione ordinaria.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US66-01 | Il sistema mostra l'emergenza con testo, foto, posizione, elemento interessato, segnalazioni dello stesso gruppo e interventi già aperti sull'elemento. |
| AC-US66-02 | Il DEC può prendere in carico l'emergenza; se è già presa in carico da un altro DEC, il sistema indica chi la sta gestendo. |
| AC-US66-03 | Il DEC può creare un intervento urgente collegato all'emergenza (RF-16) oppure collegarla a un intervento già aperto sull'elemento. |
| AC-US66-04 | L'evidenza dell'emergenza sulla mappa resta finché l'intervento collegato non è chiuso o l'emergenza non è chiusa. |
| AC-US66-05 | Se l'emergenza non è confermata, il DEC può chiuderla indicando il motivo oppure riclassificarla come segnalazione ordinaria; il sistema rimuove l'evidenza sulla mappa. |
| AC-US66-06 | Ogni decisione sull'emergenza è registrata e lo stato della zona non è modificato automaticamente. |

**Flusso principale**
1. Il DEC apre l'emergenza dalla notifica o dalla mappa.
2. Il DEC la prende in carico.
3. Il DEC decide di intervenire con un intervento urgente.
4. Il sistema collega l'intervento all'emergenza e la mantiene evidenziata fino alla chiusura.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** completa la gestione delle emergenze: il DEC decide in modo rapido e documentato.

**Note e aspetti da chiarire**
- La creazione dell'intervento urgente è descritta in US-69 (RF-16).

---

## Riepilogo delle User Story – RF-09…RF-15

| ID | User Story | Attore | Use Case di riferimento | SP | Valore | Motivazione |
|---|---|---|---|---|---|---|
| US-34 | Conoscere lo stato di ogni zona | DEC | UC-30 | 5 | ★★★★★ Molto alto | Lo stato delle zone è il cuore di Treento: senza di esso mappa, elenco e dashboard non indicano le priorità. |
| US-35 | Avere lo stato delle zone sempre aggiornato | DEC | UC-30 | 3 | ★★★★☆ Alto | Uno stato non aggiornato porterebbe a decisioni sbagliate; l'aggiornamento automatico evita al DEC di doverlo richiedere. |
| US-36 | Riconoscere le zone con dati insufficienti | DEC | UC-30 | 2 | ★★★★☆ Alto | Lo storico è disponibile solo per una parte degli elementi (CLAR-06): molte zone partiranno senza dati e non devono apparire «in ordine» per errore. |
| US-37 | Tenere conto del meteo nello stato delle zone | DEC | UC-30 | 3 | ★★★★☆ Alto | Il meteo cambia rapidamente le esigenze del verde (es. crescita dell'erba dopo piogge, rischio di caduta rami con vento forte). |
| US-38 | Capire perché una zona ha un certo stato | DEC, RUP | UC-31 | 2 | ★★★★☆ Alto | Rende trasparente il calcolo e aiuta il DEC a decidere quali azioni migliorano lo stato. |
| US-39 | Consultare la storia degli stati di una zona | DEC, RUP | UC-32 | 2 | ★★★☆☆ Medio | Utile per valutare nel tempo l'efficacia dei lavori e l'operato delle ditte. |
| US-40 | Ottenere proposte di intervento per una zona | DEC | UC-33 | 5 | ★★★★★ Molto alto | È la funzionalità che distingue Treento da un semplice archivio: suggerisce che cosa fare, applicando il principio «il sistema propone, la persona decide». |
| US-41 | Consultare i consigli di intervento di una zona | DEC, RUP | UC-33 | 3 | ★★★★☆ Alto | Rende i consigli immediatamente visibili nel punto in cui il DEC decide come intervenire. |
| US-42 | Sapere come un consiglio si colloca nel contratto | DEC | UC-33 | 3 | ★★★★★ Molto alto | Evita al DEC di ordinare lavori già pagati a corpo o di ordinare lavori non previsti senza passare dal RUP. |
| US-43 | Leggere la motivazione completa di un consiglio | DEC, RUP | UC-34 | 3 | ★★★★☆ Alto | La fiducia nei consigli dipende dalla possibilità di verificarne le ragioni. |
| US-44 | Avviare i lavori a partire da un consiglio | DEC | UC-35, UC-36 | 5 | ★★★★★ Molto alto | Collega i consigli al lavoro operativo e assicura che ogni lavoro segua la procedura contrattuale corretta. |
| US-45 | Rimandare un consiglio | DEC | UC-35, UC-37 | 2 | ★★★☆☆ Medio | Permette di gestire le priorità (ad esempio rinviare un lavoro in attesa di condizioni meteo favorevoli) mantenendone traccia. |
| US-46 | Dichiarare non necessario un intervento consigliato | DEC | UC-35, UC-38 | 2 | ★★★☆☆ Medio | Mantiene pulito l'elenco dei consigli e documenta le scelte del DEC. |
| US-47 | Valutare l'utilità di un consiglio | DEC | UC-39 | 1 | ★★☆☆☆ Basso | Non serve al lavoro quotidiano, ma è necessaria per valutare se i consigli sono affidabili. |
| US-48 | Ricercare gli interventi nello storico | DEC, RUP | UC-40 | 5 | ★★★★★ Molto alto | Oggi queste informazioni sono sparse e difficili da ricostruire; lo storico è indispensabile per la rendicontazione e per le contestazioni con le ditte. |
| US-49 | Consultare il dettaglio di un intervento | DEC, RUP | UC-41 | 3 | ★★★★☆ Alto | Riunisce in un solo punto informazioni oggi distribuite tra email, fogli di calcolo e gestionale. |
| US-50 | Esportare i risultati dello storico | DEC, RUP | UC-42 | 3 | ★★★☆☆ Medio | Evita di ricopiare a mano i dati per rendiconti e comunicazioni. |
| US-51 | Allegare documenti e fotografie a un intervento | DEC | UC-43 | 3 | ★★★★☆ Alto | Le fotografie e i documenti sono le prove dell'esecuzione dei lavori, utili nei controlli e nelle contestazioni. |
| US-52 | Preparare l'importazione dello storico dal gestionale | Amministratore | UC-44 | 5 | ★★★☆☆ Medio | Lo storico è disponibile solo per una parte degli elementi (giochi e alberi, CLAR-06); è utile ma non indispensabile all'avvio del sistema. |
| US-53 | Consolidare lo storico importato | Amministratore | UC-44 | 3 | ★★★☆☆ Medio | Con lo storico importato una parte delle zone può uscire subito dallo stato grigio. |
| US-54 | Correggere i record non associati durante l'importazione | Amministratore | UC-45 | 3 | ★★★☆☆ Medio | I dati del gestionale hanno spesso indicazioni di luogo testuali; senza correzione molti record andrebbero persi. |
| US-55 | Ricevere periodicamente le segnalazioni dei cittadini | DEC | UC-46 | 5 | ★★★★★ Molto alto | Le segnalazioni sono una fonte primaria sullo stato reale del verde e oggi richiedono una consultazione manuale del portale. |
| US-56 | Avere le segnalazioni già associate e classificate | DEC | UC-46 | 5 | ★★★★☆ Alto | Riduce il lavoro di smistamento e fa emergere i problemi segnalati da più cittadini. |
| US-57 | Collegare automaticamente le segnalazioni ai lavori già programmati | DEC | UC-46, UC-30 | 3 | ★★★★☆ Alto | Evita, ad esempio, che le segnalazioni di erba alta pochi giorni prima dello sfalcio previsto dal contratto facciano diventare rossa la zona. |
| US-58 | Richiedere un'acquisizione immediata delle segnalazioni | DEC | UC-47 | 2 | ★★★☆☆ Medio | Con un ciclo di 2 giorni serve un modo per anticipare l'acquisizione nei momenti critici. |
| US-59 | Consultare le segnalazioni | DEC, RUP | UC-48 | 3 | ★★★★☆ Alto | È il punto di partenza della gestione delle segnalazioni per il DEC e di controllo per il RUP. |
| US-60 | Prendere in carico una segnalazione | DEC | UC-49 | 2 | ★★★★☆ Alto | Permette di distinguere i problemi non ancora visti da quelli in gestione e misura il tempo di risposta. |
| US-61 | Correggere la classificazione di una segnalazione | DEC | UC-50 | 2 | ★★★☆☆ Medio | La classificazione automatica può sbagliare; la correzione evita errori nello stato e nella priorità. |
| US-62 | Gestire le segnalazioni duplicate | DEC | UC-51 | 3 | ★★★☆☆ Medio | Dopo eventi diffusi (es. un temporale) molti cittadini segnalano lo stesso problema; raggrupparli evita lavoro doppio. |
| US-63 | Collegare una segnalazione al lavoro che la risolve | DEC | UC-52 | 3 | ★★★★☆ Alto | Collega i problemi segnalati ai lavori, permettendo di misurare il tempo di risoluzione. |
| US-64 | Chiudere una segnalazione | DEC | UC-53 | 2 | ★★★★☆ Alto | Senza la chiusura le segnalazioni già risolte peggiorerebbero lo stato delle zone e falserebbero il tempo di risposta. |
| US-65 | Essere avvisato subito di un'emergenza | DEC | UC-46 | 3 | ★★★★★ Molto alto | Riguarda la sicurezza pubblica: un'emergenza non può attendere la consultazione ordinaria delle segnalazioni. |
| US-66 | Gestire un'emergenza | DEC | UC-54 | 3 | ★★★★★ Molto alto | Completa la gestione delle emergenze: il DEC decide in modo rapido e documentato. |
| | **Totale stimato** | | | **102 SP** | | |

---

# Epic G – Interventi, contratti e rapporti con le ditte

Requisiti RF-16…RF-20 · User Story US-67…US-89 · 69 SP

Stati di un intervento (RF-19): da ordinare · in attesa di decisione del RUP (solo lavori non previsti dal contratto) · ordine inviato · accettato dalla ditta · in corso · concluso in attesa di controllo · chiuso · annullato (solo prima dell'invio dell'ordine). Un intervento o una lavorazione a corpo che supera la scadenza senza risultare eseguito è inoltre contrassegnato come «in ritardo».

## RF-16 – Creazione di un intervento

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-55 – Creare un intervento | Registrare un nuovo lavoro con contratto, classificazione, scadenza e stato | US-67 – Creare un intervento<br>US-68 – Sapere con quale contratto e quale ditta eseguire un intervento |
| UC-56 – Creare un intervento manualmente | Disporre un lavoro non proposto dal sistema | US-67 – Creare un intervento |
| UC-57 – Creare un intervento urgente da un'emergenza | Intervenire subito su un'emergenza | US-69 – Creare un intervento urgente per un'emergenza |

### US-67 – Creare un intervento
**Collegamenti:** RF-16, RF-26; UC-55, UC-56  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-55 – Creare un intervento; UC-56 – Creare un intervento manualmente

> Come **DEC**, voglio **creare un intervento su una zona o su specifici elementi anche quando non è proposto dal sistema**, in modo da **disporre i lavori che emergono da una segnalazione telefonica, da un controllo, da un'anomalia o da una mia valutazione**.

**Descrizione.** Il DEC crea un intervento a partire da una zona, una segnalazione, un'anomalia o un controllo; il sistema precompila i dati disponibili. L'intervento ha tipo di lavoro, scadenza prevista e stato iniziale «da ordinare». Le lavorazioni a corpo non richiedono un intervento, perché sono già previste come scadenze del contratto.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US67-01 | Il DEC può creare un intervento indicando zona, elementi coinvolti, tipo di lavoro, descrizione, scadenza prevista, eventuali segnalazioni collegate, costo stimato ed eventuale origine (es. segnalazione telefonica); il sistema non lo crea se mancano i dati obbligatori. |
| AC-US67-02 | Se la creazione parte da una zona, una segnalazione, un'anomalia o un controllo, il sistema precompila i dati disponibili. |
| AC-US67-03 | Se per la zona esiste un consiglio attivo dello stesso tipo, il sistema lo segnala e propone di avviare i lavori da quel consiglio (US-44). |
| AC-US67-04 | Se il tipo di lavoro è una lavorazione a corpo già prevista dal contratto per la zona, il sistema lo segnala e propone di sollecitare la ditta (US-84) invece di creare un intervento. |
| AC-US67-05 | Se sulla stessa zona e nello stesso periodo esiste un intervento o una lavorazione a corpo sovrapposti, il sistema li mostra; il DEC può confermare comunque, modificare il periodo o collegare le segnalazioni al lavoro esistente. |
| AC-US67-06 | L'intervento creato è nello stato «da ordinare», è contrassegnato come creato manualmente, compare nella dashboard e nel calendario e l'operazione è registrata. |

**Flusso principale**
1. Il DEC richiede la creazione di un intervento a partire da una zona, una segnalazione, un'anomalia o un controllo.
2. Il sistema precompila i dati disponibili.
3. Il DEC completa tipo di lavoro, descrizione e scadenza e conferma.
4. Il sistema verifica i dati e le sovrapposizioni e salva l'intervento.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** non tutti i lavori nascono dai consigli; il DEC deve poter disporre direttamente quelli necessari.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-68 – Sapere con quale contratto e quale ditta eseguire un intervento
**Collegamenti:** RF-16, RF-25; UC-55  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-55 – Creare un intervento

> Come **DEC**, voglio **che alla creazione di un intervento il sistema individui il contratto attivo e la ditta che possono eseguirlo e lo classifichi come lavorazione a misura o come lavoro non previsto dal contratto**, in modo da **seguire subito la procedura corretta senza consultare i documenti di gara**.

**Descrizione.** In base al lotto della zona e al tipo di lavoro, il sistema cerca il contratto attivo che comprende la lavorazione e la relativa ditta. Se lo trova, classifica l'intervento come lavorazione a misura prevista dal contratto; altrimenti come lavoro non previsto, che richiede la decisione del RUP. Il DEC può scegliere tra più contratti e correggere la classificazione.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US68-01 | Alla creazione il sistema individua, in base al lotto della zona e al tipo di lavoro, il contratto attivo che comprende la lavorazione e la ditta titolare, e classifica l'intervento come lavorazione a misura prevista dal contratto. |
| AC-US68-02 | Se nessun contratto attivo comprende la lavorazione, il sistema classifica l'intervento come lavoro non previsto dal contratto e propone di inoltrare la richiesta al RUP (US-70) anziché preparare l'ordine. |
| AC-US68-03 | Se più contratti attivi comprendono la lavorazione (es. contratto di lotto e appalto per potature specializzate), il sistema li mostra e il DEC sceglie il contratto. |
| AC-US68-04 | Il DEC può correggere la classificazione proposta indicandone il motivo (es. la lavorazione supera le quantità previste dal contratto). |
| AC-US68-05 | Contratto, ditta e classificazione sono registrati sull'intervento insieme all'eventuale correzione del DEC. |

**Flusso principale**
1. Il DEC conferma i dati di un nuovo intervento (US-67, US-69 o US-44).
2. Il sistema individua contratto e ditta in base a lotto e tipo di lavoro.
3. Il sistema classifica l'intervento e lo mostra al DEC.
4. Il DEC conferma o corregge contratto e classificazione.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** con 7 lotti e diversi appalti, sapere subito quale contratto si applica evita errori di affidamento e ordini a ditte non titolari.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-69 – Creare un intervento urgente per un'emergenza
**Collegamenti:** RF-16, RF-15; UC-57  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-57 – Creare un intervento urgente da un'emergenza

> Come **DEC**, voglio **creare un intervento urgente direttamente dall'emergenza che sto gestendo**, in modo da **far intervenire la ditta il prima possibile**.

**Descrizione.** Durante la gestione di un'emergenza (US-66) il DEC crea un intervento urgente; il sistema precompila i dati dalla segnalazione, propone una scadenza ravvicinata e subito dopo la preparazione dell'ordine. Se il lavoro non è previsto da alcun contratto, propone l'inoltro immediato della richiesta al RUP.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US69-01 | Il sistema precompila zona, elemento, posizione, descrizione e fotografie dalla segnalazione di emergenza e propone il tipo di lavoro e una scadenza ravvicinata. |
| AC-US69-02 | L'intervento è contrassegnato come urgente, collegato all'emergenza e conteggiato tra gli interventi urgenti negli indicatori. |
| AC-US69-03 | Dopo la creazione il sistema propone subito la preparazione dell'ordine alla ditta. |
| AC-US69-04 | Se il lavoro non è previsto da alcun contratto attivo, il sistema propone l'inoltro immediato della richiesta al RUP con priorità alta. |

**Flusso principale**
1. Il DEC, gestendo un'emergenza, decide di creare un intervento urgente.
2. Il sistema precompila i dati e propone tipo di lavoro e scadenza.
3. Il DEC verifica e conferma.
4. Il sistema crea l'intervento urgente e propone di preparare l'ordine.

**Stima:** 2 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** nelle emergenze ogni passaggio risparmiato riduce il tempo di messa in sicurezza.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-17 – Lavori non previsti dal contratto

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-58 – Inoltrare una richiesta di variante o di nuovo affidamento | Sottoporre al RUP un lavoro non previsto dal contratto | US-70 – Chiedere al RUP una variante o un nuovo affidamento |
| UC-59 – Consultare le richieste in attesa di decisione | Sapere su quali richieste deve decidere | US-71 – Consultare le richieste in attesa di decisione |
| UC-60 – Accogliere una richiesta | Consentire l'affidamento del lavoro | US-72 – Accogliere una richiesta del DEC |
| UC-61 – Respingere una richiesta | Bloccare l'affidamento indicando la motivazione | US-73 – Respingere una richiesta del DEC |
| UC-62 – Associare il contratto di affidamento a un intervento | Collegare l'intervento alla variante o al nuovo contratto registrati dal RUP | US-74 – Associare il contratto di affidamento a un intervento |

Le procedure di affidamento previste dal Codice dei contratti pubblici si svolgono al di fuori del sistema: Treento registra la richiesta del DEC, la decisione del RUP e il contratto con cui il lavoro viene infine affidato (CLAR-01). I lavori previsti dal contratto non richiedono alcun passaggio di approvazione.

### US-70 – Chiedere al RUP una variante o un nuovo affidamento
**Collegamenti:** RF-17, RF-23; UC-58  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-58 – Inoltrare una richiesta di variante o di nuovo affidamento

> Come **DEC**, voglio **sottoporre al RUP un lavoro non previsto dal contratto con descrizione, motivazione, stima dei costi e documenti**, in modo che **decida se procedere con una variante o con un nuovo affidamento**.

**Descrizione.** Per un intervento classificato come non previsto dal contratto, il DEC compila la richiesta, precompilata con i dati dell'intervento, e la inoltra al RUP. Fino alla decisione l'intervento non può essere ordinato. Dopo un rifiuto il DEC può modificare la richiesta e inoltrarla di nuovo.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US70-01 | Per un intervento non previsto dal contratto il DEC può inoltrare una richiesta indicando il tipo (variante del contratto esistente o nuovo affidamento), descrizione del lavoro, motivazione, stima dei costi ed eventuali documenti; il sistema non la inoltra se mancano i dati obbligatori. |
| AC-US70-02 | Il sistema precompila la richiesta con i dati dell'intervento e il contratto del lotto. |
| AC-US70-03 | Dopo l'inoltro l'intervento è «in attesa di decisione del RUP» e non può essere ordinato. |
| AC-US70-04 | Il RUP riceve una notifica della nuova richiesta. |
| AC-US70-05 | Dopo un rifiuto il DEC può modificare la richiesta e inoltrarla di nuovo; il sistema conserva la cronologia delle richieste e delle decisioni. |
| AC-US70-06 | Se non esiste un account RUP attivo, il sistema registra comunque la richiesta, lo segnala al DEC e avvisa l'amministratore. |

**Flusso principale**
1. Il DEC richiede di inoltrare al RUP una richiesta per un intervento non previsto dal contratto.
2. Il sistema precompila la richiesta.
3. Il DEC completa i dati, allega i documenti e conferma.
4. Il sistema registra la richiesta, aggiorna lo stato dell'intervento e notifica il RUP.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** garantisce il rispetto del Codice dei contratti pubblici e rende tracciabile un passaggio oggi svolto per email o a voce.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-71 – Consultare le richieste in attesa di decisione
**Collegamenti:** RF-17; UC-59  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** RUP  
**Use Case di riferimento:** UC-59 – Consultare le richieste in attesa di decisione

> Come **RUP**, voglio **vedere le richieste di variante o di nuovo affidamento su cui devo decidere, con tutte le informazioni necessarie**, in modo da **valutarle senza dover raccogliere i dati altrove**.

**Descrizione.** Il RUP consulta le richieste in attesa, anche a partire dalla notifica, e per ciascuna vede descrizione, motivazione, documenti, intervento, contratto del lotto, consiglio e segnalazioni collegati. Può consultare anche le richieste già decise.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US71-01 | Il sistema mostra le richieste in attesa con zona, lotto, tipo di richiesta, descrizione sintetica, stima dei costi, DEC richiedente e data di inoltro. |
| AC-US71-02 | Il dettaglio di una richiesta mostra descrizione completa, motivazione, documenti allegati, intervento, contratto del lotto, consiglio e segnalazioni collegati. |
| AC-US71-03 | Il RUP può consultare anche le richieste già accolte o respinte con le relative decisioni. |
| AC-US71-04 | Se non ci sono richieste in attesa, il sistema lo comunica. |

**Flusso principale**
1. Il RUP accede alle richieste, anche dalla notifica ricevuta.
2. Il sistema mostra le richieste in attesa.
3. Il RUP seleziona una richiesta.
4. Il sistema ne mostra il dettaglio.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** offre al RUP una visione completa delle richieste aperte e ne evita la dispersione.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-72 – Accogliere una richiesta del DEC
**Collegamenti:** RF-17, RF-26; UC-60  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** RUP  
**Use Case di riferimento:** UC-60 – Accogliere una richiesta

> Come **RUP**, voglio **accogliere una richiesta di lavoro non previsto dal contratto indicando la modalità di affidamento**, in modo da **consentire al DEC di procedere una volta concluso l'affidamento**.

**Descrizione.** Il RUP accoglie la richiesta indicando la modalità di affidamento (variante o nuovo affidamento), che può essere diversa da quella proposta dal DEC. Concluso l'affidamento al di fuori del sistema, il RUP registra la variante o il nuovo contratto (RF-25) e il DEC lo associa all'intervento (US-74).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US72-01 | Il RUP può accogliere una richiesta in attesa indicando la modalità di affidamento, anche diversa da quella proposta, e una nota facoltativa. |
| AC-US72-02 | Dopo l'accoglimento l'intervento torna «da ordinare», ma non può essere ordinato finché non è associato al contratto di affidamento. |
| AC-US72-03 | Il DEC richiedente riceve una notifica della decisione. |
| AC-US72-04 | Se la richiesta è stata modificata dopo l'inoltro, il sistema lo segnala e mostra la versione aggiornata prima della decisione. |
| AC-US72-05 | La decisione è registrata con autore, data, modalità e nota. |

**Flusso principale**
1. Il RUP decide di accogliere una richiesta.
2. Il RUP indica la modalità di affidamento e conferma.
3. Il sistema registra la decisione, aggiorna l'intervento e notifica il DEC.

**Stima:** 2 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è la decisione che sblocca i lavori non previsti, nel rispetto delle competenze del RUP.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-73 – Respingere una richiesta del DEC
**Collegamenti:** RF-17, RF-26; UC-61  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** RUP  
**Use Case di riferimento:** UC-61 – Respingere una richiesta

> Come **RUP**, voglio **respingere una richiesta di lavoro non previsto dal contratto indicandone il motivo**, in modo che **il DEC sappia perché il lavoro non può essere affidato e come procedere**.

**Descrizione.** Il RUP respinge la richiesta con una motivazione. L'intervento resta non ordinabile finché il DEC non inoltra una nuova richiesta o non lo annulla.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US73-01 | Il RUP può respingere una richiesta solo indicando una motivazione. |
| AC-US73-02 | Dopo il rifiuto l'intervento resta non ordinabile, con l'indicazione del rifiuto, finché il DEC non inoltra una nuova richiesta (US-70) o non annulla l'intervento (US-82). |
| AC-US73-03 | Il DEC richiedente riceve una notifica con la motivazione del rifiuto. |
| AC-US73-04 | La decisione è registrata con autore, data e motivazione. |

**Flusso principale**
1. Il RUP decide di respingere una richiesta.
2. Il RUP inserisce la motivazione e conferma.
3. Il sistema registra la decisione e notifica il DEC.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** completa il processo decisionale del RUP e lascia traccia delle ragioni del rifiuto.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-74 – Associare il contratto di affidamento a un intervento
**Collegamenti:** RF-17, RF-25; UC-62  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-62 – Associare il contratto di affidamento a un intervento

> Come **DEC**, voglio **collegare un intervento accolto dal RUP alla variante o al nuovo contratto con cui il lavoro è stato affidato**, in modo da **poter ordinare il lavoro alla ditta corretta**.

**Descrizione.** Quando il RUP ha registrato la variante o il nuovo contratto, il DEC lo associa all'intervento; il sistema mette in evidenza i contratti registrati dopo l'accoglimento della richiesta.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US74-01 | Per un intervento accolto dal RUP il sistema mostra i contratti attivi sulla zona, mettendo in evidenza le varianti e i contratti registrati dopo l'accoglimento. |
| AC-US74-02 | Dopo l'associazione l'intervento ha contratto e ditta di affidamento, è «da ordinare» e il sistema propone di preparare l'ordine. |
| AC-US74-03 | Se la variante o il nuovo contratto non sono ancora registrati, il sistema lo segnala, propone di avvisare il RUP e l'intervento resta in attesa. |
| AC-US74-04 | L'associazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il DEC richiede di associare il contratto di affidamento a un intervento accolto.
2. Il sistema mostra i contratti disponibili.
3. Il DEC seleziona il contratto e conferma.
4. Il sistema associa contratto e ditta e propone di preparare l'ordine.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** collega la decisione del RUP all'ordine effettivo, mantenendo la tracciabilità contrattuale.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-18 – Preparazione e invio dell'ordine alla ditta

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-63 – Preparare un ordine di lavoro | Ottenere un ordine precompilato e completo | US-75 – Preparare un ordine di lavoro dal modello |
| UC-64 – Individuare contratto e ditta | Confermare il contratto e la ditta titolare per zona e lavorazione | US-75 – Preparare un ordine di lavoro dal modello |
| UC-65 – Compilare l'ordine con il supporto del sistema | Verificare e modificare voci, lavorazioni e descrizione proposte | US-76 – Ottenere una proposta per il contenuto dell'ordine |
| UC-66 – Inviare l'ordine alla ditta | Trasmettere l'ordine confermato | US-77 – Inviare l'ordine alla ditta |

### US-75 – Preparare un ordine di lavoro dal modello
**Collegamenti:** RF-18, RF-24, RF-25; UC-63, UC-64  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-63 – Preparare un ordine di lavoro; UC-64 – Individuare contratto e ditta

> Come **DEC**, voglio **preparare l'ordine di lavoro per un intervento a partire dal modello della tipologia di lavoro, con contratto e ditta già indicati**, in modo da **ottenere un ordine completo e conforme senza riscriverlo ogni volta**.

**Descrizione.** Per un intervento ordinabile il sistema mostra contratto, voce di lavorazione, ditta e indirizzo di contatto, e precompila l'ordine secondo il modello configurato. Il DEC lo verifica, allega i documenti richiesti e lo salva come pronto per l'invio, oppure come bozza.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US75-01 | Il sistema consente di preparare l'ordine solo per interventi relativi a lavorazioni a misura previste dal contratto o a lavori non previsti accolti dal RUP e associati al contratto di affidamento; negli altri casi ne indica il motivo. |
| AC-US75-02 | Il sistema mostra contratto, ditta, lotto, periodo di validità, DEC di riferimento, voce di lavorazione e indirizzo di contatto della ditta, che il DEC conferma; se più contratti comprendono la lavorazione, il DEC può sceglierne un altro indicandone il motivo. |
| AC-US75-03 | Se il contratto non è più valido o la ditta è disattivata, il sistema lo segnala e chiede di riclassificare l'intervento. |
| AC-US75-04 | Il sistema precompila l'ordine secondo il modello configurato per la tipologia di lavoro; se il modello non esiste, usa il modello generico e avvisa l'amministratore. |
| AC-US75-05 | Il sistema salva l'ordine come pronto per l'invio solo se tutti i campi obbligatori sono compilati e sono allegati i documenti richiesti dal modello; altrimenti indica che cosa manca. |
| AC-US75-06 | Il DEC può salvare un ordine incompleto come bozza e completarlo in seguito. |

**Flusso principale**
1. Il DEC richiede la preparazione dell'ordine per un intervento.
2. Il sistema mostra contratto e ditta e il DEC li conferma.
3. Il sistema precompila l'ordine dal modello.
4. Il DEC verifica l'ordine e allega i documenti richiesti.
5. Il sistema verifica la completezza e salva l'ordine come pronto per l'invio.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** l'ordine è l'atto con cui il DEC dispone i lavori a misura; un modello precompilato riduce tempi ed errori formali.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-76 – Ottenere una proposta per il contenuto dell'ordine
**Collegamenti:** RF-18, RF-10; UC-65  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-65 – Compilare l'ordine con il supporto del sistema

> Come **DEC**, voglio **che il sistema proponga le lavorazioni principali e la descrizione dell'intervento sulla base di segnalazioni e consigli**, in modo da **compilare l'ordine più rapidamente mantenendo il controllo sul contenuto**.

**Descrizione.** Il sistema inserisce nell'ordine i dati della zona, gli elementi, le voci di lavorazione, i lavori consigliati, la scadenza proposta e i riferimenti, e propone lavorazioni e descrizione indicando su quali dati si basa. Il DEC può modificare o scartare la proposta; il sistema conserva sia la proposta sia la versione finale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US76-01 | L'ordine contiene dati della zona, elementi, contratto e voci di lavorazione, lavori consigliati, scadenza proposta e riferimenti a contratto, intervento ed eventuale decisione del RUP. |
| AC-US76-02 | Il sistema propone le lavorazioni principali e una descrizione dell'intervento sulla base delle segnalazioni e delle previsioni, indicando i dati su cui si basa. |
| AC-US76-03 | Il DEC può modificare, aggiungere o eliminare lavorazioni e testo, oppure scartare la proposta e compilare la descrizione manualmente. |
| AC-US76-04 | Il sistema conserva sia la proposta originaria sia la versione modificata dal DEC. |
| AC-US76-05 | Se la proposta non può essere generata, il sistema lo segnala e l'ordine resta compilabile manualmente con i soli dati del modello. |

**Flusso principale**
1. Durante la preparazione dell'ordine il sistema inserisce i dati disponibili.
2. Il sistema propone lavorazioni e descrizione.
3. Il DEC controlla e modifica la proposta.
4. Il sistema aggiorna l'ordine e conserva le due versioni.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** riduce il tempo di scrittura degli ordini; il DEC resta responsabile del contenuto («il sistema propone, la persona decide»).

**Note e aspetti da chiarire**
- Nessuno.

---

### US-77 – Inviare l'ordine alla ditta
**Collegamenti:** RF-18, RF-19; UC-66  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-66 – Inviare l'ordine alla ditta

> Come **DEC**, voglio **inviare alla ditta l'ordine confermato tramite la posta elettronica istituzionale del Comune**, in modo che **l'ordine abbia valore ufficiale e resti archiviato con l'intervento**.

**Descrizione.** Il DEC rivede il messaggio che verrà inviato e conferma esplicitamente. Il sistema verifica che l'intervento sia ordinabile, invia l'ordine dalla casella istituzionale all'indirizzo di contatto della ditta e lo archivia nella corrispondenza dell'intervento.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US77-01 | Prima dell'invio il sistema mostra destinatario, riferimenti dell'intervento e del contratto, testo e allegati e richiede la conferma esplicita del DEC. |
| AC-US77-02 | Il sistema blocca l'invio se l'ordine è incompleto o se l'intervento non è ordinabile (contratto non associato o, per i lavori non previsti, richiesta non accolta dal RUP), indicandone il motivo. |
| AC-US77-03 | L'ordine è inviato dalla casella di posta elettronica istituzionale del Comune all'indirizzo di contatto della ditta. |
| AC-US77-04 | Dopo l'invio confermato l'intervento passa a «ordine inviato» con la data di invio e l'ordine è visibile nella corrispondenza dell'intervento. |
| AC-US77-05 | Se l'invio non riesce, il sistema lo segnala, lascia l'intervento nello stato precedente e consente di riprovare. |
| AC-US77-06 | L'invio è registrato nel registro delle azioni. |

**Flusso principale**
1. Il DEC richiede l'invio dell'ordine pronto.
2. Il sistema mostra il messaggio da inviare e chiede conferma.
3. Il DEC conferma.
4. Il sistema verifica l'ordinabilità e invia l'ordine.
5. Il sistema aggiorna lo stato dell'intervento e archivia il messaggio.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** chiude il processo di ordine all'interno di Treento, con prova dell'invio e collegamento all'intervento.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-19 – Corrispondenza e avanzamento dell'intervento

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-67 – Ricevere una risposta della ditta | Collegare la risposta all'intervento corrispondente | US-78 – Ricevere le risposte delle ditte collegate all'intervento |
| UC-68 – Consultare la corrispondenza di un intervento | Leggere ordini, solleciti e risposte di un lavoro | US-80 – Consultare la corrispondenza di un lavoro |
| UC-69 – Associare manualmente una risposta a un intervento | Collegare le risposte non riconosciute | US-79 – Associare manualmente una risposta non riconosciuta |
| UC-70 – Aggiornare lo stato di un intervento | Registrare accettazione, inizio, conclusione | US-81 – Aggiornare lo stato di un intervento<br>US-82 – Annullare un intervento non ancora ordinato |
| UC-71 – Sollecitare una ditta | Sollecitare un lavoro in ritardo o con esito negativo del controllo | US-84 – Sollecitare una ditta |

### US-78 – Ricevere le risposte delle ditte collegate all'intervento
**Collegamenti:** RF-19, RF-23; UC-67  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-67 – Ricevere una risposta della ditta

> Come **DEC**, voglio **che le risposte delle ditte ricevute sulla posta istituzionale compaiano automaticamente nell'intervento a cui si riferiscono**, in modo da **non doverle cercare nella casella e collegare a mano**.

**Descrizione.** Quando arriva un messaggio da una ditta in anagrafica, il sistema riconosce l'intervento o la lavorazione a corpo di riferimento, vi collega il messaggio con gli allegati e notifica il DEC, suggerendo l'eventuale aggiornamento di stato. I messaggi non riconosciuti sono messi da parte per l'associazione manuale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US78-01 | Un messaggio ricevuto da una ditta in anagrafica è collegato, con i suoi allegati, all'intervento o alla lavorazione a corpo di riferimento, riconosciuto dal riferimento nell'oggetto, dal mittente o dalla conversazione. |
| AC-US78-02 | Dopo il collegamento il DEC riceve una notifica con il suggerimento dell'eventuale aggiornamento di stato (es. «accettato dalla ditta», «concluso»). |
| AC-US78-03 | Se il riferimento non può essere individuato con certezza, il messaggio è posto tra le risposte da associare e il DEC è notificato (US-79). |
| AC-US78-04 | I messaggi di mittenti che non appartengono a nessuna ditta in anagrafica non sono acquisiti e restano nella casella istituzionale. |
| AC-US78-05 | Se la casella non è raggiungibile, il sistema ritenta e, se l'errore persiste, avvisa l'amministratore. |

**Flusso principale**
1. La posta istituzionale rende disponibile un messaggio di una ditta.
2. Il sistema riconosce il lavoro di riferimento.
3. Il sistema collega il messaggio e gli allegati al lavoro.
4. Il sistema notifica il DEC.

**Stima:** 5 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** riunisce la corrispondenza con le ditte, oggi dispersa nelle caselle email, nella scheda dell'intervento.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-79 – Associare manualmente una risposta non riconosciuta
**Collegamenti:** RF-19; UC-69  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-69 – Associare manualmente una risposta a un intervento

> Come **DEC**, voglio **collegare all'intervento corretto una risposta che il sistema non ha riconosciuto**, in modo che **nessuna comunicazione della ditta vada persa**.

**Descrizione.** Il DEC consulta le risposte in attesa di associazione, con i lavori aperti più probabili per quella ditta, e collega ciascuna al lavoro corretto oppure la archivia come non pertinente.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US79-01 | Il sistema mostra le risposte in attesa di associazione con mittente, data e oggetto e propone i lavori aperti più probabili per quella ditta. |
| AC-US79-02 | Il DEC può collegare una risposta all'intervento o alla lavorazione corretti; da quel momento è visibile nella loro corrispondenza. |
| AC-US79-03 | Il DEC può archiviare una risposta come non pertinente. |
| AC-US79-04 | L'associazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il DEC accede alle risposte da associare.
2. Il sistema mostra le risposte e i lavori più probabili.
3. Il DEC sceglie il lavoro corretto.
4. Il sistema collega la risposta e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** copre i casi in cui le ditte rispondono senza riferimenti, frequenti nella corrispondenza reale.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-80 – Consultare la corrispondenza di un lavoro
**Collegamenti:** RF-19; UC-68  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-68 – Consultare la corrispondenza di un intervento

> Come **DEC o RUP**, voglio **leggere in un unico punto ordini, solleciti e risposte relativi a un lavoro**, in modo da **ricostruire rapidamente i rapporti con la ditta**.

**Descrizione.** Dalla scheda di un intervento o di una lavorazione a corpo l'utente consulta in ordine cronologico tutta la corrispondenza con la ditta e ne apre messaggi e allegati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US80-01 | Il sistema mostra in ordine cronologico ordini, solleciti e risposte del lavoro con data, mittente, destinatario, testo e allegati. |
| AC-US80-02 | L'utente può aprire ogni messaggio e i suoi allegati; se un allegato non è disponibile, il sistema lo segnala. |
| AC-US80-03 | Se non ci sono comunicazioni, il sistema lo indica. |

**Flusso principale**
1. L'utente, dalla scheda di un lavoro, richiede la corrispondenza.
2. Il sistema mostra i messaggi in ordine cronologico.
3. L'utente apre un messaggio o un allegato.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** la corrispondenza è la base documentale per controlli, solleciti e penali.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-81 – Aggiornare lo stato di un intervento
**Collegamenti:** RF-19, RF-20; UC-70  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-70 – Aggiornare lo stato di un intervento

> Come **DEC**, voglio **aggiornare lo stato di un intervento in base a quanto comunicato dalla ditta**, in modo che **dashboard e calendario mostrino sempre l'avanzamento reale dei lavori**.

**Descrizione.** Il DEC registra l'accettazione, l'inizio o la conclusione dei lavori, con data ed eventuale comunicazione collegata, aggiornando anche date effettive e costi. Quando il lavoro è concluso, l'intervento attende il controllo e la zona mantiene lo stato precedente con l'indicatore di controllo in corso.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US81-01 | Il sistema consente solo le transizioni ammesse: ordine inviato → accettato dalla ditta → in corso → concluso in attesa di controllo; una transizione non ammessa è segnalata e non applicata. |
| AC-US81-02 | Ogni aggiornamento riporta la data ed eventualmente il collegamento alla comunicazione della ditta. |
| AC-US81-03 | Il DEC può aggiornare le date effettive di inizio e fine e, per le lavorazioni a misura, il costo comunicato dalla ditta. |
| AC-US81-04 | Se la ditta ha rifiutato l'ordine, il DEC può indicarlo e l'intervento torna «da ordinare». |
| AC-US81-05 | Quando l'intervento diventa «concluso in attesa di controllo», la zona mantiene lo stato precedente con l'indicatore di controllo in corso e l'intervento compare tra i lavori da controllare (US-85). |
| AC-US81-06 | Ogni aggiornamento è registrato e dashboard e calendario sono aggiornati. |

**Flusso principale**
1. Il DEC richiede di aggiornare lo stato dell'intervento.
2. Il sistema mostra gli stati successivi ammessi.
3. Il DEC sceglie il nuovo stato, indica la data e collega la comunicazione.
4. Il sistema verifica la transizione e aggiorna l'intervento.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** l'avanzamento dei lavori determina ritardi, controlli e indicatori.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-82 – Annullare un intervento non ancora ordinato
**Collegamenti:** RF-19; UC-70  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-70 – Aggiornare lo stato di un intervento

> Come **DEC**, voglio **annullare un intervento non ancora ordinato indicandone il motivo**, in modo da **togliere dai lavori aperti quelli che non verranno eseguiti, ad esempio dopo un rifiuto del RUP**.

**Descrizione.** Il DEC annulla un intervento nello stato «da ordinare» o con richiesta al RUP respinta. L'intervento passa a «annullato» e resta nello storico; le segnalazioni collegate tornano «presa in carico».

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US82-01 | Il DEC può annullare solo un intervento non ancora ordinato (stato «da ordinare» o con richiesta al RUP respinta), indicandone il motivo; il sistema non procede senza motivo. |
| AC-US82-02 | Un intervento per cui è stato inviato l'ordine non può essere annullato. |
| AC-US82-03 | L'intervento annullato passa allo stato «annullato», non compare più tra i lavori aperti e resta consultabile nello storico. |
| AC-US82-04 | Le segnalazioni collegate vengono scollegate e tornano nello stato «presa in carico». |
| AC-US82-05 | L'annullamento è registrato con autore, data e motivo. |

**Flusso principale**
1. Il DEC richiede l'annullamento di un intervento non ordinato.
2. Il DEC indica il motivo e conferma.
3. Il sistema annulla l'intervento, scollega le segnalazioni e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita interventi «bloccati» che falserebbero dashboard e indicatori.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-83 – Riconoscere i lavori in ritardo
**Collegamenti:** RF-19, RF-21; UC-78  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-78 – Consultare la dashboard lavori

> Come **DEC**, voglio **che il sistema contrassegni automaticamente come in ritardo gli interventi e le lavorazioni a corpo che hanno superato la scadenza senza risultare eseguiti**, in modo da **accorgermene subito e sollecitare la ditta**.

**Descrizione.** Il sistema confronta le scadenze di interventi e lavorazioni a corpo con il loro stato e contrassegna come «in ritardo» quelli scaduti e non eseguiti. L'indicazione compare nella scheda del lavoro, nella dashboard e nel calendario.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US83-01 | Un intervento non concluso o una lavorazione a corpo non risultata eseguita che ha superato la scadenza prevista è contrassegnato come «in ritardo». |
| AC-US83-02 | L'indicazione di ritardo è visibile nella scheda del lavoro, nella dashboard e nel calendario, con il numero di giorni di ritardo. |
| AC-US83-03 | Il contrassegno di ritardo viene rimosso quando il lavoro risulta concluso o eseguito; se un sollecito fissa un nuovo termine, il ritardo è calcolato rispetto al nuovo termine, conservando la scadenza originaria. |
| AC-US83-04 | Dal lavoro in ritardo il DEC può avviare direttamente un sollecito alla ditta (US-84). |

**Flusso principale**
1. Il sistema verifica periodicamente le scadenze dei lavori.
2. Il sistema contrassegna come in ritardo i lavori scaduti e non eseguiti.
3. Il DEC vede il ritardo e, se necessario, sollecita la ditta.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** il ritardo è il presupposto per solleciti e penali; individuarlo automaticamente evita che passi inosservato.

**Note e aspetti da chiarire**
- Un intervento «concluso in attesa di controllo» non è considerato in ritardo: la conclusione comunicata dalla ditta è verificata con il controllo (RF-20). È una decisione del team (GAP-09).

---

### US-84 – Sollecitare una ditta
**Collegamenti:** RF-19, RF-20; UC-71  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-71 – Sollecitare una ditta

> Come **DEC**, voglio **inviare un sollecito alla ditta per un lavoro in ritardo, senza risposta o con controllo negativo, indicando il termine entro cui eseguirlo**, in modo da **ottenere l'esecuzione del lavoro e documentare formalmente la richiesta**.

**Descrizione.** Il sistema precompila il sollecito con i riferimenti al lavoro e al contratto e con la scadenza superata o l'esito del controllo. Il DEC lo modifica se necessario, indica il termine e lo invia tramite la posta istituzionale. Il sollecito è il presupposto per un'eventuale penale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US84-01 | Il DEC può sollecitare la ditta per un intervento o una lavorazione a corpo in ritardo, senza risposta o con controllo negativo. |
| AC-US84-02 | Il sistema precompila il sollecito con riferimento al lavoro e al contratto, scadenza superata o esito del controllo e correzioni richieste; il DEC può modificarne il testo. |
| AC-US84-03 | Il DEC indica il termine entro cui eseguire il lavoro, che diventa la nuova scadenza; il sistema conserva quella originaria. |
| AC-US84-04 | Il sollecito è inviato tramite la posta elettronica istituzionale all'indirizzo di contatto della ditta e archiviato nella corrispondenza del lavoro con data e motivo. |
| AC-US84-05 | Se l'invio non riesce, il sistema lo segnala, non registra il sollecito come inviato e consente di riprovare. |
| AC-US84-06 | Il sollecito inviato è conteggiato per il lavoro e per la ditta e da quel momento è possibile registrare una penale per lo stesso lavoro (US-89). |

**Flusso principale**
1. Il DEC decide di sollecitare la ditta per un lavoro.
2. Il sistema precompila il sollecito.
3. Il DEC modifica il testo, indica il termine e conferma.
4. Il sistema invia e archivia il sollecito.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è lo strumento con cui il DEC fa rispettare il contratto e la condizione necessaria per applicare penali.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-20 – Controlli sui lavori e penali

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-72 – Consultare i lavori da controllare | Sapere quali interventi conclusi e lavorazioni a corpo scadute controllare | US-85 – Sapere quali lavori controllare |
| UC-73 – Registrare un controllo | Documentare un controllo con data, oggetto, esito, note e foto | US-86 – Registrare un controllo con esito positivo<br>US-87 – Registrare un controllo con esito positivo con riserva<br>US-88 – Registrare un controllo con esito negativo |
| UC-74 – Registrare un controllo con esito positivo | Chiudere il lavoro e aggiornare lo stato della zona | US-86 – Registrare un controllo con esito positivo |
| UC-75 – Registrare un controllo con esito positivo con riserva | Chiudere il lavoro annotando la riserva | US-87 – Registrare un controllo con esito positivo con riserva |
| UC-76 – Registrare un controllo con esito negativo | Mantenere aperto il lavoro e sollecitare la ditta | US-88 – Registrare un controllo con esito negativo |
| UC-77 – Registrare una penale | Documentare la penale per un lavoro non eseguito dopo il sollecito | US-89 – Registrare una penale |

### US-85 – Sapere quali lavori controllare
**Collegamenti:** RF-20, RF-22; UC-72  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-72 – Consultare i lavori da controllare

> Come **DEC**, voglio **avere l'elenco dei lavori da controllare**, in modo da **organizzare i sopralluoghi senza dimenticare nessun lavoro concluso o in scadenza**.

**Descrizione.** Il sistema elenca gli interventi conclusi in attesa di controllo, le lavorazioni a corpo scadute o in scadenza e i lavori con controllo negativo e sollecito inviato, con i giorni di attesa. Il DEC li filtra e ne apre il dettaglio.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US85-01 | L'elenco comprende gli interventi «conclusi in attesa di controllo», le lavorazioni a corpo scadute o con scadenza imminente e i lavori con controllo negativo e sollecito inviato da ricontrollare. |
| AC-US85-02 | Per ogni lavoro il sistema mostra zona, lotto, ditta, scadenza e giorni di attesa. |
| AC-US85-03 | Il DEC può filtrare l'elenco per lotto, zona e ditta. |
| AC-US85-04 | Il dettaglio del lavoro mostra le comunicazioni della ditta, i controlli precedenti e la voce contrattuale. |
| AC-US85-05 | Se non ci sono lavori da controllare, il sistema lo comunica. |

**Flusso principale**
1. Il DEC accede ai lavori da controllare, anche da una notifica.
2. Il sistema mostra l'elenco.
3. Il DEC filtra e seleziona un lavoro.
4. Il sistema ne mostra il dettaglio.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** il controllo è ciò che chiude i lavori e aggiorna lo stato reale delle zone; l'elenco aiuta a pianificare i sopralluoghi.

**Note e aspetti da chiarire**
- Nessuno.

---

Le User Story US-86…US-88 derivano dallo Use Case generale UC-73 e dalle sue specializzazioni. Per tutte valgono le regole comuni di UC-73: il controllo è registrato ogni volta che viene effettivamente svolto, dal DEC o da un suo assistente; l'oggetto del controllo può essere un intervento, una lavorazione a corpo o una zona (in quest'ultimo caso il DEC indica le lavorazioni controllate); per ogni controllo sono registrati data, autore, oggetto, elementi controllati, esito, note ed eventuali fotografie; se non sono allegate fotografie il sistema chiede conferma; il sistema non registra il controllo se mancano i dati obbligatori.

### US-86 – Registrare un controllo con esito positivo
**Collegamenti:** RF-20, RF-09, RF-12, RF-26; UC-73, UC-74  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-73 – Registrare un controllo; UC-74 – Registrare un controllo con esito positivo

> Come **DEC**, voglio **registrare l'esito positivo di un controllo su un lavoro**, in modo da **chiudere il lavoro e far tornare lo stato della zona coerente con la situazione reale**.

**Descrizione.** Il DEC registra il controllo positivo e conferma data di esecuzione e, per le lavorazioni a misura, costo finale. Il sistema chiude l'intervento o considera eseguita la lavorazione a corpo, la inserisce nello storico, usa la data di esecuzione come riferimento per le scadenze successive, ricalcola lo stato della zona e propone la chiusura delle segnalazioni collegate.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US86-01 | Il DEC può registrare un controllo con esito positivo su un intervento, una lavorazione a corpo o una zona, con i dati comuni a tutti i controlli. |
| AC-US86-02 | Il sistema chiede conferma della data di esecuzione e, per le lavorazioni a misura, del costo finale. |
| AC-US86-03 | Dopo la registrazione l'intervento è «chiuso» oppure la lavorazione a corpo è considerata eseguita, e il lavoro è inserito nello storico. |
| AC-US86-04 | La data di esecuzione diventa il riferimento per le scadenze successive; lo stato della zona è ricalcolato e l'indicatore di controllo in corso è rimosso. |
| AC-US86-05 | Il sistema propone la chiusura delle segnalazioni collegate e chiude l'eventuale emergenza collegata. |
| AC-US86-06 | Se il lavoro era stato sollecitato, il sistema registra che è stato eseguito a seguito del sollecito e non consente più di registrare una penale per quel sollecito. |
| AC-US86-07 | Il controllo è registrato entro 2 secondi per almeno il 95% delle richieste (RNF-03) ed è riportato nel registro delle azioni. |

**Flusso principale**
1. Il DEC richiede di registrare un controllo su un lavoro.
2. Il DEC inserisce data, elementi controllati, note e fotografie e indica esito positivo.
3. Il DEC conferma data di esecuzione e costo finale.
4. Il sistema chiude il lavoro, aggiorna storico, scadenze e stato della zona.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è il passaggio che conferma l'esecuzione dei lavori e alimenta lo stato delle zone; senza di esso le zone resterebbero in «controllo in corso».

**Note e aspetti da chiarire**
- Nessuno.

---

### US-87 – Registrare un controllo con esito positivo con riserva
**Collegamenti:** RF-20; UC-73, UC-75  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-73 – Registrare un controllo; UC-75 – Registrare un controllo con esito positivo con riserva

> Come **DEC**, voglio **registrare un controllo positivo con riserva descrivendo le carenze non bloccanti**, in modo da **chiudere un lavoro sostanzialmente eseguito senza perdere traccia di ciò che non era perfetto**.

**Descrizione.** Il controllo positivo con riserva ha gli stessi effetti di quello positivo (US-86), ma richiede la descrizione della riserva, che resta visibile nello storico. Il DEC può creare un intervento integrativo per le carenze.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US87-01 | Il sistema richiede la descrizione della riserva e non registra il controllo senza di essa. |
| AC-US87-02 | Il controllo positivo con riserva produce gli stessi effetti del controllo positivo (AC-US86-03…AC-US86-06). |
| AC-US87-03 | La riserva è visibile nel dettaglio del lavoro e nello storico. |
| AC-US87-04 | Dopo la registrazione il DEC può creare un intervento per le carenze rilevate, con i dati del controllo già indicati (US-67). |

**Flusso principale**
1. Il DEC registra un controllo e indica esito positivo con riserva.
2. Il DEC descrive la riserva e conferma.
3. Il sistema chiude il lavoro registrando la riserva.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** documenta le carenze minori, utili nei rapporti con la ditta, senza bloccare la chiusura del lavoro.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-88 – Registrare un controllo con esito negativo
**Collegamenti:** RF-20, RF-19; UC-73, UC-76  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-73 – Registrare un controllo; UC-76 – Registrare un controllo con esito negativo

> Come **DEC**, voglio **registrare l'esito negativo di un controllo con le carenze rilevate e sollecitare subito la ditta**, in modo che **il lavoro resti aperto finché non viene eseguito correttamente**.

**Descrizione.** Il DEC descrive le carenze (lavoro non eseguito o correzioni da eseguire). Il sistema mantiene aperto il lavoro, fa concorrere il controllo negativo allo stato della zona e avvia il sollecito alla ditta. Se un sollecito precedente non è stato rispettato, propone anche la registrazione di una penale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US88-01 | Il sistema richiede la descrizione delle carenze rilevate e non registra il controllo senza di essa. |
| AC-US88-02 | Dopo la registrazione l'intervento torna «in corso» oppure la lavorazione a corpo resta da eseguire. |
| AC-US88-03 | La zona mantiene lo stato precedente e il controllo negativo concorre al calcolo del suo stato. |
| AC-US88-04 | Il sistema avvia l'invio del sollecito alla ditta con le carenze rilevate (US-84). |
| AC-US88-05 | Se l'invio del sollecito non riesce, il controllo resta registrato e il lavoro compare nella dashboard come «sollecito da inviare». |
| AC-US88-06 | Se per lo stesso lavoro era già stato inviato un sollecito con termine scaduto, il sistema propone di registrare una penale (US-89), in alternativa o in aggiunta a un nuovo sollecito. |

**Flusso principale**
1. Il DEC registra un controllo e indica esito negativo.
2. Il DEC descrive le carenze e conferma.
3. Il sistema mantiene aperto il lavoro e ricalcola lo stato della zona.
4. Il sistema avvia il sollecito alla ditta.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** impedisce che lavori non eseguiti risultino chiusi e avvia la procedura prevista dal contratto.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-89 – Registrare una penale
**Collegamenti:** RF-20, RF-21, RF-26; UC-77  
**Epic:** G – Interventi, contratti e rapporti con le ditte  
**Attore:** DEC  
**Use Case di riferimento:** UC-77 – Registrare una penale

> Come **DEC**, voglio **registrare l'applicazione di una penale a una ditta che non ha eseguito un lavoro dopo il sollecito, indicandone il motivo e il sollecito di riferimento**, in modo da **documentare l'inadempienza nel rispetto del contratto**.

**Descrizione.** Per un lavoro con controllo negativo e almeno un sollecito non seguito dall'esecuzione, il DEC registra la penale scegliendo il sollecito di riferimento e indicando il motivo. L'importo non è calcolato né gestito da Treento. Una penale registrata per errore può essere annullata, ma non cancellata.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US89-01 | Il sistema consente di registrare una penale solo per un lavoro con controllo negativo e con almeno un sollecito inviato non seguito dall'esecuzione; in mancanza di un sollecito impedisce la registrazione e propone di inviarne uno. |
| AC-US89-02 | Il DEC indica il sollecito a cui la penale si riferisce e il motivo; il sistema non procede senza motivo. |
| AC-US89-03 | La penale è registrata con data e autore e collegata a lavoro, ditta, contratto e sollecito; il sistema non richiede né calcola alcun importo. |
| AC-US89-04 | La penale è conteggiata negli indicatori per ditta e per lotto (RF-21). |
| AC-US89-05 | Una penale registrata per errore può essere annullata indicandone il motivo; resta consultabile come annullata e non viene cancellata. |
| AC-US89-06 | Registrazione e annullamento della penale sono riportati nel registro delle azioni. |

**Flusso principale**
1. Il DEC richiede di registrare una penale per un lavoro con controllo negativo.
2. Il sistema verifica la presenza di solleciti e li mostra.
3. Il DEC sceglie il sollecito di riferimento e inserisce il motivo.
4. Il sistema registra la penale e aggiorna gli indicatori.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** la penale è l'ultima tutela del Comune verso le ditte inadempienti; registrarla con il sollecito di riferimento la rende difendibile in caso di contestazione.

**Note e aspetti da chiarire**
- Nessuno.

---

## Riepilogo delle User Story – RF-16…RF-20

| ID | User Story | Attore | Use Case di riferimento | SP | Valore | Motivazione |
|---|---|---|---|---|---|---|
| US-67 | Creare un intervento | DEC | UC-55, UC-56 | 3 | ★★★★★ Molto alto | Non tutti i lavori nascono dai consigli; il DEC deve poter disporre direttamente quelli necessari. |
| US-68 | Sapere con quale contratto e quale ditta eseguire un intervento | DEC | UC-55 | 5 | ★★★★★ Molto alto | Con 7 lotti e diversi appalti, sapere subito quale contratto si applica evita errori di affidamento e ordini a ditte non titolari. |
| US-69 | Creare un intervento urgente per un'emergenza | DEC | UC-57 | 2 | ★★★★★ Molto alto | Nelle emergenze ogni passaggio risparmiato riduce il tempo di messa in sicurezza. |
| US-70 | Chiedere al RUP una variante o un nuovo affidamento | DEC | UC-58 | 3 | ★★★★★ Molto alto | Garantisce il rispetto del Codice dei contratti pubblici e rende tracciabile un passaggio oggi svolto per email o a voce. |
| US-71 | Consultare le richieste in attesa di decisione | RUP | UC-59 | 2 | ★★★★☆ Alto | Offre al RUP una visione completa delle richieste aperte e ne evita la dispersione. |
| US-72 | Accogliere una richiesta del DEC | RUP | UC-60 | 2 | ★★★★★ Molto alto | È la decisione che sblocca i lavori non previsti, nel rispetto delle competenze del RUP. |
| US-73 | Respingere una richiesta del DEC | RUP | UC-61 | 2 | ★★★★☆ Alto | Completa il processo decisionale del RUP e lascia traccia delle ragioni del rifiuto. |
| US-74 | Associare il contratto di affidamento a un intervento | DEC | UC-62 | 2 | ★★★★☆ Alto | Collega la decisione del RUP all'ordine effettivo, mantenendo la tracciabilità contrattuale. |
| US-75 | Preparare un ordine di lavoro dal modello | DEC | UC-63, UC-64 | 5 | ★★★★★ Molto alto | L'ordine è l'atto con cui il DEC dispone i lavori a misura; un modello precompilato riduce tempi ed errori formali. |
| US-76 | Ottenere una proposta per il contenuto dell'ordine | DEC | UC-65 | 5 | ★★★★☆ Alto | Riduce il tempo di scrittura degli ordini; il DEC resta responsabile del contenuto («il sistema propone, la persona decide»). |
| US-77 | Inviare l'ordine alla ditta | DEC | UC-66 | 3 | ★★★★★ Molto alto | Chiude il processo di ordine all'interno di Treento, con prova dell'invio e collegamento all'intervento. |
| US-78 | Ricevere le risposte delle ditte collegate all'intervento | DEC | UC-67 | 5 | ★★★★☆ Alto | Riunisce la corrispondenza con le ditte, oggi dispersa nelle caselle email, nella scheda dell'intervento. |
| US-79 | Associare manualmente una risposta non riconosciuta | DEC | UC-69 | 2 | ★★★☆☆ Medio | Copre i casi in cui le ditte rispondono senza riferimenti, frequenti nella corrispondenza reale. |
| US-80 | Consultare la corrispondenza di un lavoro | DEC, RUP | UC-68 | 2 | ★★★★☆ Alto | La corrispondenza è la base documentale per controlli, solleciti e penali. |
| US-81 | Aggiornare lo stato di un intervento | DEC | UC-70 | 3 | ★★★★★ Molto alto | L'avanzamento dei lavori determina ritardi, controlli e indicatori. |
| US-82 | Annullare un intervento non ancora ordinato | DEC | UC-70 | 2 | ★★★☆☆ Medio | Evita interventi «bloccati» che falserebbero dashboard e indicatori. |
| US-83 | Riconoscere i lavori in ritardo | DEC | UC-78 | 2 | ★★★★☆ Alto | Il ritardo è il presupposto per solleciti e penali; individuarlo automaticamente evita che passi inosservato. |
| US-84 | Sollecitare una ditta | DEC | UC-71 | 3 | ★★★★★ Molto alto | È lo strumento con cui il DEC fa rispettare il contratto e la condizione necessaria per applicare penali. |
| US-85 | Sapere quali lavori controllare | DEC | UC-72 | 3 | ★★★★☆ Alto | Il controllo è ciò che chiude i lavori e aggiorna lo stato reale delle zone; l'elenco aiuta a pianificare i sopralluoghi. |
| US-86 | Registrare un controllo con esito positivo | DEC | UC-73, UC-74 | 5 | ★★★★★ Molto alto | È il passaggio che conferma l'esecuzione dei lavori e alimenta lo stato delle zone; senza di esso le zone resterebbero in «controllo in corso». |
| US-87 | Registrare un controllo con esito positivo con riserva | DEC | UC-73, UC-75 | 2 | ★★★☆☆ Medio | Documenta le carenze minori, utili nei rapporti con la ditta, senza bloccare la chiusura del lavoro. |
| US-88 | Registrare un controllo con esito negativo | DEC | UC-73, UC-76 | 3 | ★★★★★ Molto alto | Impedisce che lavori non eseguiti risultino chiusi e avvia la procedura prevista dal contratto. |
| US-89 | Registrare una penale | DEC | UC-77 | 3 | ★★★★☆ Alto | La penale è l'ultima tutela del Comune verso le ditte inadempienti; registrarla con il sollecito di riferimento la rende difendibile in caso di contestazione. |
| | **Totale stimato** | | | **69 SP** | | |

---

# Epic H – Controllo e pianificazione

Requisiti RF-21…RF-23 · User Story US-90…US-102 · 44 SP

## RF-21 – Dashboard lavori e indicatori

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-78 – Consultare la dashboard lavori | Vedere interventi e lavorazioni a corpo, ritardi e controlli in attesa | US-83 – Riconoscere i lavori in ritardo<br>US-90 – Tenere sotto controllo i lavori dalla dashboard |
| UC-79 – Consultare gli indicatori | Leggere tempi, spese, controlli negativi, solleciti, penali, stati, qualità dei consigli | US-91 – Valutare l'operato delle ditte con gli indicatori<br>US-92 – Valutare la gestione del verde con gli indicatori<br>US-93 – Conoscere la spesa per lavori<br>US-95 – Esportare gli indicatori |
| UC-80 – Filtrare gli indicatori | Restringere per periodo, lotto, zona e ditta | US-94 – Filtrare e confrontare gli indicatori |

### US-90 – Tenere sotto controllo i lavori dalla dashboard
**Collegamenti:** RF-21, RF-19, RF-20; UC-78  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-78 – Consultare la dashboard lavori

> Come **DEC o RUP**, voglio **vedere in un'unica dashboard tutti gli interventi e le lavorazioni a corpo in scadenza, con in evidenza quelli in ritardo e quelli da controllare**, in modo da **capire subito su quali lavori occorre agire**.

**Descrizione.** La dashboard elenca gli interventi con i dati principali e lo stato e, separatamente, le lavorazioni a corpo in scadenza o scadute e non eseguite. I lavori in ritardo, in attesa di controllo o con controllo negativo e sollecito in corso sono messi in evidenza. Il DEC può agire direttamente sui lavori; per il RUP sono evidenziate le richieste in attesa della sua decisione.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US90-01 | La dashboard mostra gli interventi con zona, lotto, tipo, contratto, ditta, date, costo quando applicabile e stato. |
| AC-US90-02 | La dashboard mostra separatamente le lavorazioni a corpo previste dai contratti in scadenza o scadute e non risultate eseguite. |
| AC-US90-03 | I lavori in ritardo, quelli in attesa di controllo e quelli con controllo negativo e sollecito in corso sono messi in evidenza con un simbolo e un testo, non solo con il colore. |
| AC-US90-04 | La dashboard mostra il numero di lavori per stato e per lotto e consente di filtrare per stato, lotto, zona, ditta, contratto e periodo. |
| AC-US90-05 | Selezionando un lavoro l'utente ne apre il dettaglio; il DEC può sollecitare la ditta o registrare un controllo direttamente dalla dashboard. |
| AC-US90-06 | Per il RUP le operazioni sui lavori non sono disponibili e sono evidenziate le richieste in attesa della sua decisione. |
| AC-US90-07 | La dashboard si apre entro 2 secondi per almeno il 95% delle richieste (RNF-03). |

**Flusso principale**
1. L'utente accede alla dashboard dei lavori.
2. Il sistema mostra interventi e lavorazioni a corpo, con in evidenza quelli che richiedono attenzione.
3. L'utente filtra l'elenco o seleziona un lavoro.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** è lo strumento quotidiano con cui il DEC segue l'esecuzione dei contratti e il RUP ne ha visione d'insieme.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-91 – Valutare l'operato delle ditte con gli indicatori
**Collegamenti:** RF-21, RF-20; UC-79  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-79 – Consultare gli indicatori

> Come **DEC o RUP**, voglio **consultare indicatori sull'operato delle ditte, come tempi di risposta agli ordini, controlli negativi, solleciti e penali per ditta e per lotto**, in modo da **valutare l'esecuzione dei contratti con dati oggettivi**.

**Descrizione.** Il sistema calcola, per il periodo predefinito, il tempo medio di risposta delle ditte agli ordini e il numero di interventi, controlli con esito negativo, solleciti e penali, per ditta e per lotto. Ogni indicatore mostra i dati da cui è calcolato.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US91-01 | Il sistema mostra il tempo medio di risposta delle ditte agli ordini. |
| AC-US91-02 | Il sistema mostra, per ditta e per lotto, il numero di interventi, di controlli con esito negativo, di solleciti e di penali. |
| AC-US91-03 | Selezionando un indicatore l'utente vede il dettaglio e i dati da cui è calcolato. |
| AC-US91-04 | Se per un indicatore non ci sono dati nel periodo, il sistema mostra «dati non disponibili». |

**Flusso principale**
1. L'utente richiede gli indicatori sulle ditte.
2. Il sistema li calcola per il periodo predefinito e li mostra.
3. L'utente apre il dettaglio di un indicatore.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** risponde all'esigenza del Comune di controllare l'esecuzione dei contratti e documentare le inadempienze.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-92 – Valutare la gestione del verde con gli indicatori
**Collegamenti:** RF-21, RF-11, RF-15; UC-79  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-79 – Consultare gli indicatori

> Come **DEC o RUP**, voglio **consultare indicatori su segnalazioni, stato delle zone, interventi e consigli**, in modo da **capire se la gestione del verde sta migliorando e se i consigli del sistema sono affidabili**.

**Descrizione.** Il sistema mostra il tempo medio di risposta alle segnalazioni, la distribuzione delle zone per stato, il rapporto tra interventi programmati e urgenti, il numero di interventi in ritardo e la percentuale di consigli accettati e giudicati utili.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US92-01 | Il sistema mostra il tempo medio di risposta alle segnalazioni, distinto tra acquisizione → presa in carico e acquisizione → chiusura. |
| AC-US92-02 | Il sistema mostra la distribuzione delle zone per stato (verde, giallo, rosso, grigio). |
| AC-US92-03 | Il sistema mostra il numero di interventi programmati rispetto a quelli urgenti e il numero di interventi in ritardo. |
| AC-US92-04 | Il sistema mostra la percentuale di consigli accettati e quella di consigli giudicati utili (US-47). |
| AC-US92-05 | Selezionando un indicatore l'utente vede il dettaglio e i dati da cui è calcolato; se non ci sono dati nel periodo, il sistema lo indica. |

**Flusso principale**
1. L'utente richiede gli indicatori sulla gestione del verde.
2. Il sistema li calcola per il periodo predefinito e li mostra.
3. L'utente apre il dettaglio di un indicatore.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** consente di misurare i benefici di Treento e la qualità dei consigli nel tempo.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-93 – Conoscere la spesa per lavori
**Collegamenti:** RF-21, RF-12; UC-79  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-79 – Consultare gli indicatori

> Come **DEC o RUP**, voglio **conoscere la spesa per lavorazioni a misura e per lavori non previsti dal contratto, per periodo, lotto e tipologia di lavoro**, in modo da **controllare l'andamento della spesa rispetto ai contratti**.

**Descrizione.** Il sistema calcola la spesa sulla base dei costi finali, o preventivati quando il costo finale non è ancora disponibile, e la suddivide per periodo, lotto e tipologia di lavoro. Le lavorazioni a corpo non sono comprese, perché pagate a corpo dal contratto.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US93-01 | Il sistema mostra la spesa per lavorazioni a misura e quella per lavori non previsti dal contratto, separatamente. |
| AC-US93-02 | La spesa è suddivisa per periodo, lotto e tipologia di lavoro. |
| AC-US93-03 | Il sistema distingue la spesa calcolata su costi finali da quella calcolata su costi preventivati. |
| AC-US93-04 | Selezionando un valore l'utente vede gli interventi da cui è calcolato. |

**Flusso principale**
1. L'utente richiede gli indicatori di spesa.
2. Il sistema calcola e mostra la spesa per periodo, lotto e tipologia.
3. L'utente apre il dettaglio di un valore.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** supporta il RUP nella rendicontazione e nella valutazione delle varianti.

**Note e aspetti da chiarire**
- Decisione del team: la spesa calcolata su costi finali e quella calcolata su costi preventivati sono mostrate distinte (GAP-11).

---

### US-94 – Filtrare e confrontare gli indicatori
**Collegamenti:** RF-21; UC-80  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-80 – Filtrare gli indicatori

> Come **DEC o RUP**, voglio **filtrare gli indicatori per periodo, lotto, zona e ditta e confrontare due periodi, lotti o ditte**, in modo da **individuare differenze e tendenze**.

**Descrizione.** L'utente imposta i filtri e il sistema ricalcola tutti gli indicatori, indicando i filtri attivi. Può scegliere un secondo periodo, lotto o ditta di confronto per vedere i valori affiancati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US94-01 | Tutti gli indicatori possono essere filtrati per periodo, lotto, zona e ditta, anche combinando i criteri. |
| AC-US94-02 | Dopo il filtro il sistema ricalcola tutti gli indicatori e indica i filtri attivi. |
| AC-US94-03 | L'utente può scegliere un secondo periodo, lotto o ditta di confronto; il sistema mostra i valori affiancati. |
| AC-US94-04 | Se la data di inizio del periodo è successiva a quella di fine, il sistema lo segnala e non applica il filtro. |

**Flusso principale**
1. L'utente, consultando gli indicatori, imposta i filtri.
2. Il sistema ricalcola gli indicatori.
3. L'utente sceglie, se vuole, un termine di confronto.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** permette analisi mirate, ad esempio confrontare due lotti o lo stesso lotto in due stagioni.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-95 – Esportare gli indicatori
**Collegamenti:** RF-21; UC-79  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-79 – Consultare gli indicatori

> Come **DEC o RUP**, voglio **esportare gli indicatori consultati come documento di riepilogo**, in modo da **allegarli a relazioni e rendiconti**.

**Descrizione.** L'utente esporta gli indicatori con i filtri applicati in un documento di riepilogo.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US95-01 | L'utente può esportare gli indicatori consultati come documento di riepilogo. |
| AC-US95-02 | Il documento riporta i filtri applicati, il periodo e la data di generazione. |
| AC-US95-03 | L'esportazione è registrata nel registro delle azioni. |

**Flusso principale**
1. L'utente consulta gli indicatori, con gli eventuali filtri.
2. L'utente richiede l'esportazione.
3. Il sistema genera il documento con filtri, periodo e data di generazione.
4. Il sistema rende disponibile il documento e registra l'esportazione.

**Stima:** 1 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita di ricopiare i dati nei documenti ufficiali.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-22 – Calendario della manutenzione

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-81 – Consultare il calendario della manutenzione | Vedere lavorazioni a corpo e interventi programmati | US-96 – Consultare il calendario della manutenzione |
| UC-82 – Pianificare un intervento nel calendario | Fissare il periodo di esecuzione di un lavoro | US-97 – Pianificare un intervento nel calendario |
| UC-83 – Consultare le sovrapposizioni | Individuare lavori in conflitto nella stessa zona | US-98 – Individuare i lavori sovrapposti |
| UC-84 – Consultare carico di lavoro e spesa prevista | Valutare il lavoro e la spesa di un periodo e di un lotto | US-99 – Conoscere il carico di lavoro e la spesa prevista |

### US-96 – Consultare il calendario della manutenzione
**Collegamenti:** RF-22, RF-24, RF-25; UC-81  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-81 – Consultare il calendario della manutenzione

> Come **DEC o RUP**, voglio **vedere in un calendario le lavorazioni a corpo previste dai contratti e gli interventi programmati**, in modo da **sapere che cosa è previsto in ogni periodo e in ogni lotto**.

**Descrizione.** Il calendario riporta le scadenze delle lavorazioni a corpo generate dalle tempistiche dei contratti di ciascun lotto e gli interventi programmati. Per le zone e gli elementi non coperti da tempistiche contrattuali mostra le scadenze attese generate dalle frequenze configurate, distinguendole da quelle contrattuali.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US96-01 | Il calendario mostra le scadenze delle lavorazioni a corpo generate dalle tempistiche dei contratti di ciascun lotto (es. sfalci, potature, trattamenti, chiusura e riapertura delle fontane, apertura e chiusura degli impianti irrigui) e gli interventi programmati. |
| AC-US96-02 | Per zone ed elementi non coperti da tempistiche contrattuali il calendario mostra le scadenze attese generate dalle frequenze e dalle finestre stagionali configurate per la tipologia, distinte da quelle contrattuali. |
| AC-US96-03 | Ogni voce indica tipo di lavoro e stato (da eseguire, eseguita, in ritardo), anche non solo tramite il colore. |
| AC-US96-04 | L'utente può scegliere il periodo e filtrare per lotto, zona, ditta e tipo di lavoro. |
| AC-US96-05 | Selezionando una voce l'utente vede zona, contratto di riferimento ed eventuali controlli; il DEC può registrare un controllo, sollecitare la ditta, spostare la scadenza quando il contratto lo consente (US-107) o creare l'intervento per una scadenza non contrattuale. |

**Flusso principale**
1. L'utente accede al calendario.
2. Il sistema mostra il mese corrente con lavorazioni a corpo e interventi.
3. L'utente sceglie il periodo o filtra.
4. L'utente seleziona una voce e ne vede il dettaglio.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** rende visibili le tempistiche contrattuali, oggi da ricavare dai documenti di gara, e permette di pianificare i controlli.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-97 – Pianificare un intervento nel calendario
**Collegamenti:** RF-22, RF-16; UC-82  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC  
**Use Case di riferimento:** UC-82 – Pianificare un intervento nel calendario

> Come **DEC**, voglio **fissare nel calendario il periodo di esecuzione di un intervento**, in modo da **organizzare i lavori evitando conflitti con altre attività nella stessa zona**.

**Descrizione.** Il DEC sceglie il periodo di esecuzione vedendo il calendario della zona; il sistema segnala sovrapposizioni con altri lavori e il superamento della scadenza.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US97-01 | Il DEC può assegnare un periodo di esecuzione a un intervento non concluso, vedendo le lavorazioni a corpo e gli interventi già previsti sulla zona. |
| AC-US97-02 | Se nello stesso periodo e nella stessa zona è previsto un altro lavoro, il sistema lo mostra; il DEC può scegliere un altro periodo o confermare. |
| AC-US97-03 | Se il periodo supera la scadenza prevista dell'intervento, il sistema lo segnala e chiede conferma. |
| AC-US97-04 | Dopo la conferma l'intervento compare nel calendario e nella dashboard con il periodo programmato. |

**Flusso principale**
1. Il DEC seleziona un intervento e ne richiede la pianificazione.
2. Il sistema mostra il calendario della zona.
3. Il DEC sceglie il periodo e conferma.
4. Il sistema verifica le sovrapposizioni e salva la pianificazione.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** facilita la programmazione dei lavori a misura, in coordinamento con quelli a corpo.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-98 – Individuare i lavori sovrapposti
**Collegamenti:** RF-22; UC-83  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC  
**Use Case di riferimento:** UC-83 – Consultare le sovrapposizioni

> Come **DEC**, voglio **vedere i lavori che si sovrappongono, ad esempio ditte diverse nella stessa zona nello stesso periodo**, in modo da **evitare interferenze tra cantieri e lavori inutili**.

**Descrizione.** Nel calendario il DEC visualizza le sovrapposizioni del periodo, con zona, contratti e ditte coinvolte, e può ripianificare un intervento o spostare una scadenza quando il contratto lo consente.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US98-01 | Il sistema evidenzia nel calendario i lavori sovrapposti nella stessa zona e nello stesso periodo. |
| AC-US98-02 | Per ogni sovrapposizione il sistema mostra zona, periodo, contratti e ditte coinvolte. |
| AC-US98-03 | Dalla sovrapposizione il DEC può ripianificare un intervento (US-97) o spostare una scadenza a corpo quando il contratto lo consente (US-107). |
| AC-US98-04 | Se nel periodo non ci sono sovrapposizioni, il sistema lo indica. |

**Flusso principale**
1. Il DEC, nel calendario, richiede le sovrapposizioni del periodo.
2. Il sistema le evidenzia e le elenca.
3. Il DEC seleziona una sovrapposizione e, se necessario, ripianifica.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** con più appalti sulle stesse zone (lotto, potature, straordinari) le interferenze sono frequenti.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-99 – Conoscere il carico di lavoro e la spesa prevista
**Collegamenti:** RF-22, RF-21; UC-84  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-84 – Consultare carico di lavoro e spesa prevista

> Come **DEC o RUP**, voglio **vedere quanti lavori e quanta spesa sono previsti per periodo e per lotto**, in modo da **distribuire il lavoro e anticipare i fabbisogni di spesa**.

**Descrizione.** Dal calendario l'utente consulta, per ogni mese e per lotto, il numero di lavorazioni a corpo e di interventi previsti per tipo di lavoro e la spesa prevista per lavorazioni a misura e lavori non previsti, calcolata sui costi stimati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US99-01 | Il sistema mostra per ogni mese e per lotto il numero di lavorazioni a corpo previste e di interventi programmati, suddivisi per tipo di lavoro. |
| AC-US99-02 | Il sistema mostra la spesa prevista per lavorazioni a misura e per lavori non previsti dal contratto, sulla base dei costi stimati. |
| AC-US99-03 | Gli interventi senza costo stimato sono conteggiati separatamente come «costo non stimato». |

**Flusso principale**
1. L'utente, nel calendario, richiede carico di lavoro e spesa prevista per il periodo consultato.
2. Il sistema conta lavorazioni a corpo e interventi previsti per mese e per lotto.
3. Il sistema calcola la spesa prevista sui costi stimati e indica gli interventi senza costo stimato.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** aiuta a prevedere i periodi di maggiore attività e la spesa futura.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-23 – Notifiche e scadenze

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-85 – Ricevere una notifica | Essere avvisato di un evento (in app e, se alta priorità, per email) | US-100 – Essere avvisato degli eventi che richiedono attenzione<br>US-101 – Ricevere anche per email le notifiche urgenti |
| UC-86 – Consultare il centro notifiche | Rivedere tutte le notifiche ricevute | US-102 – Consultare il centro notifiche |
| UC-87 – Aprire l'oggetto di una notifica | Raggiungere direttamente zona, intervento, segnalazione o richiesta | US-102 – Consultare il centro notifiche |

### US-100 – Essere avvisato degli eventi che richiedono attenzione
**Collegamenti:** RF-23; UC-85  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-85 – Ricevere una notifica

> Come **DEC o RUP**, voglio **ricevere una notifica quando accade qualcosa che richiede una mia azione**, in modo da **non dover controllare continuamente il sistema per accorgermene**.

**Descrizione.** Il sistema genera una notifica al verificarsi degli eventi previsti da RF-23, con il livello di importanza configurato e il collegamento all'oggetto interessato, e la inserisce nel centro notifiche del destinatario.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US100-01 | Il DEC riceve una notifica per: intervento o lavorazione a corpo prossimi alla scadenza (inizialmente 3 giorni prima) o scaduti; zona passata allo stato rosso; segnalazione di emergenza; risposta di una ditta a un ordine o a un sollecito; intervento concluso in attesa di controllo; decisione del RUP su una richiesta; avvicinarsi dell'inizio di una finestra stagionale. |
| AC-US100-02 | Il RUP riceve una notifica per le richieste relative a lavori non previsti dal contratto in attesa di decisione e per i ritardi significativi (inizialmente oltre 15 giorni). |
| AC-US100-03 | Ogni notifica riporta la descrizione dell'evento, il livello di importanza configurato e il collegamento all'oggetto (zona, intervento, segnalazione, richiesta). |
| AC-US100-04 | La notifica è inserita nel centro notifiche del destinatario tra quelle non lette; se l'utente non è collegato, la trova al successivo accesso. |

**Flusso principale**
1. Si verifica un evento previsto.
2. Il sistema determina destinatari e livello di importanza.
3. Il sistema crea la notifica e la inserisce nel centro notifiche.
4. L'utente vede l'avviso nell'applicazione.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** scadenze, emergenze e risposte delle ditte richiedono un'azione tempestiva; le notifiche evitano che sfuggano.

**Note e aspetti da chiarire**
- Il preavviso per le scadenze imminenti e la soglia oltre la quale un ritardo è «significativo» per il RUP sono stati decisi dal team: 3 giorni di preavviso e ritardo significativo oltre 15 giorni; entrambi sono configurabili dall'amministratore (US-106) e sono stati aggiunti ai parametri di RF-24 (CLAR-12, GAP-10).

---

### US-101 – Ricevere anche per email le notifiche urgenti
**Collegamenti:** RF-23; UC-85  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-85 – Ricevere una notifica

> Come **DEC o RUP**, voglio **che le notifiche ad alta priorità, come le emergenze, siano evidenziate nell'applicazione e mi arrivino anche per email**, in modo da **esserne informato anche quando non sto usando Treento**.

**Descrizione.** Le notifiche ad alta priorità sono messe in evidenza nell'applicazione, anche all'accesso, e inoltrate per email tramite la posta elettronica istituzionale.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US101-01 | Le notifiche ad alta priorità sono messe in evidenza nell'applicazione rispetto alle altre, con icona e testo e non solo con il colore. |
| AC-US101-02 | Le notifiche ad alta priorità sono inoltrate anche all'indirizzo email del destinatario tramite la posta elettronica istituzionale. |
| AC-US101-03 | All'accesso il sistema mette in evidenza le notifiche ad alta priorità non lette. |
| AC-US101-04 | Se l'email non può essere inviata, il sistema ritenta e mantiene la notifica in evidenza nell'applicazione. |

**Flusso principale**
1. Il sistema genera una notifica ad alta priorità.
2. Il sistema la evidenzia nell'applicazione e la invia per email.
3. Il destinatario la legge nell'applicazione o nella posta.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** le emergenze riguardano la sicurezza pubblica e non possono dipendere dal fatto che il DEC sia collegato.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-102 – Consultare il centro notifiche
**Collegamenti:** RF-23; UC-86, UC-87  
**Epic:** H – Controllo e pianificazione  
**Attore:** DEC, RUP  
**Use Case di riferimento:** UC-86 – Consultare il centro notifiche; UC-87 – Aprire l'oggetto di una notifica

> Come **DEC o RUP**, voglio **rivedere tutte le notifiche ricevute e aprire direttamente l'oggetto a cui si riferiscono**, in modo da **gestirle in ordine di importanza senza cercare le informazioni altrove**.

**Descrizione.** Il centro notifiche elenca le notifiche per importanza e data, distinguendo lette e non lette. L'utente le filtra, le segna come lette e, selezionandone una, raggiunge direttamente la zona, l'intervento, la segnalazione o la richiesta collegata.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US102-01 | Il sistema mostra le notifiche in ordine di importanza e data, distinguendo con icona e testo il livello di importanza e lo stato letta/non letta. |
| AC-US102-02 | L'utente può filtrare le notifiche per livello di importanza, tipo di evento e stato e segnare una o più notifiche come lette; il numero di non lette si aggiorna. |
| AC-US102-03 | Selezionando una notifica l'utente apre l'oggetto collegato e la notifica risulta letta. |
| AC-US102-04 | Se l'oggetto collegato non è più disponibile o non è accessibile al ruolo, il sistema lo segnala. |
| AC-US102-05 | Se non ci sono notifiche, il sistema lo comunica. |

**Flusso principale**
1. L'utente apre il centro notifiche.
2. Il sistema mostra le notifiche.
3. L'utente filtra o seleziona una notifica.
4. Il sistema apre l'oggetto collegato e segna la notifica come letta.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** raccoglie in un punto le cose da fare e porta direttamente dove agire.

**Note e aspetti da chiarire**
- Nessuno.

---

# Epic I – Configurazione, contratti e tracciabilità

Requisiti RF-24…RF-26 · User Story US-103…US-119 · 48 SP

## RF-24 – Configurazione dei parametri

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-88 – Configurare il calcolo dello stato delle zone | Impostare pesi, soglie e limite dei dati non aggiornati | US-103 – Configurare il calcolo dello stato delle zone |
| UC-89 – Configurare tipologie, frequenze e finestre stagionali | Definire le manutenzioni attese in assenza di tempistiche contrattuali e la tolleranza di assegnazione degli elementi | US-104 – Configurare tipologie, frequenze e finestre stagionali |
| UC-90 – Configurare i modelli di ordine | Definire campi e allegati degli ordini per tipologia di lavoro | US-105 – Configurare i modelli di ordine e di sollecito |
| UC-91 – Configurare acquisizione segnalazioni e notifiche | Impostare periodo, intervallo di prevalenza, livelli di notifica, preavviso delle scadenze e soglia di ritardo | US-106 – Configurare acquisizione delle segnalazioni e notifiche |
| UC-92 – Spostare la scadenza di una lavorazione a corpo | Modificare una scadenza, solo se il contratto lo consente ed entro il margine previsto, con motivazione | US-107 – Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente |

Per tutte le User Story di configurazione vale la regola comune che ogni modifica è registrata con autore, data e valori precedenti (RF-26) e viene effettuata senza modificare il software né interromperne il servizio (RNF-10).

### US-103 – Configurare il calcolo dello stato delle zone
**Collegamenti:** RF-24, RF-09, RNF-10; UC-88  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-88 – Configurare il calcolo dello stato delle zone

> Come **amministratore**, voglio **modificare pesi dei fattori, soglie di stato e limite dei dati non aggiornati**, in modo da **adattare il calcolo dello stato alle regole concordate con il Comune**.

**Descrizione.** L'amministratore modifica i parametri del calcolo; il sistema ne verifica la coerenza, consente di simularne l'effetto prima di salvare e, al salvataggio, ricalcola lo stato delle zone. Una configurazione precedente può essere ripristinata.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US103-01 | L'amministratore può modificare i pesi dei fattori, le soglie verde/giallo/rosso e il limite oltre il quale i dati sono considerati non aggiornati. |
| AC-US103-02 | Il sistema non salva valori incoerenti (es. soglie non crescenti, pesi fuori dall'intervallo ammesso) e indica quali correggere. |
| AC-US103-03 | Prima di salvare l'amministratore può simulare la modifica e vedere quante zone cambierebbero stato. |
| AC-US103-04 | Al salvataggio il sistema ricalcola lo stato delle zone. |
| AC-US103-05 | L'amministratore può ripristinare una configurazione precedente. |

**Flusso principale**
1. L'amministratore richiede la configurazione del calcolo dello stato.
2. L'amministratore modifica i valori.
3. Il sistema verifica la coerenza e, se richiesto, simula l'effetto.
4. L'amministratore conferma.
5. Il sistema salva e ricalcola lo stato delle zone.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** i valori iniziali sono un'ipotesi; poterli regolare senza interventi sul software rende affidabile lo stato delle zone.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-104 – Configurare tipologie, frequenze e finestre stagionali
**Collegamenti:** RF-24, RF-22, RF-05, RF-06; UC-89  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-89 – Configurare tipologie, frequenze e finestre stagionali

> Come **amministratore**, voglio **definire le tipologie di zona e di elemento con le frequenze di manutenzione e le finestre stagionali**, in modo che **anche le zone e gli elementi non coperti da tempistiche contrattuali abbiano scadenze attese**.

**Descrizione.** Per ogni tipologia l'amministratore indica, per tipo di lavoro, la frequenza attesa e la finestra stagionale (es. ispezione periodica delle aree giochi non coperte da contratto). Alla modifica il sistema rigenera le sole scadenze non contrattuali e ricalcola lo stato delle zone interessate.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US104-01 | L'amministratore può aggiungere tipologie di zona e di elemento e indicare per ciascuna, per tipo di lavoro, frequenza attesa e finestra stagionale. |
| AC-US104-02 | Il sistema non salva dati non validi (es. finestra con fine precedente all'inizio) e indica quali correggere. |
| AC-US104-03 | Dopo la modifica il sistema rigenera le scadenze attese non contrattuali e ricalcola lo stato delle zone interessate; le scadenze generate dai contratti non cambiano. |
| AC-US104-04 | Una tipologia assegnata a zone o elementi non può essere eliminata, ma solo disattivata. |
| AC-US104-05 | L'amministratore può modificare la tolleranza dal confine usata per assegnare automaticamente gli elementi alle zone (inizialmente 2 metri, US-21); il nuovo valore si applica alle assegnazioni successive. |

**Flusso principale**
1. L'amministratore richiede la configurazione delle tipologie.
2. L'amministratore aggiunge una tipologia o modifica frequenze e finestre.
3. Il sistema verifica i dati e salva.
4. Il sistema rigenera le scadenze non contrattuali e ricalcola lo stato.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** completa le tempistiche dei contratti per gli elementi che non vi rientrano.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-105 – Configurare i modelli di ordine e di sollecito
**Collegamenti:** RF-24, RF-18, RF-19; UC-90  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-90 – Configurare i modelli di ordine

> Come **amministratore**, voglio **definire per ogni tipologia di lavoro il modello di ordine, con campi obbligatori e documenti da allegare, e il testo base dei solleciti**, in modo che **gli ordini e i solleciti inviati alle ditte siano uniformi e completi**.

**Descrizione.** L'amministratore modifica o crea i modelli partendo da quello generico. Il sistema verifica che il modello contenga i campi minimi e lo salva come nuova versione, usata solo per i nuovi ordini.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US105-01 | Per ogni tipologia di lavoro l'amministratore può definire testo base, campi obbligatori e documenti da allegare dell'ordine; per una tipologia senza modello può crearne uno a partire dal modello generico. |
| AC-US105-02 | Il sistema non salva un modello privo dei campi minimi (zona, contratto e voce di lavorazione, lavori, scadenza, riferimenti) e indica quelli mancanti. |
| AC-US105-03 | Ogni modifica crea una nuova versione del modello, usata per i nuovi ordini; gli ordini già inviati non cambiano. |
| AC-US105-04 | L'amministratore può modificare il testo base dei solleciti. |

**Flusso principale**
1. L'amministratore seleziona una tipologia di lavoro o il modello dei solleciti.
2. L'amministratore modifica il modello e conferma.
3. Il sistema verifica i campi minimi e salva la nuova versione.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** i modelli riflettono le regole formali del Comune e cambiano con i contratti; configurarli evita modifiche al software.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-106 – Configurare acquisizione delle segnalazioni e notifiche
**Collegamenti:** RF-24, RF-14, RF-15, RF-23; UC-91  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** Amministratore  
**Use Case di riferimento:** UC-91 – Configurare acquisizione segnalazioni e notifiche

> Come **amministratore**, voglio **impostare il periodo di acquisizione delle segnalazioni, l'intervallo entro cui la programmazione prevale e il livello di importanza di ogni tipo di notifica**, in modo da **adattare Treento agli accordi con il Comune**.

**Descrizione.** L'amministratore modifica i parametri (valori iniziali: acquisizione ogni 2 giorni, programmazione che prevale entro 7 giorni, preavviso di 3 giorni, ritardo significativo oltre 15 giorni); il sistema impedisce un periodo di acquisizione superiore a 7 giorni e applica i nuovi valori dalle successive acquisizioni e notifiche. Può anche verificare il collegamento con il portale delle segnalazioni.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US106-01 | L'amministratore può modificare il periodo di acquisizione delle segnalazioni, l'intervallo entro cui la programmazione prevale, il livello di importanza di ogni tipo di notifica, il preavviso delle notifiche di scadenza e la soglia oltre la quale un ritardo è significativo per il RUP. |
| AC-US106-02 | Il sistema non salva un periodo di acquisizione superiore a 7 giorni e lo segnala (CLAR-04). |
| AC-US106-03 | I nuovi valori si applicano dalle successive acquisizioni e notifiche. |
| AC-US106-04 | L'amministratore può verificare il collegamento con il portale delle segnalazioni e vederne l'esito. |

**Flusso principale**
1. L'amministratore richiede la configurazione di acquisizione e notifiche.
2. L'amministratore modifica i valori e conferma.
3. Il sistema verifica i valori e li salva.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** permette di regolare frequenza delle segnalazioni e urgenza delle notifiche senza interventi sul software.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-107 – Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente
**Collegamenti:** RF-24, RF-22, RF-25; UC-92  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** DEC  
**Use Case di riferimento:** UC-92 – Spostare la scadenza di una lavorazione a corpo

> Come **DEC**, voglio **spostare la data di una scadenza di una lavorazione a corpo entro il margine previsto dal contratto, ad esempio anticipare la chiusura delle fontane per un gelo precoce**, in modo da **adattare i lavori alle condizioni reali rispettando il contratto**.

**Descrizione.** Il DEC indica nuova data e motivazione per una scadenza non ancora eseguita. Il sistema la accetta solo se il contratto prevede un margine di modifica per quella lavorazione e se la nuova data vi rientra; altrimenti la scadenza non è modificabile. Le tempistiche del contratto non cambiano.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US107-01 | Il sistema mostra la data prevista, la tempistica contrattuale di riferimento e il margine di modifica previsto dal contratto. |
| AC-US107-02 | Se il contratto non prevede un margine di modifica per la lavorazione, il sistema informa il DEC che la scadenza non è modificabile (CLAR-03). |
| AC-US107-03 | Il sistema accetta la nuova data solo se rientra nel margine previsto dal contratto e se è indicata una motivazione. |
| AC-US107-04 | Il DEC può applicare lo spostamento alla stessa lavorazione su più zone dello stesso lotto. |
| AC-US107-05 | Dopo lo spostamento la data originaria e la motivazione sono conservate; calendario, dashboard e stato della zona sono aggiornati; le tempistiche del contratto non cambiano. |
| AC-US107-06 | Lo spostamento è registrato nel registro delle azioni. |

**Flusso principale**
1. Il DEC seleziona una scadenza di una lavorazione a corpo e ne richiede lo spostamento.
2. Il sistema mostra data, tempistica e margine del contratto.
3. Il DEC indica nuova data e motivazione.
4. Il sistema verifica il margine e salva la nuova data.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** consente di reagire a eventi meteorologici senza violare il contratto.

**Note e aspetti da chiarire**
- La comunicazione della nuova data alla ditta avviene con un sollecito o una comunicazione dalla scheda del lavoro (US-84).

---

## RF-25 – Anagrafica delle ditte e dei contratti

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-93 – Consultare ditte e contratti | Vedere ditte, contatti, contratti, lotti e lavorazioni | US-108 – Consultare ditte e contratti |
| UC-94 – Inserire o modificare una ditta | Registrare dati, contatti e competenze | US-109 – Registrare o aggiornare una ditta |
| UC-95 – Gestire i contratti | Registrare contratto, lotto, zone, periodo, DEC, lavorazioni a corpo (con tempistiche e margine di modifica) e a misura, varianti | US-110 – Registrare un contratto<br>US-111 – Registrare le lavorazioni a corpo di un contratto<br>US-112 – Registrare le lavorazioni a misura di un contratto<br>US-113 – Registrare una variante di contratto<br>US-114 – Aggiornare un contratto |
| UC-96 – Disattivare una ditta o un contratto | Escluderli dai nuovi interventi mantenendo lo storico | US-115 – Disattivare o riattivare una ditta o un contratto |

### US-108 – Consultare ditte e contratti
**Collegamenti:** RF-25; UC-93  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP, DEC, amministratore  
**Use Case di riferimento:** UC-93 – Consultare ditte e contratti

> Come **DEC, RUP o amministratore**, voglio **consultare le ditte incaricate e i contratti attivi con lotti, zone e lavorazioni comprese**, in modo da **sapere quale ditta opera su una zona e che cosa prevede il suo contratto**.

**Descrizione.** L'anagrafica mostra i contratti con tipo, lotto, ditta, periodo, DEC di riferimento e stato, e le ditte con contatti, competenze e contratti. Il dettaglio di un contratto riporta zone coperte, lavorazioni a corpo con tempistiche e margine, lavorazioni a misura con le voci, varianti e interventi collegati.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US108-01 | Il sistema mostra l'elenco dei contratti con tipo (servizio di manutenzione del verde, potature specializzate, lavori o manutenzioni straordinarie), lotto, ditta, periodo di validità, DEC di riferimento e stato (attivo, scaduto, disattivato). |
| AC-US108-02 | Il sistema mostra l'elenco delle ditte con ragione sociale, competenze e stato. |
| AC-US108-03 | L'utente può filtrare per tipo, lotto e ditta. |
| AC-US108-04 | Il dettaglio di un contratto mostra zone coperte, lavorazioni a corpo con tempistiche ed eventuale margine di modifica, lavorazioni a misura con le voci, varianti e interventi collegati. |
| AC-US108-05 | Il dettaglio di una ditta mostra contatti, competenze, contratti e numero di solleciti e penali. |
| AC-US108-06 | Le operazioni di modifica dell'anagrafica sono disponibili solo al RUP. |

**Flusso principale**
1. L'utente accede all'anagrafica di ditte e contratti.
2. Il sistema mostra i contratti o le ditte.
3. L'utente filtra e seleziona un contratto o una ditta.
4. Il sistema ne mostra il dettaglio.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** riunisce le informazioni contrattuali oggi contenute nei documenti di gara.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-109 – Registrare o aggiornare una ditta
**Collegamenti:** RF-25, RF-26; UC-94  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-94 – Inserire o modificare una ditta

> Come **RUP**, voglio **registrare o aggiornare i dati di una ditta incaricata dal Comune a partire dalla documentazione di gara**, in modo che **ordini e solleciti arrivino all'indirizzo corretto**.

**Descrizione.** Il RUP inserisce ragione sociale, partita IVA, contatti (compresa l'email per ordini e solleciti) e competenze. Il sistema impedisce ditte duplicate. Se cambia l'email di contatto, la nuova è usata per i nuovi invii e la precedente resta riconosciuta per le risposte già in corso.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US109-01 | Il RUP può inserire o modificare una ditta con ragione sociale, partita IVA, contatti (email per ordini e solleciti, telefono, referente) e competenze; il sistema non salva se mancano i dati obbligatori. |
| AC-US109-02 | Il sistema impedisce di registrare due ditte con la stessa partita IVA. |
| AC-US109-03 | Se cambia l'email per ordini e solleciti, il sistema usa la nuova per i nuovi invii e continua a riconoscere la precedente per le risposte già in corso. |
| AC-US109-04 | L'operazione è registrata con i valori precedenti. |

**Flusso principale**
1. Il RUP richiede l'inserimento o la modifica di una ditta.
2. Il RUP inserisce i dati e conferma.
3. Il sistema verifica i dati e l'unicità e salva la ditta.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** l'anagrafica delle ditte è necessaria per individuare i contratti e inviare ordini e solleciti.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-110 – Registrare un contratto
**Collegamenti:** RF-25, RF-16, RF-26; UC-95  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-95 – Gestire i contratti

> Come **RUP**, voglio **registrare un contratto con ditta, tipo, lotto, zone coperte, periodo di validità e DEC di riferimento**, in modo che **Treento sappia quale ditta opera su ogni zona e con quale contratto**.

**Descrizione.** Il RUP inserisce i dati generali del contratto ricavati dalla documentazione di gara e contrattuale. Il sistema verifica le date e impedisce che la stessa lavorazione sulle stesse zone sia coperta da due contratti dello stesso tipo nello stesso periodo. Le lavorazioni del contratto sono registrate con US-111 (a corpo) e US-112 (a misura).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US110-01 | Il RUP può registrare un contratto con riferimento, tipo (servizio di manutenzione del verde, potature specializzate, lavori o manutenzioni straordinarie), ditta, lotto, data di inizio e di fine, DEC di riferimento e zone coperte; per un contratto di lotto sono coperte tutte le zone del lotto. |
| AC-US110-02 | Per un contratto di lotto il sistema impedisce di selezionare zone appartenenti ad altri lotti. |
| AC-US110-03 | Il sistema non salva il contratto se le date non sono coerenti e indica l'errore. |
| AC-US110-04 | Il sistema non salva il contratto se la stessa lavorazione sulle stesse zone è già coperta da un altro contratto dello stesso tipo nello stesso periodo, e mostra il contratto in conflitto. |
| AC-US110-05 | Dopo il salvataggio il contratto attivo è usato per individuare contratto e ditta dei nuovi interventi (US-68). |
| AC-US110-06 | L'operazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il RUP richiede l'inserimento di un nuovo contratto.
2. Il RUP inserisce i dati generali e seleziona le zone coperte.
3. Il sistema verifica date e sovrapposizioni con altri contratti.
4. Il sistema salva il contratto e registra l'operazione.

**Stima:** 3 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** i contratti sono la base di stato delle zone, consigli, calendario e ordini; senza di essi Treento non sa a quale ditta rivolgersi.

**Note e aspetti da chiarire**
- L'acquisizione automatica dei dati dal documento del contratto è uno sviluppo futuro (CLAR-02).

---

### US-111 – Registrare le lavorazioni a corpo di un contratto
**Collegamenti:** RF-25, RF-22, RF-24; UC-95  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-95 – Gestire i contratti

> Come **RUP**, voglio **registrare per un contratto le lavorazioni a corpo con le tempistiche previste e l'eventuale margine di modifica delle scadenze**, in modo che **Treento generi le scadenze nel calendario e il DEC possa controllarne l'esecuzione**.

**Descrizione.** Per ogni lavorazione a corpo il RUP indica la tempistica prevista dal contratto (frequenza o periodo entro cui eseguirla, ad esempio la chiusura delle fontane entro una data) e, se il contratto lo prevede, il margine entro cui il DEC può spostarne le scadenze. Al salvataggio il sistema genera nel calendario le scadenze per le zone coperte.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US111-01 | Il RUP può inserire per un contratto le lavorazioni a corpo, ciascuna con la tempistica prevista (frequenza oppure periodo entro cui eseguirla). |
| AC-US111-02 | Per ogni lavorazione a corpo il RUP può indicare il margine entro cui il DEC può modificarne le scadenze; in assenza di margine le scadenze non sono modificabili (US-107). |
| AC-US111-03 | Al salvataggio il sistema genera nel calendario le scadenze delle lavorazioni a corpo per le zone coperte dal contratto. |
| AC-US111-04 | Il sistema non salva tempistiche non valide (ad esempio un periodo con fine precedente all'inizio o esterno alla validità del contratto) e indica quali correggere. |
| AC-US111-05 | Se le tempistiche vengono modificate, il sistema rigenera le scadenze future; le scadenze già eseguite non cambiano. |
| AC-US111-06 | L'operazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il RUP seleziona un contratto e ne richiede la registrazione delle lavorazioni a corpo.
2. Il RUP inserisce le lavorazioni con tempistiche e margine di modifica.
3. Il sistema verifica i dati e li salva.
4. Il sistema genera le scadenze nel calendario.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** le lavorazioni a corpo non vengono ordinate: solo conoscendone le tempistiche Treento può segnalare quelle scadute e non eseguite.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-112 – Registrare le lavorazioni a misura di un contratto
**Collegamenti:** RF-25, RF-16, RF-18; UC-95  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-95 – Gestire i contratti

> Come **RUP**, voglio **registrare per un contratto le lavorazioni a misura con le relative voci**, in modo che **il DEC possa ordinare alla ditta soltanto i lavori previsti dal contratto**.

**Descrizione.** Il RUP inserisce le voci delle lavorazioni a misura comprese nel contratto. Il sistema le usa per classificare i nuovi interventi e per indicare la voce di lavorazione negli ordini.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US112-01 | Il RUP può inserire per un contratto le lavorazioni a misura con le relative voci. |
| AC-US112-02 | Le voci registrate sono usate per classificare un nuovo intervento come lavorazione a misura prevista dal contratto (US-68) e sono indicate nella preparazione dell'ordine (US-75). |
| AC-US112-03 | Un tipo di lavoro che non rientra né nelle lavorazioni a corpo né in quelle a misura dei contratti attivi sulla zona è trattato come lavoro non previsto dal contratto. |
| AC-US112-04 | L'operazione è registrata nel registro delle azioni. |

**Flusso principale**
1. Il RUP seleziona un contratto e ne richiede la registrazione delle lavorazioni a misura.
2. Il RUP inserisce le voci di lavorazione.
3. Il sistema verifica i dati, li salva e registra l'operazione.

**Stima:** 2 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** distingue i lavori che il DEC può ordinare direttamente da quelli che richiedono la decisione del RUP.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-113 – Registrare una variante di contratto
**Collegamenti:** RF-25, RF-17; UC-95  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-95 – Gestire i contratti

> Come **RUP**, voglio **registrare una variante di un contratto esistente collegandola alla richiesta accolta**, in modo che **il DEC possa ordinare il lavoro non previsto con il contratto aggiornato**.

**Descrizione.** Concluso l'affidamento al di fuori del sistema, il RUP registra le lavorazioni aggiunte o modificate dalla variante con il riferimento alla richiesta accolta. Il sistema conserva la versione precedente del contratto e notifica il DEC che può associare la variante all'intervento (US-74).

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US113-01 | Il RUP può registrare una variante di un contratto attivo indicando le lavorazioni aggiunte o modificate e il riferimento alla richiesta accolta. |
| AC-US113-02 | Il sistema aggiorna il contratto conservando la versione precedente, consultabile nel dettaglio del contratto. |
| AC-US113-03 | Dopo la registrazione il DEC richiedente riceve una notifica che può associare la variante all'intervento. |
| AC-US113-04 | La variante è registrata nel registro delle azioni. |

**Flusso principale**
1. Il RUP seleziona un contratto e richiede di registrare una variante.
2. Il RUP indica lavorazioni e richiesta di riferimento e conferma.
3. Il sistema aggiorna il contratto e notifica il DEC.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** chiude il percorso dei lavori non previsti e mantiene la storia delle modifiche contrattuali.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-114 – Aggiornare un contratto
**Collegamenti:** RF-25, RF-22; UC-95  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-95 – Gestire i contratti

> Come **RUP**, voglio **modificare i dati di un contratto, ad esempio il DEC di riferimento o la data di fine**, in modo che **Treento rispecchi le decisioni prese sul contratto**.

**Descrizione.** Il RUP modifica i dati di un contratto esistente, ad esempio quando cambia il DEC di riferimento o il contratto termina in anticipo. Il sistema aggiorna di conseguenza le scadenze future nel calendario.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US114-01 | Il RUP può modificare i dati di un contratto, compresi DEC di riferimento e data di fine; si applicano le stesse verifiche dell'inserimento (AC-US110-03, AC-US110-04). |
| AC-US114-02 | Se la data di fine viene anticipata, il sistema rimuove dal calendario le scadenze a corpo successive alla nuova data. |
| AC-US114-03 | Il nuovo DEC di riferimento è riportato nel dettaglio del contratto e nella preparazione dei nuovi ordini; gli ordini già inviati non cambiano. |
| AC-US114-04 | La modifica è registrata con i valori precedenti. |

**Flusso principale**
1. Il RUP seleziona un contratto e ne richiede la modifica.
2. Il RUP aggiorna i dati e conferma.
3. Il sistema verifica i dati, salva e aggiorna il calendario.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** mantiene allineati contratti e responsabilità, ad esempio quando un DEC lascia l'ufficio (US-09).

**Note e aspetti da chiarire**
- Nessuno.

---

### US-115 – Disattivare o riattivare una ditta o un contratto
**Collegamenti:** RF-25, RF-26; UC-96  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-96 – Disattivare una ditta o un contratto

> Come **RUP**, voglio **disattivare una ditta o un contratto che non deve più essere usato, e poterlo riattivare**, in modo da **escluderlo dai nuovi interventi senza perdere lo storico**.

**Descrizione.** Il RUP disattiva una ditta o un contratto indicando la motivazione. La ditta o il contratto non sono più proposti per nuovi interventi ma restano associati a quelli registrati; per un contratto disattivato il sistema rimuove le scadenze a corpo future.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US115-01 | Il sistema richiede conferma e motivazione e segnala gli interventi aperti e le scadenze future collegati. |
| AC-US115-02 | Una ditta o un contratto disattivati non sono più proposti per nuovi interventi, ma restano associati agli interventi già registrati. |
| AC-US115-03 | Disattivando un contratto il sistema rimuove dal calendario le sue scadenze a corpo future. |
| AC-US115-04 | Disattivando una ditta con contratti attivi, il sistema propone di disattivare anche i contratti. |
| AC-US115-05 | Il RUP può riattivare una ditta o un contratto disattivati; per un contratto riattivato il sistema rigenera le scadenze a corpo future. |
| AC-US115-06 | Disattivazione e riattivazione sono registrate nel registro delle azioni. |

**Flusso principale**
1. Il RUP richiede la disattivazione di una ditta o di un contratto.
2. Il sistema segnala interventi e scadenze collegati e chiede la motivazione.
3. Il RUP conferma.
4. Il sistema disattiva la ditta o il contratto e aggiorna il calendario.

**Stima:** 3 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** evita ordini a ditte o su contratti non più validi, mantenendo la documentazione dei lavori passati.

**Note e aspetti da chiarire**
- Nessuno.

---

## RF-26 – Registro delle azioni

**Dagli Use Case alle User Story**

| Use Case | Obiettivo dell'utente | User Story individuate |
|---|---|---|
| UC-97 – Consultare il registro delle azioni | Ricostruire le azioni svolte | US-116 – Avere traccia non modificabile delle azioni significative<br>US-117 – Consultare il registro delle azioni |
| UC-98 – Filtrare il registro | Restringere per autore, periodo, tipo di azione, oggetto | US-118 – Filtrare il registro delle azioni<br>US-119 – Esportare il registro delle azioni |

### US-116 – Avere traccia non modificabile delle azioni significative
**Collegamenti:** RF-26, RNF-08; UC-97  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP  
**Use Case di riferimento:** UC-97 – Consultare il registro delle azioni

> Come **RUP**, voglio **che ogni azione significativa svolta in Treento sia registrata con autore, data e ora e oggetto, senza possibilità di modificarla**, in modo da **poter dimostrare chi ha fatto cosa in caso di contestazioni con le ditte**.

**Descrizione.** Il sistema registra automaticamente le azioni elencate in RF-26, comprese le operazioni tecniche dell'amministratore, contrassegnate come tali. Nessun utente, nemmeno l'amministratore, può modificare o cancellare le voci, che sono conservate per almeno 10 anni.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US116-01 | Il sistema registra le azioni su zone, confini ed elementi; le decisioni sui consigli; creazione, invio e cambi di stato degli interventi; richieste al RUP e decisioni; controlli, solleciti e penali; modifiche di configurazione, contratti e account. |
| AC-US116-02 | Ogni voce riporta autore, data e ora, tipo di azione, oggetto e, quando applicabile, valori precedenti e successivi. |
| AC-US116-03 | Le operazioni svolte dall'amministratore con l'accesso tecnico sono registrate e contrassegnate come tali. |
| AC-US116-04 | Nessun utente, compreso l'amministratore, può modificare o cancellare una voce del registro. |
| AC-US116-05 | Le voci sono conservate per almeno 10 anni (RNF-08). |

**Flusso principale**
1. Un utente svolge un'azione significativa.
2. Il sistema registra autore, data e ora, tipo di azione e oggetto, con i valori precedenti e successivi.
3. Il sistema conserva la voce senza consentirne la modifica o la cancellazione.

**Stima:** 5 SP · **Valore:** ★★★★★ Molto alto  
**Motivazione del valore:** ordini, controlli, solleciti e penali hanno rilevanza amministrativa; la loro tracciabilità tutela il Comune.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-117 – Consultare il registro delle azioni
**Collegamenti:** RF-26; UC-97  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP, amministratore  
**Use Case di riferimento:** UC-97 – Consultare il registro delle azioni

> Come **RUP o amministratore**, voglio **consultare il registro delle azioni e la cronologia di un singolo oggetto**, in modo da **ricostruire chi ha fatto cosa e quando**.

**Descrizione.** Il RUP e l'amministratore consultano le voci più recenti e il dettaglio di ciascuna; dalla scheda di un oggetto (es. una zona o un intervento) possono aprire direttamente la sua cronologia.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US117-01 | Il registro è consultabile solo dal RUP e dall'amministratore. |
| AC-US117-02 | Il sistema mostra le voci più recenti con data e ora, autore, tipo di azione e oggetto, distinguendo le operazioni tecniche dell'amministratore. |
| AC-US117-03 | Il dettaglio di una voce mostra i valori precedenti e successivi quando applicabile e il collegamento all'oggetto. |
| AC-US117-04 | Dalla scheda di un oggetto l'utente può aprire il registro già filtrato su quell'oggetto. |

**Flusso principale**
1. L'utente accede al registro delle azioni.
2. Il sistema mostra le voci più recenti.
3. L'utente seleziona una voce e ne vede il dettaglio.

**Stima:** 3 SP · **Valore:** ★★★★☆ Alto  
**Motivazione del valore:** rende utilizzabile la tracciabilità per verifiche e contestazioni.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-118 – Filtrare il registro delle azioni
**Collegamenti:** RF-26; UC-98  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP, amministratore  
**Use Case di riferimento:** UC-98 – Filtrare il registro

> Come **RUP o amministratore**, voglio **filtrare il registro per autore, periodo, tipo di azione e oggetto**, in modo da **trovare rapidamente le azioni che mi interessano**.

**Descrizione.** L'utente imposta uno o più filtri e il sistema mostra solo le voci corrispondenti, indicando i filtri attivi.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US118-01 | L'utente può filtrare il registro per autore, periodo, tipo di azione e oggetto, anche combinando i criteri. |
| AC-US118-02 | Il sistema mostra solo le voci corrispondenti e indica i filtri attivi. |
| AC-US118-03 | Se nessuna voce corrisponde, il sistema lo comunica. |

**Flusso principale**
1. L'utente apre il registro delle azioni.
2. L'utente imposta i filtri.
3. Il sistema mostra le voci corrispondenti e indica i filtri attivi.

**Stima:** 2 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** il registro conterrà molte voci; i filtri lo rendono consultabile in pratica.

**Note e aspetti da chiarire**
- Nessuno.

---

### US-119 – Esportare il registro delle azioni
**Collegamenti:** RF-26; UC-98  
**Epic:** I – Configurazione, contratti e tracciabilità  
**Attore:** RUP, amministratore  
**Use Case di riferimento:** UC-98 – Filtrare il registro

> Come **RUP o amministratore**, voglio **esportare le voci filtrate del registro in forma tabellare**, in modo da **allegarle a una contestazione o a una verifica**.

**Descrizione.** L'utente esporta le voci filtrate; anche l'esportazione viene registrata.

**Criteri di accettazione**

| ID | Criterio di accettazione |
|---|---|
| AC-US119-01 | L'utente può esportare in forma tabellare le voci del registro visualizzate con i filtri attivi. |
| AC-US119-02 | Il file riporta i filtri applicati e la data di generazione. |
| AC-US119-03 | L'esportazione è a sua volta registrata nel registro delle azioni. |

**Flusso principale**
1. L'utente filtra il registro sulle voci di interesse.
2. L'utente richiede l'esportazione.
3. Il sistema genera il file con filtri applicati e data di generazione.
4. Il sistema rende disponibile il file e registra l'esportazione.

**Stima:** 1 SP · **Valore:** ★★★☆☆ Medio  
**Motivazione del valore:** fornisce una prova documentale da usare fuori dal sistema.

**Note e aspetti da chiarire**
- Nessuno.

---

## Riepilogo delle User Story – RF-21…RF-26

| ID | User Story | Attore | Use Case di riferimento | SP | Valore | Motivazione |
|---|---|---|---|---|---|---|
| US-90 | Tenere sotto controllo i lavori dalla dashboard | DEC, RUP | UC-78 | 5 | ★★★★★ Molto alto | È lo strumento quotidiano con cui il DEC segue l'esecuzione dei contratti e il RUP ne ha visione d'insieme. |
| US-91 | Valutare l'operato delle ditte con gli indicatori | DEC, RUP | UC-79 | 5 | ★★★★★ Molto alto | Risponde all'esigenza del Comune di controllare l'esecuzione dei contratti e documentare le inadempienze. |
| US-92 | Valutare la gestione del verde con gli indicatori | DEC, RUP | UC-79 | 3 | ★★★★☆ Alto | Consente di misurare i benefici di Treento e la qualità dei consigli nel tempo. |
| US-93 | Conoscere la spesa per lavori | DEC, RUP | UC-79 | 3 | ★★★★☆ Alto | Supporta il RUP nella rendicontazione e nella valutazione delle varianti. |
| US-94 | Filtrare e confrontare gli indicatori | DEC, RUP | UC-80 | 3 | ★★★☆☆ Medio | Permette analisi mirate, ad esempio confrontare due lotti o lo stesso lotto in due stagioni. |
| US-95 | Esportare gli indicatori | DEC, RUP | UC-79 | 1 | ★★★☆☆ Medio | Evita di ricopiare i dati nei documenti ufficiali. |
| US-96 | Consultare il calendario della manutenzione | DEC, RUP | UC-81 | 5 | ★★★★★ Molto alto | Rende visibili le tempistiche contrattuali, oggi da ricavare dai documenti di gara, e permette di pianificare i controlli. |
| US-97 | Pianificare un intervento nel calendario | DEC | UC-82 | 2 | ★★★☆☆ Medio | Facilita la programmazione dei lavori a misura, in coordinamento con quelli a corpo. |
| US-98 | Individuare i lavori sovrapposti | DEC | UC-83 | 3 | ★★★☆☆ Medio | Con più appalti sulle stesse zone (lotto, potature, straordinari) le interferenze sono frequenti. |
| US-99 | Conoscere il carico di lavoro e la spesa prevista | DEC, RUP | UC-84 | 3 | ★★★☆☆ Medio | Aiuta a prevedere i periodi di maggiore attività e la spesa futura. |
| US-100 | Essere avvisato degli eventi che richiedono attenzione | DEC, RUP | UC-85 | 5 | ★★★★★ Molto alto | Scadenze, emergenze e risposte delle ditte richiedono un'azione tempestiva; le notifiche evitano che sfuggano. |
| US-101 | Ricevere anche per email le notifiche urgenti | DEC, RUP | UC-85 | 3 | ★★★★★ Molto alto | Le emergenze riguardano la sicurezza pubblica e non possono dipendere dal fatto che il DEC sia collegato. |
| US-102 | Consultare il centro notifiche | DEC, RUP | UC-86, UC-87 | 3 | ★★★★☆ Alto | Raccoglie in un punto le cose da fare e porta direttamente dove agire. |
| US-103 | Configurare il calcolo dello stato delle zone | Amministratore | UC-88 | 3 | ★★★★☆ Alto | I valori iniziali sono un'ipotesi; poterli regolare senza interventi sul software rende affidabile lo stato delle zone. |
| US-104 | Configurare tipologie, frequenze e finestre stagionali | Amministratore | UC-89 | 3 | ★★★☆☆ Medio | Completa le tempistiche dei contratti per gli elementi che non vi rientrano. |
| US-105 | Configurare i modelli di ordine e di sollecito | Amministratore | UC-90 | 3 | ★★★☆☆ Medio | I modelli riflettono le regole formali del Comune e cambiano con i contratti; configurarli evita modifiche al software. |
| US-106 | Configurare acquisizione delle segnalazioni e notifiche | Amministratore | UC-91 | 2 | ★★★☆☆ Medio | Permette di regolare frequenza delle segnalazioni e urgenza delle notifiche senza interventi sul software. |
| US-107 | Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente | DEC | UC-92 | 3 | ★★★★☆ Alto | Consente di reagire a eventi meteorologici senza violare il contratto. |
| US-108 | Consultare ditte e contratti | RUP, DEC, amministratore | UC-93 | 3 | ★★★★☆ Alto | Riunisce le informazioni contrattuali oggi contenute nei documenti di gara. |
| US-109 | Registrare o aggiornare una ditta | RUP | UC-94 | 2 | ★★★★☆ Alto | L'anagrafica delle ditte è necessaria per individuare i contratti e inviare ordini e solleciti. |
| US-110 | Registrare un contratto | RUP | UC-95 | 3 | ★★★★★ Molto alto | I contratti sono la base di stato delle zone, consigli, calendario e ordini; senza di essi Treento non sa a quale ditta rivolgersi. |
| US-111 | Registrare le lavorazioni a corpo di un contratto | RUP | UC-95 | 5 | ★★★★★ Molto alto | Le lavorazioni a corpo non vengono ordinate: solo conoscendone le tempistiche Treento può segnalare quelle scadute e non eseguite. |
| US-112 | Registrare le lavorazioni a misura di un contratto | RUP | UC-95 | 2 | ★★★★☆ Alto | Distingue i lavori che il DEC può ordinare direttamente da quelli che richiedono la decisione del RUP. |
| US-113 | Registrare una variante di contratto | RUP | UC-95 | 3 | ★★★★☆ Alto | Chiude il percorso dei lavori non previsti e mantiene la storia delle modifiche contrattuali. |
| US-114 | Aggiornare un contratto | RUP | UC-95 | 2 | ★★★☆☆ Medio | Mantiene allineati contratti e responsabilità, ad esempio quando un DEC lascia l'ufficio (US-09). |
| US-115 | Disattivare o riattivare una ditta o un contratto | RUP | UC-96 | 3 | ★★★☆☆ Medio | Evita ordini a ditte o su contratti non più validi, mantenendo la documentazione dei lavori passati. |
| US-116 | Avere traccia non modificabile delle azioni significative | RUP | UC-97 | 5 | ★★★★★ Molto alto | Ordini, controlli, solleciti e penali hanno rilevanza amministrativa; la loro tracciabilità tutela il Comune. |
| US-117 | Consultare il registro delle azioni | RUP, amministratore | UC-97 | 3 | ★★★★☆ Alto | Rende utilizzabile la tracciabilità per verifiche e contestazioni. |
| US-118 | Filtrare il registro delle azioni | RUP, amministratore | UC-98 | 2 | ★★★☆☆ Medio | Il registro conterrà molte voci; i filtri lo rendono consultabile in pratica. |
| US-119 | Esportare il registro delle azioni | RUP, amministratore | UC-98 | 1 | ★★★☆☆ Medio | Fornisce una prova documentale da usare fuori dal sistema. |
| | **Totale stimato** | | | **92 SP** | | |

## Riepilogo complessivo della sezione 5

| Parte | Requisiti | User Story | Story Points |
|---|---|---|---|
| 1 | RF-01…RF-08 | US-01…US-33 (33) | 114 SP |
| 2 | RF-09…RF-15 | US-34…US-66 (33) | 102 SP |
| 3 | RF-16…RF-20 | US-67…US-89 (23) | 69 SP |
| 4 | RF-21…RF-26 | US-90…US-119 (30) | 92 SP |
| | **Totale** | **119 User Story** | **377 SP** |

Ogni requisito funzionale RF-01…RF-26 è coperto da almeno una User Story e ogni Use Case UC-01…UC-98 è richiamato da almeno una User Story; il dettaglio dei collegamenti è riportato nella sezione 7 (Traceability). Le stime sono indicative e devono essere discusse dal team (Planning Poker).

## Aspetti da chiarire emersi dalle User Story (GAP)

Scrivendo le User Story sono emersi alcuni comportamenti che i requisiti non definiscono in modo completo. Sono registrati qui con un identificatore GAP-XX, come richiesto dal template. I GAP aperti verranno risolti con il Comune oppure con una decisione del team; dove il team ha già fatto un'assunzione, questa è riportata nei criteri di accettazione della User Story indicata.

| ID | Argomento | Che cosa mancava | Requisiti | User Story | Stato | Decisione o azione proposta |
|---|---|---|---|---|---|---|
| GAP-01 | Tolleranza dal confine per l'assegnazione degli elementi | RF-06 cita una «tolleranza» dal confine della zona, ma il valore non era definito e non compare tra i parametri configurabili di RF-24. | RF-06, RF-24 | US-21 | Risolto (decisione del team) | Tolleranza di 2 metri, configurabile dall'amministratore (RF-06, RF-24, CLAR-12). |
| GAP-02 | Blocco dell'account dopo i tentativi falliti | RNF-07 prevede un blocco «temporaneo» dopo 5 tentativi falliti, senza indicarne la durata né la modalità di sblocco. | RNF-07, RF-01, RF-03 | US-01, US-09 | Risolto (decisione del team) | Blocco di 30 minuti con sblocco automatico; l'amministratore può sbloccare l'account prima (RNF-07). |
| GAP-03 | Durata del collegamento di ripristino e della password temporanea | Il collegamento di ripristino ha «validità limitata», ma la durata non era definita; lo stesso vale per la password temporanea. | RF-01, RF-03 | US-02, US-03, US-07 | Risolto (decisione del team) | Collegamento di ripristino valido 10 minuti; password temporanea valida 72 ore. |
| GAP-04 | Formato dei file esportati dal gestionale | I dati del gestionale sono esportabili (CLAR-06), ma il formato dei file non è noto. | RF-04, RF-13 | US-12, US-52 | Risolto (assunzione del team, da confermare con il Comune) | Si assume il formato CSV o Excel; da confermare con i servizi informatici del Comune. |
| GAP-05 | Emergenze e filtri della mappa | RF-07 chiede che il simbolo di emergenza sia visibile a qualsiasi livello di dettaglio, ma non dice se resta visibile quando la mappa è filtrata. | RF-07, RF-15 | US-29 | Risolto (decisione del team) | Con i filtri attivi anche le emergenze seguono i filtri; senza filtri restano sempre visibili. |
| GAP-06 | Valori iniziali del calcolo dello stato | Pesi dei fattori, soglie di stato e limite dei dati non aggiornati sono configurabili, ma i valori iniziali non erano stati forniti. | RF-09, RF-24 | US-34, US-36, US-103 | Risolto (decisione del team) | Stesso peso per tutti i fattori; soglie calibrate dal team durante lo sviluppo; dati non aggiornati dopo 12 mesi, con la possibilità per il DEC di usare comunque i dati precedenti. |
| GAP-07 | Intervallo della regola «la programmazione prevale» | L'intervallo è configurabile (RF-24), ma il valore iniziale non era definito. | RF-15, RF-24 | US-57, US-106 | Risolto (decisione del team) | 7 giorni, configurabile. |
| GAP-08 | Allegati agli interventi | Tipi di file ammessi e dimensione massima degli allegati non erano definiti. | RF-12, RF-20 | US-51 | Risolto (decisione del team) | Solo file PDF, fino a 10 MB. |
| GAP-09 | Ritardo degli interventi conclusi in attesa di controllo | RF-19 definisce in ritardo un lavoro scaduto «senza risultare eseguito», ma non dice come trattare un intervento dichiarato concluso dalla ditta e non ancora controllato. | RF-19, RF-20 | US-83 | Risolto (decisione del team) | Un intervento concluso in attesa di controllo non è considerato in ritardo. |
| GAP-10 | Preavviso delle scadenze e ritardo «significativo» | RF-23 prevede notifiche per i lavori «prossimi alla scadenza» e, per il RUP, per i «ritardi significativi», ma non definisce né il preavviso né la soglia; i due valori non sono tra i parametri di RF-24. | RF-23, RF-24 | US-100, US-106 | Risolto (decisione del team) | 3 giorni di preavviso; ritardo significativo oltre 15 giorni; entrambi configurabili (RF-23, RF-24, CLAR-12). |
| GAP-11 | Spesa su costi finali e preventivati | RF-21 chiede la spesa per periodo, lotto e tipologia, ma non dice se usare i costi finali o quelli preventivati. | RF-21, RF-12 | US-93 | Risolto (decisione del team) | Spesa su costi finali e su costi preventivati mostrate distinte. |

## Decisioni del team riportate nei requisiti e negli Use Case

Le seguenti decisioni, prese durante la revisione delle User Story, modificano requisiti e Use Case già scritti. Sono applicate alle User Story indicate e sono state riportate nei requisiti (sezioni 2 e 3, CLAR-11 e CLAR-12) e negli Use Case (sezione 4). Poiché sono state prese prima della baseline, non compaiono nella gestione delle modifiche (sezione 8), che registra solo le modifiche successive.

| # | Decisione | Requisiti e Use Case aggiornati | User Story aggiornate |
|---|---|---|---|
| 1 | Ruolo dell'account non modificabile; per cambiare ruolo si disattiva l'account e se ne crea uno nuovo. L'email è unica solo tra gli account attivi. | RF-03, CLAR-11; UC-07, UC-08, UC-09 | US-07, US-08, US-09 |
| 2 | Blocco dell'account di 30 minuti con sblocco automatico (GAP-02). | RNF-07, RF-01, RF-03; UC-01, UC-09 | US-01, US-09 |
| 3 | Collegamento di ripristino valido 10 minuti; password temporanea valida 72 ore (GAP-03). | RNF-07, RF-01; UC-02, UC-03, UC-07, UC-08, UC-09 | US-02, US-03, US-07 |
| 4 | Tolleranza dal confine di 2 metri, configurabile (GAP-01). | RF-06, RF-24, CLAR-12; UC-20, UC-89 | US-21, US-104 |
| 5 | Una sovrapposizione con una zona vicina non blocca la modifica del perimetro: il sistema propone di ridurre la zona vicina; nessuna area resta in due zone. | UC-16 | US-18 |
| 6 | Con i filtri attivi anche le emergenze seguono i filtri della mappa (GAP-05). | RF-07, CLAR-12; UC-25 | US-29 |
| 7 | Pesi iniziali uguali; dati non aggiornati dopo 12 mesi, con la possibilità per il DEC di usare comunque i dati precedenti (GAP-06). | RF-09, CLAR-12; UC-30, UC-88 | US-34, US-36 |
| 8 | Intervallo della regola «la programmazione prevale» di 7 giorni (GAP-07). | CLAR-12; UC-91 | US-57, US-106 |
| 9 | Allegati agli interventi: solo PDF fino a 10 MB (GAP-08). | RF-12, CLAR-12; UC-43 | US-51 |
| 10 | Preavviso delle scadenze di 3 giorni e ritardo significativo oltre 15 giorni, entrambi configurabili (GAP-10). | RF-23, RF-24, CLAR-12; UC-85, UC-91 | US-100, US-106 |
| 11 | Dati esportati dal gestionale in formato CSV o Excel, da confermare con il Comune (GAP-04). | CLAR-06 | US-12, US-52 |
| 12 | Un intervento concluso in attesa di controllo non è considerato in ritardo (GAP-09). | RF-19, CLAR-12; UC-78 | US-83 |
| 13 | Spesa su costi finali e spesa su costi preventivati mostrate distinte (GAP-11). | RF-21; UC-79 | US-93 |