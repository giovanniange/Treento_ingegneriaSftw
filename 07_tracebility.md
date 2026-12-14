# 7. Traceability

La Traceability Matrix verifica, prima della baseline, i collegamenti tra gli elementi del D1: requisiti (sezioni 2 e 3), Use Case (sezione 4), User Story e criteri di accettazione (sezione 5) e mockup (sezione 6). La matrice è generata direttamente dai collegamenti riportati nelle sezioni precedenti, così che ogni modifica a un requisito, a uno Use Case o a una User Story si rifletta anche qui.

**Come leggere la matrice**

- **Una riga per ogni coppia requisito–User Story.** Una User Story collegata a più requisiti compare sotto ciascuno di essi; in ogni riga sono indicati gli Use Case di quel requisito da cui la storia deriva.
- **Criteri di accettazione.** Sono indicati come intervallo (ad esempio AC-US28-01…08 indica i criteri da 01 a 08 di US-28).
- **Mockup.** Indica le schermate della sezione 6 in cui la User Story è rappresentata; «—» indica che la storia non ha una schermata dedicata (funzioni automatiche del sistema o schermate secondarie, vedi la nota finale della sezione 6).
- **Note.** Riporta il titolo della User Story; per gli RNF indica come il requisito viene verificato quando non è legato a una singola storia.

**Riepilogo dei controlli**

| Controllo | Esito |
|---|---|
| Requisiti funzionali con almeno una User Story | 26 su 26 |
| Use Case collegati ad almeno una User Story | 98 su 98 |
| User Story con requisito, Use Case e criteri di accettazione | 119 su 119 |
| Criteri di accettazione complessivi | 575 |
| Requisiti funzionali rappresentati in almeno un mockup | 26 su 26 |
| Requisiti non funzionali tracciati | 11 su 11 (6 tramite User Story o criteri di accettazione, 5 verificati a livello di sistema) |
| Incoerenze o elementi non tracciati | nessuno |

## 7.1 Requisiti funzionali

| RF | Use Case | User Story | Acceptance Criteria | Mockup | Note |
|---|---|---|---|---|---|
| RF-01 | UC-01 | US-01 | AC-US01-01…06 | MU-Fig.1 | Accedere a Treento |
| RF-01 | UC-02 | US-02 | AC-US02-01…05 | MU-Fig.2 | Impostare la password personale al primo accesso |
| RF-01 | UC-03 | US-03 | AC-US03-01…05 | MU-Fig.2 | Recuperare la password dimenticata |
| RF-01 | UC-04 | US-04 | AC-US04-01…03 | — | Chiudere la sessione di lavoro |
| RF-01 | UC-07 | US-07 | AC-US07-01…05 | MU-Fig.17 | Creare l'account di un membro del personale |
| RF-02 | UC-01 | US-01 | AC-US01-01…06 | MU-Fig.1 | Accedere a Treento |
| RF-02 | UC-05 | US-05 | AC-US05-01…06 | MU-Fig.1 | Utilizzare solo le funzionalità del proprio ruolo |
| RF-03 | UC-02 | US-02 | AC-US02-01…05 | MU-Fig.2 | Impostare la password personale al primo accesso |
| RF-03 | UC-06 | US-06 | AC-US06-01…04 | MU-Fig.17 | Consultare gli account del personale |
| RF-03 | UC-07 | US-07 | AC-US07-01…05 | MU-Fig.17 | Creare l'account di un membro del personale |
| RF-03 | UC-08 | US-08 | AC-US08-01…04 | MU-Fig.17 | Modificare i dati di un account |
| RF-03 | UC-09 | US-09 | AC-US09-01…08 | MU-Fig.17 | Disattivare o riattivare un account |
| RF-04 | UC-10 | US-10 | AC-US10-01…07 | MU-Fig.21 | Acquisire le aree cartografate e il censimento del verde |
| RF-04 | UC-10 | US-11 | AC-US11-01…05 | MU-Fig.21 | Rendere disponibili i perimetri dei lotti |
| RF-04 | UC-10 | US-12 | AC-US12-01…05 | MU-Fig.21 | Caricare gli elementi esportati dal gestionale |
| RF-04 | UC-11 | US-13 | AC-US13-01…07 | MU-Fig.21 | Ottenere una proposta di zone dalle aree cartografate |
| RF-04 | UC-11 | US-14 | AC-US14-01…04 | MU-Fig.21 | Raggruppare in zone gli elementi esterni alle aree cartografate |
| RF-04 | UC-12 | US-15 | AC-US15-01…05 | MU-Fig.6 | Esaminare le zone proposte |
| RF-04 | UC-18 | US-20 | AC-US20-01…07 | MU-Fig.6 | Approvare le zone |
| RF-04 | UC-20 | US-21 | AC-US21-01…06 | — | Assegnare automaticamente gli elementi a una zona |
| RF-04 | UC-30 | US-36 | AC-US36-01…05 | MU-Fig.4 | Riconoscere le zone con dati insufficienti |
| RF-05 | UC-12 | US-15 | AC-US15-01…05 | MU-Fig.6 | Esaminare le zone proposte |
| RF-05 | UC-13, UC-14 | US-16 | AC-US16-01…06 | MU-Fig.6 | Unire zone confinanti |
| RF-05 | UC-13, UC-15 | US-17 | AC-US17-01…05 | MU-Fig.6 | Dividere una zona |
| RF-05 | UC-13, UC-16 | US-18 | AC-US18-01…05 | MU-Fig.6 | Modificare il perimetro di una zona |
| RF-05 | UC-13, UC-17 | US-19 | AC-US19-01…04 | MU-Fig.6 | Rinominare e classificare una zona |
| RF-05 | UC-18 | US-20 | AC-US20-01…07 | MU-Fig.6 | Approvare le zone |
| RF-05 | UC-89 | US-104 | AC-US104-01…05 | MU-Fig.18 | Configurare tipologie, frequenze e finestre stagionali |
| RF-06 | UC-13, UC-15 | US-17 | AC-US17-01…05 | MU-Fig.6 | Dividere una zona |
| RF-06 | UC-13, UC-16 | US-18 | AC-US18-01…05 | MU-Fig.6 | Modificare il perimetro di una zona |
| RF-06 | UC-20 | US-21 | AC-US21-01…06 | — | Assegnare automaticamente gli elementi a una zona |
| RF-06 | UC-19, UC-20 | US-22 | AC-US22-01…05 | — | Inserire un nuovo elemento del verde |
| RF-06 | UC-22 | US-23 | AC-US23-01…04 | — | Correggere la zona di un elemento |
| RF-06 | UC-21 | US-24 | AC-US24-01…03 | — | Modificare i dati di un elemento |
| RF-06 | UC-21 | US-25 | AC-US25-01…04 | — | Dismettere un elemento |
| RF-06 | UC-23 | US-26 | AC-US26-01…04 | — | Registrare un'anomalia su un elemento |
| RF-06 | UC-23 | US-27 | AC-US27-01…03 | — | Chiudere un'anomalia risolta |
| RF-06 | UC-89 | US-104 | AC-US104-01…05 | MU-Fig.18 | Configurare tipologie, frequenze e finestre stagionali |
| RF-07 | UC-24 | US-28 | AC-US28-01…08 | MU-Fig.3 | Vedere lo stato del verde sulla mappa |
| RF-07 | UC-25 | US-29 | AC-US29-01…05 | MU-Fig.3 | Filtrare la mappa |
| RF-07 | UC-26 | US-30 | AC-US30-01…04 | MU-Fig.3 | Vedere i singoli elementi sulla mappa |
| RF-07 | UC-27 | US-31 | AC-US31-01…03 | MU-Fig.3 | Consultare la scheda sintetica di una zona dalla mappa |
| RF-07 | UC-46 | US-65 | AC-US65-01…04 | MU-Fig.3, MU-Fig.7 | Essere avvisato subito di un'emergenza |
| RF-07 | UC-54 | US-66 | AC-US66-01…06 | MU-Fig.7 | Gestire un'emergenza |
| RF-08 | UC-27 | US-31 | AC-US31-01…03 | MU-Fig.3 | Consultare la scheda sintetica di una zona dalla mappa |
| RF-08 | UC-28 | US-32 | AC-US32-01…04 | MU-Fig.4 | Consultare l'elenco delle zone |
| RF-08 | UC-29 | US-33 | AC-US33-01…06 | MU-Fig.5 | Consultare la scheda completa di una zona |
| RF-08 | UC-33 | US-41 | AC-US41-01…05 | MU-Fig.5 | Consultare i consigli di intervento di una zona |
| RF-09 | UC-13, UC-17 | US-19 | AC-US19-01…04 | MU-Fig.6 | Rinominare e classificare una zona |
| RF-09 | UC-18 | US-20 | AC-US20-01…07 | MU-Fig.6 | Approvare le zone |
| RF-09 | UC-23 | US-26 | AC-US26-01…04 | — | Registrare un'anomalia su un elemento |
| RF-09 | UC-23 | US-27 | AC-US27-01…03 | — | Chiudere un'anomalia risolta |
| RF-09 | UC-29 | US-33 | AC-US33-01…06 | MU-Fig.5 | Consultare la scheda completa di una zona |
| RF-09 | UC-30 | US-34 | AC-US34-01…07 | MU-Fig.3, MU-Fig.4 | Conoscere lo stato di ogni zona |
| RF-09 | UC-30 | US-35 | AC-US35-01…06 | — | Avere lo stato delle zone sempre aggiornato |
| RF-09 | UC-30 | US-36 | AC-US36-01…05 | MU-Fig.4 | Riconoscere le zone con dati insufficienti |
| RF-09 | UC-30 | US-37 | AC-US37-01…04 | — | Tenere conto del meteo nello stato delle zone |
| RF-09 | UC-31 | US-38 | AC-US38-01…04 | MU-Fig.5 | Capire perché una zona ha un certo stato |
| RF-09 | UC-32 | US-39 | AC-US39-01…03 | MU-Fig.5 | Consultare la storia degli stati di una zona |
| RF-09 | UC-44 | US-53 | AC-US53-01…06 | MU-Fig.21 | Consolidare lo storico importato |
| RF-09 | UC-30 | US-57 | AC-US57-01…04 | MU-Fig.7 | Collegare automaticamente le segnalazioni ai lavori già programmati |
| RF-09 | UC-50 | US-61 | AC-US61-01…06 | MU-Fig.7 | Correggere la classificazione di una segnalazione |
| RF-09 | UC-73, UC-74 | US-86 | AC-US86-01…07 | MU-Fig.11 | Registrare un controllo con esito positivo |
| RF-09 | UC-88 | US-103 | AC-US103-01…05 | MU-Fig.18 | Configurare il calcolo dello stato delle zone |
| RF-10 | UC-29 | US-33 | AC-US33-01…06 | MU-Fig.5 | Consultare la scheda completa di una zona |
| RF-10 | UC-33 | US-40 | AC-US40-01…06 | — | Ottenere proposte di intervento per una zona |
| RF-10 | UC-33 | US-41 | AC-US41-01…05 | MU-Fig.5 | Consultare i consigli di intervento di una zona |
| RF-10 | UC-33 | US-42 | AC-US42-01…03 | MU-Fig.5 | Sapere come un consiglio si colloca nel contratto |
| RF-10 | UC-34 | US-43 | AC-US43-01…04 | MU-Fig.5 | Leggere la motivazione completa di un consiglio |
| RF-10 | UC-65 | US-76 | AC-US76-01…05 | MU-Fig.9 | Ottenere una proposta per il contenuto dell'ordine |
| RF-11 | UC-35, UC-36 | US-44 | AC-US44-01…06 | MU-Fig.5 | Avviare i lavori a partire da un consiglio |
| RF-11 | UC-35, UC-37 | US-45 | AC-US45-01…04 | MU-Fig.5 | Rimandare un consiglio |
| RF-11 | UC-35, UC-38 | US-46 | AC-US46-01…04 | MU-Fig.5 | Dichiarare non necessario un intervento consigliato |
| RF-11 | UC-39 | US-47 | AC-US47-01…03 | — | Valutare l'utilità di un consiglio |
| RF-11 | UC-79 | US-92 | AC-US92-01…05 | MU-Fig.13 | Valutare la gestione del verde con gli indicatori |
| RF-12 | UC-40 | US-48 | AC-US48-01…05 | MU-Fig.20 | Ricercare gli interventi nello storico |
| RF-12 | UC-41 | US-49 | AC-US49-01…04 | MU-Fig.10, MU-Fig.20 | Consultare il dettaglio di un intervento |
| RF-12 | UC-42 | US-50 | AC-US50-01…04 | MU-Fig.20 | Esportare i risultati dello storico |
| RF-12 | UC-43 | US-51 | AC-US51-01…04 | MU-Fig.10 | Allegare documenti e fotografie a un intervento |
| RF-12 | UC-44 | US-53 | AC-US53-01…06 | MU-Fig.21 | Consolidare lo storico importato |
| RF-12 | UC-73, UC-74 | US-86 | AC-US86-01…07 | MU-Fig.11 | Registrare un controllo con esito positivo |
| RF-12 | UC-79 | US-93 | AC-US93-01…04 | MU-Fig.13, MU-Fig.20 | Conoscere la spesa per lavori |
| RF-13 | UC-10 | US-12 | AC-US12-01…05 | MU-Fig.21 | Caricare gli elementi esportati dal gestionale |
| RF-13 | UC-44 | US-52 | AC-US52-01…07 | MU-Fig.21 | Preparare l'importazione dello storico dal gestionale |
| RF-13 | UC-44 | US-53 | AC-US53-01…06 | MU-Fig.21 | Consolidare lo storico importato |
| RF-13 | UC-45 | US-54 | AC-US54-01…04 | MU-Fig.21 | Correggere i record non associati durante l'importazione |
| RF-14 | UC-46 | US-55 | AC-US55-01…07 | MU-Fig.7 | Ricevere periodicamente le segnalazioni dei cittadini |
| RF-14 | UC-47 | US-58 | AC-US58-01…05 | MU-Fig.7 | Richiedere un'acquisizione immediata delle segnalazioni |
| RF-14 | UC-91 | US-106 | AC-US106-01…04 | MU-Fig.18 | Configurare acquisizione delle segnalazioni e notifiche |
| RF-15 | UC-46 | US-56 | AC-US56-01…05 | MU-Fig.7 | Avere le segnalazioni già associate e classificate |
| RF-15 | UC-46, UC-30 | US-57 | AC-US57-01…04 | MU-Fig.7 | Collegare automaticamente le segnalazioni ai lavori già programmati |
| RF-15 | UC-48 | US-59 | AC-US59-01…05 | MU-Fig.7 | Consultare le segnalazioni |
| RF-15 | UC-49 | US-60 | AC-US60-01…05 | MU-Fig.7 | Prendere in carico una segnalazione |
| RF-15 | UC-50 | US-61 | AC-US61-01…06 | MU-Fig.7 | Correggere la classificazione di una segnalazione |
| RF-15 | UC-51 | US-62 | AC-US62-01…05 | MU-Fig.7 | Gestire le segnalazioni duplicate |
| RF-15 | UC-52 | US-63 | AC-US63-01…05 | MU-Fig.7 | Collegare una segnalazione al lavoro che la risolve |
| RF-15 | UC-53 | US-64 | AC-US64-01…04 | MU-Fig.7 | Chiudere una segnalazione |
| RF-15 | UC-46 | US-65 | AC-US65-01…04 | MU-Fig.3, MU-Fig.7 | Essere avvisato subito di un'emergenza |
| RF-15 | UC-54 | US-66 | AC-US66-01…06 | MU-Fig.7 | Gestire un'emergenza |
| RF-15 | UC-57 | US-69 | AC-US69-01…04 | — | Creare un intervento urgente per un'emergenza |
| RF-15 | UC-79 | US-92 | AC-US92-01…05 | MU-Fig.13 | Valutare la gestione del verde con gli indicatori |
| RF-15 | UC-91 | US-106 | AC-US106-01…04 | MU-Fig.18 | Configurare acquisizione delle segnalazioni e notifiche |
| RF-16 | UC-36 | US-44 | AC-US44-01…06 | MU-Fig.5 | Avviare i lavori a partire da un consiglio |
| RF-16 | UC-52 | US-63 | AC-US63-01…05 | MU-Fig.7 | Collegare una segnalazione al lavoro che la risolve |
| RF-16 | UC-54 | US-66 | AC-US66-01…06 | MU-Fig.7 | Gestire un'emergenza |
| RF-16 | UC-55, UC-56 | US-67 | AC-US67-01…06 | MU-Fig.8 | Creare un intervento |
| RF-16 | UC-55 | US-68 | AC-US68-01…05 | MU-Fig.8 | Sapere con quale contratto e quale ditta eseguire un intervento |
| RF-16 | UC-57 | US-69 | AC-US69-01…04 | — | Creare un intervento urgente per un'emergenza |
| RF-16 | UC-82 | US-97 | AC-US97-01…04 | MU-Fig.14 | Pianificare un intervento nel calendario |
| RF-16 | UC-95 | US-110 | AC-US110-01…06 | MU-Fig.16 | Registrare un contratto |
| RF-16 | UC-95 | US-112 | AC-US112-01…04 | MU-Fig.16 | Registrare le lavorazioni a misura di un contratto |
| RF-17 | UC-33 | US-42 | AC-US42-01…03 | MU-Fig.5 | Sapere come un consiglio si colloca nel contratto |
| RF-17 | UC-35, UC-36 | US-44 | AC-US44-01…06 | MU-Fig.5 | Avviare i lavori a partire da un consiglio |
| RF-17 | UC-58 | US-70 | AC-US70-01…06 | MU-Fig.8 | Chiedere al RUP una variante o un nuovo affidamento |
| RF-17 | UC-59 | US-71 | AC-US71-01…04 | MU-Fig.12 | Consultare le richieste in attesa di decisione |
| RF-17 | UC-60 | US-72 | AC-US72-01…05 | MU-Fig.12 | Accogliere una richiesta del DEC |
| RF-17 | UC-61 | US-73 | AC-US73-01…04 | MU-Fig.12 | Respingere una richiesta del DEC |
| RF-17 | UC-62 | US-74 | AC-US74-01…04 | MU-Fig.12 | Associare il contratto di affidamento a un intervento |
| RF-17 | UC-95 | US-113 | AC-US113-01…04 | MU-Fig.16 | Registrare una variante di contratto |
| RF-18 | UC-63, UC-64 | US-75 | AC-US75-01…06 | MU-Fig.9 | Preparare un ordine di lavoro dal modello |
| RF-18 | UC-65 | US-76 | AC-US76-01…05 | MU-Fig.9 | Ottenere una proposta per il contenuto dell'ordine |
| RF-18 | UC-66 | US-77 | AC-US77-01…06 | MU-Fig.9 | Inviare l'ordine alla ditta |
| RF-18 | UC-90 | US-105 | AC-US105-01…04 | MU-Fig.18 | Configurare i modelli di ordine e di sollecito |
| RF-18 | UC-95 | US-112 | AC-US112-01…04 | MU-Fig.16 | Registrare le lavorazioni a misura di un contratto |
| RF-19 | UC-41 | US-49 | AC-US49-01…04 | MU-Fig.10, MU-Fig.20 | Consultare il dettaglio di un intervento |
| RF-19 | UC-66 | US-77 | AC-US77-01…06 | MU-Fig.9 | Inviare l'ordine alla ditta |
| RF-19 | UC-67 | US-78 | AC-US78-01…05 | MU-Fig.10 | Ricevere le risposte delle ditte collegate all'intervento |
| RF-19 | UC-69 | US-79 | AC-US79-01…04 | — | Associare manualmente una risposta non riconosciuta |
| RF-19 | UC-68 | US-80 | AC-US80-01…03 | MU-Fig.10 | Consultare la corrispondenza di un lavoro |
| RF-19 | UC-70 | US-81 | AC-US81-01…06 | MU-Fig.10 | Aggiornare lo stato di un intervento |
| RF-19 | UC-70 | US-82 | AC-US82-01…05 | — | Annullare un intervento non ancora ordinato |
| RF-19 | UC-78 | US-83 | AC-US83-01…04 | MU-Fig.13 | Riconoscere i lavori in ritardo |
| RF-19 | UC-71 | US-84 | AC-US84-01…06 | MU-Fig.10 | Sollecitare una ditta |
| RF-19 | UC-73, UC-76 | US-88 | AC-US88-01…06 | MU-Fig.11 | Registrare un controllo con esito negativo |
| RF-19 | UC-78 | US-90 | AC-US90-01…07 | MU-Fig.13 | Tenere sotto controllo i lavori dalla dashboard |
| RF-19 | UC-90 | US-105 | AC-US105-01…04 | MU-Fig.18 | Configurare i modelli di ordine e di sollecito |
| RF-20 | UC-43 | US-51 | AC-US51-01…04 | MU-Fig.10 | Allegare documenti e fotografie a un intervento |
| RF-20 | UC-70 | US-81 | AC-US81-01…06 | MU-Fig.10 | Aggiornare lo stato di un intervento |
| RF-20 | UC-71 | US-84 | AC-US84-01…06 | MU-Fig.10 | Sollecitare una ditta |
| RF-20 | UC-72 | US-85 | AC-US85-01…05 | MU-Fig.11 | Sapere quali lavori controllare |
| RF-20 | UC-73, UC-74 | US-86 | AC-US86-01…07 | MU-Fig.11 | Registrare un controllo con esito positivo |
| RF-20 | UC-73, UC-75 | US-87 | AC-US87-01…04 | MU-Fig.11 | Registrare un controllo con esito positivo con riserva |
| RF-20 | UC-73, UC-76 | US-88 | AC-US88-01…06 | MU-Fig.11 | Registrare un controllo con esito negativo |
| RF-20 | UC-77 | US-89 | AC-US89-01…06 | MU-Fig.11 | Registrare una penale |
| RF-20 | UC-78 | US-90 | AC-US90-01…07 | MU-Fig.13 | Tenere sotto controllo i lavori dalla dashboard |
| RF-20 | UC-79 | US-91 | AC-US91-01…04 | MU-Fig.13 | Valutare l'operato delle ditte con gli indicatori |
| RF-21 | UC-39 | US-47 | AC-US47-01…03 | — | Valutare l'utilità di un consiglio |
| RF-21 | UC-49 | US-60 | AC-US60-01…05 | MU-Fig.7 | Prendere in carico una segnalazione |
| RF-21 | UC-52 | US-63 | AC-US63-01…05 | MU-Fig.7 | Collegare una segnalazione al lavoro che la risolve |
| RF-21 | UC-53 | US-64 | AC-US64-01…04 | MU-Fig.7 | Chiudere una segnalazione |
| RF-21 | UC-78 | US-83 | AC-US83-01…04 | MU-Fig.13 | Riconoscere i lavori in ritardo |
| RF-21 | UC-77 | US-89 | AC-US89-01…06 | MU-Fig.11 | Registrare una penale |
| RF-21 | UC-78 | US-90 | AC-US90-01…07 | MU-Fig.13 | Tenere sotto controllo i lavori dalla dashboard |
| RF-21 | UC-79 | US-91 | AC-US91-01…04 | MU-Fig.13 | Valutare l'operato delle ditte con gli indicatori |
| RF-21 | UC-79 | US-92 | AC-US92-01…05 | MU-Fig.13 | Valutare la gestione del verde con gli indicatori |
| RF-21 | UC-79 | US-93 | AC-US93-01…04 | MU-Fig.13, MU-Fig.20 | Conoscere la spesa per lavori |
| RF-21 | UC-80 | US-94 | AC-US94-01…04 | MU-Fig.13 | Filtrare e confrontare gli indicatori |
| RF-21 | UC-79 | US-95 | AC-US95-01…03 | MU-Fig.13 | Esportare gli indicatori |
| RF-21 | UC-84 | US-99 | AC-US99-01…03 | MU-Fig.14 | Conoscere il carico di lavoro e la spesa prevista |
| RF-22 | UC-13, UC-17 | US-19 | AC-US19-01…04 | MU-Fig.6 | Rinominare e classificare una zona |
| RF-22 | UC-18 | US-20 | AC-US20-01…07 | MU-Fig.6 | Approvare le zone |
| RF-22 | UC-72 | US-85 | AC-US85-01…05 | MU-Fig.11 | Sapere quali lavori controllare |
| RF-22 | UC-81 | US-96 | AC-US96-01…05 | MU-Fig.14 | Consultare il calendario della manutenzione |
| RF-22 | UC-82 | US-97 | AC-US97-01…04 | MU-Fig.14 | Pianificare un intervento nel calendario |
| RF-22 | UC-83 | US-98 | AC-US98-01…04 | MU-Fig.8, MU-Fig.14 | Individuare i lavori sovrapposti |
| RF-22 | UC-84 | US-99 | AC-US99-01…03 | MU-Fig.14 | Conoscere il carico di lavoro e la spesa prevista |
| RF-22 | UC-89 | US-104 | AC-US104-01…05 | MU-Fig.18 | Configurare tipologie, frequenze e finestre stagionali |
| RF-22 | UC-92 | US-107 | AC-US107-01…06 | MU-Fig.14 | Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente |
| RF-22 | UC-95 | US-111 | AC-US111-01…06 | MU-Fig.16 | Registrare le lavorazioni a corpo di un contratto |
| RF-22 | UC-95 | US-114 | AC-US114-01…04 | MU-Fig.16 | Aggiornare un contratto |
| RF-23 | UC-46 | US-65 | AC-US65-01…04 | MU-Fig.3, MU-Fig.7 | Essere avvisato subito di un'emergenza |
| RF-23 | UC-58 | US-70 | AC-US70-01…06 | MU-Fig.8 | Chiedere al RUP una variante o un nuovo affidamento |
| RF-23 | UC-67 | US-78 | AC-US78-01…05 | MU-Fig.10 | Ricevere le risposte delle ditte collegate all'intervento |
| RF-23 | UC-85 | US-100 | AC-US100-01…04 | MU-Fig.15 | Essere avvisato degli eventi che richiedono attenzione |
| RF-23 | UC-85 | US-101 | AC-US101-01…04 | MU-Fig.15 | Ricevere anche per email le notifiche urgenti |
| RF-23 | UC-86, UC-87 | US-102 | AC-US102-01…05 | MU-Fig.15 | Consultare il centro notifiche |
| RF-23 | UC-91 | US-106 | AC-US106-01…04 | MU-Fig.18 | Configurare acquisizione delle segnalazioni e notifiche |
| RF-24 | UC-30 | US-34 | AC-US34-01…07 | MU-Fig.3, MU-Fig.4 | Conoscere lo stato di ogni zona |
| RF-24 | UC-30 | US-36 | AC-US36-01…05 | MU-Fig.4 | Riconoscere le zone con dati insufficienti |
| RF-24 | UC-63, UC-64 | US-75 | AC-US75-01…06 | MU-Fig.9 | Preparare un ordine di lavoro dal modello |
| RF-24 | UC-81 | US-96 | AC-US96-01…05 | MU-Fig.14 | Consultare il calendario della manutenzione |
| RF-24 | UC-88 | US-103 | AC-US103-01…05 | MU-Fig.18 | Configurare il calcolo dello stato delle zone |
| RF-24 | UC-89 | US-104 | AC-US104-01…05 | MU-Fig.18 | Configurare tipologie, frequenze e finestre stagionali |
| RF-24 | UC-90 | US-105 | AC-US105-01…04 | MU-Fig.18 | Configurare i modelli di ordine e di sollecito |
| RF-24 | UC-91 | US-106 | AC-US106-01…04 | MU-Fig.18 | Configurare acquisizione delle segnalazioni e notifiche |
| RF-24 | UC-92 | US-107 | AC-US107-01…06 | MU-Fig.14 | Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente |
| RF-24 | UC-95 | US-111 | AC-US111-01…06 | MU-Fig.16 | Registrare le lavorazioni a corpo di un contratto |
| RF-25 | UC-10 | US-11 | AC-US11-01…05 | MU-Fig.21 | Rendere disponibili i perimetri dei lotti |
| RF-25 | UC-29 | US-33 | AC-US33-01…06 | MU-Fig.5 | Consultare la scheda completa di una zona |
| RF-25 | UC-55 | US-68 | AC-US68-01…05 | MU-Fig.8 | Sapere con quale contratto e quale ditta eseguire un intervento |
| RF-25 | UC-62 | US-74 | AC-US74-01…04 | MU-Fig.12 | Associare il contratto di affidamento a un intervento |
| RF-25 | UC-63, UC-64 | US-75 | AC-US75-01…06 | MU-Fig.9 | Preparare un ordine di lavoro dal modello |
| RF-25 | UC-81 | US-96 | AC-US96-01…05 | MU-Fig.14 | Consultare il calendario della manutenzione |
| RF-25 | UC-92 | US-107 | AC-US107-01…06 | MU-Fig.14 | Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente |
| RF-25 | UC-93 | US-108 | AC-US108-01…06 | MU-Fig.16 | Consultare ditte e contratti |
| RF-25 | UC-94 | US-109 | AC-US109-01…04 | MU-Fig.16 | Registrare o aggiornare una ditta |
| RF-25 | UC-95 | US-110 | AC-US110-01…06 | MU-Fig.16 | Registrare un contratto |
| RF-25 | UC-95 | US-111 | AC-US111-01…06 | MU-Fig.16 | Registrare le lavorazioni a corpo di un contratto |
| RF-25 | UC-95 | US-112 | AC-US112-01…04 | MU-Fig.16 | Registrare le lavorazioni a misura di un contratto |
| RF-25 | UC-95 | US-113 | AC-US113-01…04 | MU-Fig.16 | Registrare una variante di contratto |
| RF-25 | UC-95 | US-114 | AC-US114-01…04 | MU-Fig.16 | Aggiornare un contratto |
| RF-25 | UC-96 | US-115 | AC-US115-01…06 | MU-Fig.16 | Disattivare o riattivare una ditta o un contratto |
| RF-26 | UC-05 | US-05 | AC-US05-01…06 | MU-Fig.1 | Utilizzare solo le funzionalità del proprio ruolo |
| RF-26 | UC-07 | US-07 | AC-US07-01…05 | MU-Fig.17 | Creare l'account di un membro del personale |
| RF-26 | UC-08 | US-08 | AC-US08-01…04 | MU-Fig.17 | Modificare i dati di un account |
| RF-26 | UC-09 | US-09 | AC-US09-01…08 | MU-Fig.17 | Disattivare o riattivare un account |
| RF-26 | UC-13, UC-14 | US-16 | AC-US16-01…06 | MU-Fig.6 | Unire zone confinanti |
| RF-26 | UC-13, UC-15 | US-17 | AC-US17-01…05 | MU-Fig.6 | Dividere una zona |
| RF-26 | UC-13, UC-16 | US-18 | AC-US18-01…05 | MU-Fig.6 | Modificare il perimetro di una zona |
| RF-26 | UC-19, UC-20 | US-22 | AC-US22-01…05 | — | Inserire un nuovo elemento del verde |
| RF-26 | UC-22 | US-23 | AC-US23-01…04 | — | Correggere la zona di un elemento |
| RF-26 | UC-21 | US-24 | AC-US24-01…03 | — | Modificare i dati di un elemento |
| RF-26 | UC-21 | US-25 | AC-US25-01…04 | — | Dismettere un elemento |
| RF-26 | UC-55, UC-56 | US-67 | AC-US67-01…06 | MU-Fig.8 | Creare un intervento |
| RF-26 | UC-60 | US-72 | AC-US72-01…05 | MU-Fig.12 | Accogliere una richiesta del DEC |
| RF-26 | UC-61 | US-73 | AC-US73-01…04 | MU-Fig.12 | Respingere una richiesta del DEC |
| RF-26 | UC-73, UC-74 | US-86 | AC-US86-01…07 | MU-Fig.11 | Registrare un controllo con esito positivo |
| RF-26 | UC-77 | US-89 | AC-US89-01…06 | MU-Fig.11 | Registrare una penale |
| RF-26 | UC-94 | US-109 | AC-US109-01…04 | MU-Fig.16 | Registrare o aggiornare una ditta |
| RF-26 | UC-95 | US-110 | AC-US110-01…06 | MU-Fig.16 | Registrare un contratto |
| RF-26 | UC-96 | US-115 | AC-US115-01…06 | MU-Fig.16 | Disattivare o riattivare una ditta o un contratto |
| RF-26 | UC-97 | US-116 | AC-US116-01…05 | MU-Fig.19 | Avere traccia non modificabile delle azioni significative |
| RF-26 | UC-97 | US-117 | AC-US117-01…04 | MU-Fig.19 | Consultare il registro delle azioni |
| RF-26 | UC-98 | US-118 | AC-US118-01…03 | MU-Fig.19 | Filtrare il registro delle azioni |
| RF-26 | UC-98 | US-119 | AC-US119-01…03 | MU-Fig.19 | Esportare il registro delle azioni |

## 7.2 Requisiti non funzionali

Gli RNF descrivono proprietà dell'intero sistema: non è richiesto che ciascuno abbia una User Story dedicata. La tabella riporta gli Use Case e le User Story che li citano, i criteri di accettazione che ne rendono verificabile la soglia e i mockup che li rappresentano; per gli RNF che riguardano l'infrastruttura è indicato come verranno verificati.

| RNF | Use Case | User Story | Acceptance Criteria | Mockup | Note |
|---|---|---|---|---|---|
| RNF-01 | — | — | — | — | Compatibilità. Verificato sui browser indicati durante i test del D2; vale per tutte le schermate. |
| RNF-02 | — | — | — | — | Lingua. Trasversale: interfaccia, messaggi, notifiche e documenti generati in italiano. |
| RNF-03 | — | US-28, US-33, US-48, US-86, US-90 | AC-US28-07, AC-US33-06, AC-US48-05, AC-US86-07, AC-US90-07 | — | Prestazioni |
| RNF-04 | — | — | — | — | Disponibilità. Proprietà dell'infrastruttura: verificata con il deploy e il monitoraggio (D2), non con una singola User Story. |
| RNF-05 | — | US-28 | AC-US28-02 | MU-Fig.3 | Accessibilità. Trasversale: in tutte le schermate lo stato e le priorità sono comunicati con colore, icona e testo (note generali della sezione 6). |
| RNF-06 | — | — | — | — | Usabilità. Verificato con una prova d'uso con un utente nuovo sulle operazioni principali (D2); i mockup della sezione 6 ne sono la base. |
| RNF-07 | UC-01, UC-02, UC-03, UC-04, UC-07, UC-08, UC-09 | US-01, US-02, US-03, US-04 | AC-US01-04, AC-US02-02, AC-US03-04, AC-US04-03 | MU-Fig.1, MU-Fig.2, MU-Fig.17 | Sicurezza degli accessi |
| RNF-08 | — | US-116 | AC-US116-05 | MU-Fig.19 | Tracciabilità |
| RNF-09 | UC-46, UC-48 | US-55, US-59 | AC-US55-03 | MU-Fig.7 | Protezione dei dati personali |
| RNF-10 | — | US-103 | — | MU-Fig.18 | Configurabilità ed estendibilità |
| RNF-11 | — | — | — | — | Salvataggio e ripristino dei dati. Proprietà dell'infrastruttura (backup e ripristino): verificata nel deploy (D2), non con una singola User Story. |