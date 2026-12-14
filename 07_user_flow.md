# 7. User Flow

Questa sezione rappresenta i principali percorsi degli utenti attraverso le funzionalità di Treento. Ogni user flow mostra, dal punto di vista dell'utente, che cosa fa, che cosa gli mostra il sistema, quali decisioni prende e dove arriva, senza dettagli tecnici di implementazione.

**Notazione.** Gli user flow usano la notazione degli Activity Diagram UML presentata a lezione: nodo iniziale e finale, azioni, rombi di decisione con le condizioni tra parentesi quadre (guard condition) e frecce per l'ordine dei passi. A differenza di un Activity Diagram non mostrano i passaggi interni del sistema e non usano corsie per i suoi componenti: i colori distinguono le azioni dell'utente da ciò che Treento gli mostra. Le corsie compaiono solo in UF-06, dove il percorso passa dal DEC al RUP, e rappresentano ruoli di utenti. Nei riquadri il riferimento MU-Fig.X rimanda al mockup della sezione 6; i riquadri tratteggiati indicano che il percorso continua in un altro user flow.

![](userflow/png/UF-00_legenda.png)

**UF-Fig.0:** legenda degli user flow

**Elenco degli user flow**

| User flow | Percorso | Ruolo | RF | Mockup |
|---|---|---|---|---|
| UF-01 | Accesso, primo accesso e recupero della password | Tutti i ruoli | RF-01, RF-02, RF-03 | MU-Fig.1, MU-Fig.2, MU-Fig.3, MU-Fig.17 |
| UF-02 | Dalla mappa alla decisione su un consiglio | DEC | RF-07, RF-08, RF-09, RF-10, RF-11 | MU-Fig.3, MU-Fig.4, MU-Fig.5 |
| UF-03 | Dall'intervento all'ordine alla ditta, fino alla conclusione | DEC | RF-16, RF-17, RF-18, RF-19, RF-21, RF-25 | MU-Fig.8, MU-Fig.9, MU-Fig.10, MU-Fig.13, MU-Fig.15 |
| UF-04 | Controllo dei lavori, sollecito e penale | DEC | RF-19, RF-20, RF-21 | MU-Fig.11, MU-Fig.15 |
| UF-05 | Gestione di una segnalazione dei cittadini | DEC | RF-14, RF-15, RF-16 | MU-Fig.7, MU-Fig.15 |
| UF-06 | Lavoro non previsto dal contratto: richiesta al RUP | DEC e RUP | RF-17, RF-23, RF-25 | MU-Fig.8, MU-Fig.12, MU-Fig.16 |
| UF-07 | Costruzione e approvazione delle zone proposte | DEC | RF-04, RF-05, RF-09, RF-22 | MU-Fig.6, MU-Fig.14 |
| UF-08 | Gestione degli account del personale | Amministratore | RF-03, RF-26 | MU-Fig.17, MU-Fig.19 |

Gli user flow coprono il lavoro operativo del DEC, la decisione del RUP e la gestione degli account. Le funzioni di sola consultazione (dashboard, indicatori, storico, registro delle azioni) e di configurazione non sono rappresentate con un flow dedicato, perché non contengono decisioni o percorsi alternativi significativi: sono descritte dagli Use Case e dai mockup MU-Fig.13, 14, 18, 19, 20 e 21.

---

![](userflow/png/UF-01_accesso.png)

**UF-Fig.1:** accesso, primo accesso e recupero della password (Tutti i ruoli)

**UF-01 – Accesso, primo accesso e recupero della password.** Il percorso parte dalla schermata di accesso e arriva alla pagina iniziale del proprio ruolo. Mostra le tre deviazioni possibili: credenziali errate (messaggio generico, blocco di 30 minuti al quinto tentativo fallito), primo accesso con password temporanea (valida 72 ore, da sostituire prima di continuare) e recupero della password (collegamento valido 10 minuti, con un messaggio di conferma che non rivela se l'indirizzo è registrato).

Collegamenti principali: RF-01, RF-02, RF-03; UC-01, UC-02, UC-03, UC-05; US-01, US-02, US-03, US-05; RNF-07.

---

![](userflow/png/UF-02_consiglio.png)

**UF-Fig.2:** dalla mappa alla decisione su un consiglio (DEC)

**UF-02 – Dalla mappa alla decisione su un consiglio.** È il percorso quotidiano del DEC: dalla mappa sceglie una zona, ne apre la scheda e decide sui consigli del sistema. Le decisioni possibili sono tre: rimandare (con motivazione e data di riesame), dichiarare non necessario (con motivazione) o avviare i lavori. In quest'ultimo caso il percorso dipende dalla posizione del lavoro nel contratto: per una lavorazione a corpo si sollecita la ditta o si registra un controllo (UF-04), per una lavorazione a misura si crea l'intervento (UF-03), per un lavoro non previsto si passa dal RUP (UF-06). Se la zona è grigia per dati non aggiornati, il DEC può chiedere di calcolarne comunque lo stato.

Collegamenti principali: RF-07, RF-08, RF-09, RF-10, RF-11; UC-24, UC-25, UC-27, UC-28, UC-29, UC-30, UC-31, UC-33, UC-34, UC-35, UC-36, UC-37, UC-38, UC-39; US-28, US-29, US-31, US-32, US-33, US-34, US-35, US-36, US-37, US-38, US-40, US-41, US-42, US-43, US-44, US-45, US-46, US-47, US-57; RNF-05.

---

![](userflow/png/UF-03_intervento_ordine.png)

**UF-Fig.3:** dall'intervento all'ordine alla ditta, fino alla conclusione (DEC)

**UF-03 – Dall'intervento all'ordine alla ditta, fino alla conclusione.** Il DEC verifica la bozza dell'intervento; il sistema segnala eventuali sovrapposizioni e individua il contratto che comprende il lavoro. L'ordine parte dal modello, con un testo proposto dal sistema che il DEC può modificare, e non può essere inviato finché mancano campi o documenti; l'invio avviene solo dopo una conferma esplicita. Le risposte della ditta arrivano come notifiche collegate all'intervento; se la scadenza viene superata il DEC sollecita la ditta, e quando il lavoro è concluso l'intervento resta «in attesa di controllo», senza contare come ritardo.

Collegamenti principali: RF-16, RF-17, RF-18, RF-19, RF-21, RF-25; UC-55, UC-56, UC-63, UC-64, UC-65, UC-66, UC-67, UC-70, UC-71, UC-78; US-67, US-68, US-75, US-76, US-77, US-78, US-81, US-82, US-83, US-84, US-90.

---

![](userflow/png/UF-04_controllo.png)

**UF-Fig.4:** controllo dei lavori, sollecito e penale (DEC)

**UF-04 – Controllo dei lavori, sollecito e penale.** Il percorso parte da un lavoro concluso o da una lavorazione a corpo in scadenza. Con esito positivo o positivo con riserva il lavoro viene chiuso, lo stato della zona ricalcolato e il sistema propone di chiudere le segnalazioni collegate; per le carenze di un esito con riserva si può aprire un nuovo intervento. Con esito negativo il sistema prepara il sollecito con le carenze e un nuovo termine. La penale si può registrare solo se per quel lavoro è già stato inviato un sollecito e il termine è scaduto.

Collegamenti principali: RF-19, RF-20, RF-21; UC-53, UC-71, UC-72, UC-73, UC-74, UC-75, UC-76, UC-77; US-64, US-84, US-85, US-86, US-87, US-88, US-89.

---

![](userflow/png/UF-05_segnalazione.png)

**UF-Fig.5:** gestione di una segnalazione dei cittadini (DEC)

**UF-05 – Gestione di una segnalazione dei cittadini.** Le segnalazioni arrivano dal portale del Comune ogni 2 giorni (o su richiesta) e sono già associate a zona ed elemento. Le emergenze seguono un percorso dedicato: presa in carico, verifica e intervento urgente, oppure collegamento all'intervento già aperto sull'elemento. Per le segnalazioni ordinarie il DEC corregge se serve la classificazione, conferma i gruppi di duplicati e prende in carico; se un lavoro è già programmato entro 7 giorni la segnalazione vi viene collegata (la programmazione prevale), altrimenti il DEC la collega a un intervento, ne crea uno nuovo o la chiude con il motivo.

Collegamenti principali: RF-14, RF-15, RF-16; UC-46, UC-47, UC-48, UC-49, UC-50, UC-51, UC-52, UC-53, UC-54, UC-57; US-55, US-56, US-57, US-58, US-59, US-60, US-61, US-62, US-63, US-64, US-65, US-66, US-69; RNF-09.

---

![](userflow/png/UF-06_richiesta_rup.png)

**UF-Fig.6:** lavoro non previsto dal contratto: richiesta al RUP (DEC e RUP)

**UF-06 – Lavoro non previsto dal contratto: richiesta al RUP.** È l'unico user flow con due ruoli, quindi usa due corsie: DEC e RUP (sono ruoli di utenti, non parti del sistema). Il DEC inoltra la richiesta di variante o di nuovo affidamento; il RUP la esamina e la accoglie (anche con una modalità diversa) o la respinge con una motivazione obbligatoria. In caso di rifiuto il DEC può modificarla e inoltrarla di nuovo o annullare l'intervento. La procedura di affidamento si svolge fuori da Treento: al termine il RUP registra la variante o il nuovo contratto e il DEC lo associa all'intervento per poter preparare l'ordine (UF-03).

Collegamenti principali: RF-17, RF-23, RF-25; UC-58, UC-59, UC-60, UC-61, UC-62, UC-70, UC-95; US-70, US-71, US-72, US-73, US-74, US-81, US-82, US-110, US-111, US-112, US-113, US-114.

---

![](userflow/png/UF-07_zone_proposte.png)

**UF-Fig.7:** costruzione e approvazione delle zone proposte (DEC)

**UF-07 – Costruzione e approvazione delle zone proposte.** Il DEC esamina le zone proposte dal sistema per un lotto e le corregge: unione di zone confinanti dello stesso lotto, divisione o modifica del perimetro (senza uscire dal lotto e senza sovrapposizioni, con la proposta di ridurre la zona vicina), cambio di nome, tipologia o quartiere. Prima di confermare vede gli effetti della modifica. All'approvazione la zona diventa operativa: il sistema ne calcola lo stato e porta nel calendario le scadenze a corpo dei contratti del lotto.

Collegamenti principali: RF-04, RF-05, RF-09, RF-22; UC-12, UC-13, UC-14, UC-15, UC-16, UC-17, UC-18; US-15, US-16, US-17, US-18, US-19, US-20.

---

![](userflow/png/UF-08_account.png)

**UF-Fig.8:** gestione degli account del personale (Amministratore)

**UF-08 – Gestione degli account del personale.** Dall'elenco degli account l'amministratore crea un account (l'email non deve essere già usata da un account attivo; la password temporanea vale 72 ore), sblocca un account prima dei 30 minuti, reimposta una password o gestisce un cambio di ruolo. Poiché il ruolo non è modificabile, il cambio di ruolo passa dalla disattivazione del vecchio account (con l'avviso se la persona è DEC di riferimento di contratti o ha interventi aperti) e dalla creazione di un nuovo account, anche con la stessa email.

Collegamenti principali: RF-03, RF-26; UC-06, UC-07, UC-08, UC-09; US-06, US-07, US-08, US-09; RNF-07, RNF-08.

---

**Decisioni non definite nei requisiti**

Durante la stesura degli user flow non sono emerse decisioni o comportamenti nuovi: ogni passaggio e ogni condizione corrispondono a un flusso principale, alternativo o di eccezione degli Use Case della sezione 4, e i valori usati (30 minuti, 72 ore, 10 minuti, 2 giorni, 7 giorni) sono quelli già fissati in RNF-07, CLAR-11 e CLAR-12. Non è quindi stato necessario aggiungere nuovi GAP o CLAR.
