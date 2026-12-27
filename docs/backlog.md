# Product backlog di Treento

Capacità di partenza: **20 SP per sprint** (sprint di 6 giorni lavorativi), da ricalibrare con la velocity misurata alla fine dello Sprint 1. Gli ID delle User Story sono quelli del D1. Stato: ⏳ da fare · 🔨 in corso · ✅ completata · ⏸️ fuori perimetro.

## Calendario

| Fase | Date | Contenuto |
|---|---|---|
| Sprint 0 – Preparazione | 16/12 – 29/12 | Repository, ambiente, dati iniziali (seed), CI, deploy di prova, Issue dello Sprint 1 |
| Sprint 1 – Accesso e mappa | 04/01 – 11/01 | 18 SP |
| Sprint 2 – Stato delle zone | 12/01 – 19/01 | 17 SP |
| Sprint 3 – Interventi e ordini | 20/01 – 27/01 | 19 SP |
| Sprint 4 – Consigli e controlli | 28/01 – 04/02 | 18 SP |
| Sprint 5 – Riserva: controlli e completamenti | 05/02 – 12/02 | 16 SP |
| Chiusura | 15/02 – 22/02 | D2 finale (diagrammi finali, deployment), aggiornamento del D1, D3 (presentazione e video) |
| Consegna | 23/02 | |

## Epiche nel perimetro

| Epica | Epic del D1 | User story | intent.md creato in |
|---|---|---|---|
| accesso-personale | Epic A | US-01, US-02, US-05, US-07, US-04 | Sprint 1 |
| mappa-aree-verdi | Epic C | US-28, US-31, US-32, US-29 | Sprint 1 |
| stato-consigli | Epic D | US-34, US-38, US-36, US-40, US-41, US-44 | Sprint 2 |
| zone-elementi | Epic B | US-26 | Sprint 2 |
| interventi-controlli | Epic G | US-67, US-68, US-75, US-77, US-81, US-86, US-88, US-84, US-83, US-76 | Sprint 3 |

## Backlog pianificato

| US | User story | Epica | RF | UC | SP | Sprint | Stato |
|---|---|---|---|---|---|---|---|
| US-01 | Accedere a Treento | accesso-personale | RF-01, RF-02 | UC-01 | 3 | Sprint 1 | ⏳ |
| US-02 | Impostare la password personale al primo accesso | accesso-personale | RF-01, RF-03 | UC-02 | 2 | Sprint 1 | ⏳ |
| US-05 | Utilizzare solo le funzionalità del proprio ruolo | accesso-personale | RF-02, RF-26 | UC-05 | 5 | Sprint 1 | ⏳ |
| US-07 | Creare l'account di un membro del personale | accesso-personale | RF-03, RF-01, RF-26 | UC-07 | 3 | Sprint 1 | ⏳ |
| US-28 | Vedere lo stato del verde sulla mappa | mappa-aree-verdi | RF-07 | UC-24 | 5 | Sprint 1 | ⏳ |
| US-34 | Conoscere lo stato di ogni zona | stato-consigli | RF-09, RF-24 | UC-30 | 5 | Sprint 2 | ⏳ |
| US-38 | Capire perché una zona ha un certo stato | stato-consigli | RF-09 | UC-31 | 2 | Sprint 2 | ⏳ |
| US-36 | Riconoscere le zone con dati insufficienti | stato-consigli | RF-09, RF-04, RF-24 | UC-30 | 2 | Sprint 2 | ⏳ |
| US-26 | Registrare un'anomalia su un elemento | zone-elementi | RF-06, RF-09 | UC-23 | 3 | Sprint 2 | ⏳ |
| US-31 | Consultare la scheda sintetica di una zona dalla mappa | mappa-aree-verdi | RF-07, RF-08 | UC-27 | 2 | Sprint 2 | ⏳ |
| US-32 | Consultare l'elenco delle zone | mappa-aree-verdi | RF-08 | UC-28 | 2 | Sprint 2 | ⏳ |
| US-04 | Chiudere la sessione di lavoro | accesso-personale | RF-01 | UC-04 | 1 | Sprint 2 | ⏳ |
| US-67 | Creare un intervento | interventi-controlli | RF-16, RF-26 | UC-55, UC-56 | 3 | Sprint 3 | ⏳ |
| US-68 | Sapere con quale contratto e quale ditta eseguire un intervento | interventi-controlli | RF-16, RF-25 | UC-55 | 5 | Sprint 3 | ⏳ |
| US-75 | Preparare un ordine di lavoro dal modello | interventi-controlli | RF-18, RF-24, RF-25 | UC-63, UC-64 | 5 | Sprint 3 | ⏳ |
| US-77 | Inviare l'ordine alla ditta | interventi-controlli | RF-18, RF-19 | UC-66 | 3 | Sprint 3 | ⏳ |
| US-81 | Aggiornare lo stato di un intervento | interventi-controlli | RF-19, RF-20 | UC-70 | 3 | Sprint 3 | ⏳ |
| US-40 | Ottenere proposte di intervento per una zona | stato-consigli | RF-10 | UC-33 | 5 | Sprint 4 | ⏳ |
| US-41 | Consultare i consigli di intervento di una zona | stato-consigli | RF-10, RF-08 | UC-33 | 3 | Sprint 4 | ⏳ |
| US-44 | Avviare i lavori a partire da un consiglio | stato-consigli | RF-11, RF-16, RF-17 | UC-35, UC-36 | 5 | Sprint 4 | ⏳ |
| US-86 | Registrare un controllo con esito positivo | interventi-controlli | RF-20, RF-09, RF-12, RF-26 | UC-73, UC-74 | 5 | Sprint 4 | ⏳ |
| US-88 | Registrare un controllo con esito negativo | interventi-controlli | RF-20, RF-19 | UC-73, UC-76 | 3 | Sprint 5 (riserva) | ⏳ |
| US-84 | Sollecitare una ditta | interventi-controlli | RF-19, RF-20 | UC-71 | 3 | Sprint 5 (riserva) | ⏳ |
| US-83 | Riconoscere i lavori in ritardo | interventi-controlli | RF-19, RF-21 | UC-78 | 2 | Sprint 5 (riserva) | ⏳ |
| US-76 | Ottenere una proposta per il contenuto dell'ordine | interventi-controlli | RF-18, RF-10 | UC-65 | 5 | Sprint 5 (riserva) | ⏳ |
| US-29 | Filtrare la mappa | mappa-aree-verdi | RF-07 | UC-25 | 3 | Sprint 5 (riserva) | ⏳ |

Totale pianificato: **88 SP** su 26 User Story (di cui 16 SP nello Sprint 5 di riserva).

## Fuori perimetro

Le seguenti User Story del D1 restano nel backlog ma non sono pianificate (93 storie, 289 SP). I dati che producono (zone, elementi, lotti, ditte, contratti, modelli di ordine) sono caricati da uno script di seed come dati di partenza.

| US | User story | Epica | SP | Stato |
|---|---|---|---|---|
| US-03 | Recuperare la password dimenticata | accesso-personale | 3 | ⏸️ |
| US-06 | Consultare gli account del personale | accesso-personale | 2 | ⏸️ |
| US-08 | Modificare i dati di un account | accesso-personale | 2 | ⏸️ |
| US-09 | Disattivare o riattivare un account | accesso-personale | 3 | ⏸️ |
| US-10 | Acquisire le aree cartografate e il censimento del verde | zone-elementi | 8 | ⏸️ |
| US-11 | Rendere disponibili i perimetri dei lotti | zone-elementi | 3 | ⏸️ |
| US-12 | Caricare gli elementi esportati dal gestionale | zone-elementi | 5 | ⏸️ |
| US-13 | Ottenere una proposta di zone dalle aree cartografate | zone-elementi | 8 | ⏸️ |
| US-14 | Raggruppare in zone gli elementi esterni alle aree cartografate | zone-elementi | 3 | ⏸️ |
| US-15 | Esaminare le zone proposte | zone-elementi | 3 | ⏸️ |
| US-16 | Unire zone confinanti | zone-elementi | 5 | ⏸️ |
| US-17 | Dividere una zona | zone-elementi | 5 | ⏸️ |
| US-18 | Modificare il perimetro di una zona | zone-elementi | 5 | ⏸️ |
| US-19 | Rinominare e classificare una zona | zone-elementi | 2 | ⏸️ |
| US-20 | Approvare le zone | zone-elementi | 5 | ⏸️ |
| US-21 | Assegnare automaticamente gli elementi a una zona | zone-elementi | 5 | ⏸️ |
| US-22 | Inserire un nuovo elemento del verde | zone-elementi | 3 | ⏸️ |
| US-23 | Correggere la zona di un elemento | zone-elementi | 2 | ⏸️ |
| US-24 | Modificare i dati di un elemento | zone-elementi | 2 | ⏸️ |
| US-25 | Dismettere un elemento | zone-elementi | 2 | ⏸️ |
| US-27 | Chiudere un'anomalia risolta | zone-elementi | 1 | ⏸️ |
| US-30 | Vedere i singoli elementi sulla mappa | mappa-aree-verdi | 3 | ⏸️ |
| US-33 | Consultare la scheda completa di una zona | mappa-aree-verdi | 5 | ⏸️ |
| US-35 | Avere lo stato delle zone sempre aggiornato | stato-consigli | 3 | ⏸️ |
| US-37 | Tenere conto del meteo nello stato delle zone | stato-consigli | 3 | ⏸️ |
| US-39 | Consultare la storia degli stati di una zona | stato-consigli | 2 | ⏸️ |
| US-42 | Sapere come un consiglio si colloca nel contratto | stato-consigli | 3 | ⏸️ |
| US-43 | Leggere la motivazione completa di un consiglio | stato-consigli | 3 | ⏸️ |
| US-45 | Rimandare un consiglio | stato-consigli | 2 | ⏸️ |
| US-46 | Dichiarare non necessario un intervento consigliato | stato-consigli | 2 | ⏸️ |
| US-47 | Valutare l'utilità di un consiglio | stato-consigli | 1 | ⏸️ |
| US-48 | Ricercare gli interventi nello storico | storico | 5 | ⏸️ |
| US-49 | Consultare il dettaglio di un intervento | storico | 3 | ⏸️ |
| US-50 | Esportare i risultati dello storico | storico | 3 | ⏸️ |
| US-51 | Allegare documenti e fotografie a un intervento | storico | 3 | ⏸️ |
| US-52 | Preparare l'importazione dello storico dal gestionale | storico | 5 | ⏸️ |
| US-53 | Consolidare lo storico importato | storico | 3 | ⏸️ |
| US-54 | Correggere i record non associati durante l'importazione | storico | 3 | ⏸️ |
| US-55 | Ricevere periodicamente le segnalazioni dei cittadini | segnalazioni | 5 | ⏸️ |
| US-56 | Avere le segnalazioni già associate e classificate | segnalazioni | 5 | ⏸️ |
| US-57 | Collegare automaticamente le segnalazioni ai lavori già programmati | segnalazioni | 3 | ⏸️ |
| US-58 | Richiedere un'acquisizione immediata delle segnalazioni | segnalazioni | 2 | ⏸️ |
| US-59 | Consultare le segnalazioni | segnalazioni | 3 | ⏸️ |
| US-60 | Prendere in carico una segnalazione | segnalazioni | 2 | ⏸️ |
| US-61 | Correggere la classificazione di una segnalazione | segnalazioni | 2 | ⏸️ |
| US-62 | Gestire le segnalazioni duplicate | segnalazioni | 3 | ⏸️ |
| US-63 | Collegare una segnalazione al lavoro che la risolve | segnalazioni | 3 | ⏸️ |
| US-64 | Chiudere una segnalazione | segnalazioni | 2 | ⏸️ |
| US-65 | Essere avvisato subito di un'emergenza | segnalazioni | 3 | ⏸️ |
| US-66 | Gestire un'emergenza | segnalazioni | 3 | ⏸️ |
| US-69 | Creare un intervento urgente per un'emergenza | interventi-controlli | 2 | ⏸️ |
| US-70 | Chiedere al RUP una variante o un nuovo affidamento | interventi-controlli | 3 | ⏸️ |
| US-71 | Consultare le richieste in attesa di decisione | interventi-controlli | 2 | ⏸️ |
| US-72 | Accogliere una richiesta del DEC | interventi-controlli | 2 | ⏸️ |
| US-73 | Respingere una richiesta del DEC | interventi-controlli | 2 | ⏸️ |
| US-74 | Associare il contratto di affidamento a un intervento | interventi-controlli | 2 | ⏸️ |
| US-78 | Ricevere le risposte delle ditte collegate all'intervento | interventi-controlli | 5 | ⏸️ |
| US-79 | Associare manualmente una risposta non riconosciuta | interventi-controlli | 2 | ⏸️ |
| US-80 | Consultare la corrispondenza di un lavoro | interventi-controlli | 2 | ⏸️ |
| US-82 | Annullare un intervento non ancora ordinato | interventi-controlli | 2 | ⏸️ |
| US-85 | Sapere quali lavori controllare | interventi-controlli | 3 | ⏸️ |
| US-87 | Registrare un controllo con esito positivo con riserva | interventi-controlli | 2 | ⏸️ |
| US-89 | Registrare una penale | interventi-controlli | 3 | ⏸️ |
| US-90 | Tenere sotto controllo i lavori dalla dashboard | monitoraggio | 5 | ⏸️ |
| US-91 | Valutare l'operato delle ditte con gli indicatori | monitoraggio | 5 | ⏸️ |
| US-92 | Valutare la gestione del verde con gli indicatori | monitoraggio | 3 | ⏸️ |
| US-93 | Conoscere la spesa per lavori | monitoraggio | 3 | ⏸️ |
| US-94 | Filtrare e confrontare gli indicatori | monitoraggio | 3 | ⏸️ |
| US-95 | Esportare gli indicatori | monitoraggio | 1 | ⏸️ |
| US-96 | Consultare il calendario della manutenzione | monitoraggio | 5 | ⏸️ |
| US-97 | Pianificare un intervento nel calendario | monitoraggio | 2 | ⏸️ |
| US-98 | Individuare i lavori sovrapposti | monitoraggio | 3 | ⏸️ |
| US-99 | Conoscere il carico di lavoro e la spesa prevista | monitoraggio | 3 | ⏸️ |
| US-100 | Essere avvisato degli eventi che richiedono attenzione | monitoraggio | 5 | ⏸️ |
| US-101 | Ricevere anche per email le notifiche urgenti | monitoraggio | 3 | ⏸️ |
| US-102 | Consultare il centro notifiche | monitoraggio | 3 | ⏸️ |
| US-103 | Configurare il calcolo dello stato delle zone | configurazione-contratti | 3 | ⏸️ |
| US-104 | Configurare tipologie, frequenze e finestre stagionali | configurazione-contratti | 3 | ⏸️ |
| US-105 | Configurare i modelli di ordine e di sollecito | configurazione-contratti | 3 | ⏸️ |
| US-106 | Configurare acquisizione delle segnalazioni e notifiche | configurazione-contratti | 2 | ⏸️ |
| US-107 | Spostare la scadenza di una lavorazione a corpo quando il contratto lo consente | configurazione-contratti | 3 | ⏸️ |
| US-108 | Consultare ditte e contratti | configurazione-contratti | 3 | ⏸️ |
| US-109 | Registrare o aggiornare una ditta | configurazione-contratti | 2 | ⏸️ |
| US-110 | Registrare un contratto | configurazione-contratti | 3 | ⏸️ |
| US-111 | Registrare le lavorazioni a corpo di un contratto | configurazione-contratti | 5 | ⏸️ |
| US-112 | Registrare le lavorazioni a misura di un contratto | configurazione-contratti | 2 | ⏸️ |
| US-113 | Registrare una variante di contratto | configurazione-contratti | 3 | ⏸️ |
| US-114 | Aggiornare un contratto | configurazione-contratti | 2 | ⏸️ |
| US-115 | Disattivare o riattivare una ditta o un contratto | configurazione-contratti | 3 | ⏸️ |
| US-116 | Avere traccia non modificabile delle azioni significative | configurazione-contratti | 5 | ⏸️ |
| US-117 | Consultare il registro delle azioni | configurazione-contratti | 3 | ⏸️ |
| US-118 | Filtrare il registro delle azioni | configurazione-contratti | 2 | ⏸️ |
| US-119 | Esportare il registro delle azioni | configurazione-contratti | 1 | ⏸️ |
