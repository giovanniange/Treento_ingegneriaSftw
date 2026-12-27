# Istruzioni per l'agente – Treento

> Regole vincolanti per qualsiasi agente AI (OpenCode, Claude, Copilot…) che lavora su questo repository.
> Progetto del corso di Ingegneria del Software – DISI, Università di Trento.

## 1. Il progetto in breve

Treento è la web app dell'ufficio del verde del Comune di Trento. Gli utenti sono il personale comunale:

- **DEC** (Direttore dell'Esecuzione del Contratto, anche assistenti): consulta la mappa e lo stato delle zone, decide sui consigli, crea interventi, prepara e invia gli ordini alle ditte, registra i controlli.
- **RUP** (Responsabile Unico del Progetto): consulta tutto in sola lettura, decide sulle richieste di variante o nuovo affidamento, gestisce ditte e contratti.
- **Amministratore**: gestisce gli account e la configurazione.

Non esiste registrazione autonoma: gli account li crea l'amministratore. Il territorio è diviso in 7 lotti, ognuno con un contratto. Lo stato di una zona è verde, giallo, rosso o grigio (dati insufficienti).

## 2. Dove trovare le informazioni

| Cosa | Dove |
|---|---|
| Requisiti (RF, RNF, CLAR), elenco degli Use Case, AC delle US pianificate | `docs/requirements.md` |
| Documento D1 completo (Use Case, User Story, mockup) | `docs/D1/` |
| Product backlog, sprint e stato delle US | `docs/backlog.md` |
| Contratto delle API | `docs/openapi3.yaml` |
| Intent di un'epica | `specs/<epica>/intent.md` |
| Specifica e piano di una US | `specs/<epica>/us-NN-<slug>/spec.md` e `plan.md` |
| Mockup delle schermate | `docs/D1/06_mockup/` |

Se un'informazione manca o è ambigua, **non inventarla**: fermati e chiedi. Non aggiungere requisiti, campi o comportamenti che non sono nella spec.

## 3. Principio: niente spec, niente codice

Non scrivere né modificare codice applicativo senza una `spec.md` approvata per la US. Il ciclo di ogni User Story è:

1. **Spec** – `spec.md` a partire dagli AC del D1, riscritti in Given/When/Then. Sezioni obbligatorie: User story, Criteri di accettazione, Architettura (impatto sul diagramma dei componenti), Classi (impatto sul diagramma delle classi), API endpoint, Schema DB. Se una sezione non ha impatto, scriverlo esplicitamente.
2. **Contratto** – aggiorna `docs/openapi3.yaml` per ogni endpoint nuovo o modificato, con tutti i codici di risposta (200/201/204/400/401/403/404/409).
3. **Piano** – `plan.md` con task numerati, file coinvolti e dipendenze tra task. **Attendi l'approvazione umana prima di procedere.**
4. **Test prima del codice** – scrivi i test in `tests/<epica>/` derivandoli dagli AC (almeno: caso valido, caso non valido, caso limite). I test devono fallire prima dell'implementazione.
5. **Implementazione** – scrivi solo il codice necessario a far passare i test e rispettare la spec.
6. **Verifica** – esegui `npm test`: tutti i test devono passare, senza regressioni.

Ogni test riporta nel nome l'AC che verifica, ad esempio `AC-US01-03`.

## 4. Vincoli tecnici non negoziabili

- **Backend:** Node.js ≥ 22 con **ES Modules** (`import`/`export`), **Express 5**, **Mongoose 8**, **JWT** (`jsonwebtoken`), password con **bcrypt**.
- **Frontend:** **Vue 3** + **Vite** + **Vue Router**, nella cartella `frontend/`. Mappa con Leaflet e cartografia OpenStreetMap.
- **Test:** **Jest** + **Supertest**, database di test con `mongodb-memory-server`.
- **Struttura del backend:** `src/routes/` (solo routing), `src/controllers/` (gestione richiesta/risposta), `src/services/` (logica di dominio), `src/models/` (schemi Mongoose), `src/middleware/` (autenticazione JWT e controllo dei ruoli), `src/utils/`. **Nessuna logica di business nei router.**
- **API:** prefisso `/api/v1`, risorse al plurale, codici HTTP corretti, errori nel formato `{ "error": "<codice>", "message": "<testo in italiano>" }`.
- **Sicurezza:**
  - mai password in chiaro, né nel database né nei log;
  - tutte le rotte protette usano il middleware di autenticazione e il controllo del ruolo;
  - nessun segreto nel codice: i valori reali stanno solo in `.env`, mentre `.env.example` riporta solo i nomi delle variabili;
  - nessun dato personale dei cittadini che inviano segnalazioni (RNF-09).
- **Lingua:** interfaccia, messaggi di errore e testi generati in **italiano** (RNF-02). Codice, nomi di variabili e commit in inglese o italiano, ma coerenti nello stesso file.
- **Dipendenze:** non installare librerie non elencate qui senza chiedere.

## 5. Policy Git

- L'agente **non esegue mai** `git commit`, `git push`, `git merge`, `git rebase`, `git reset`, `git checkout` o altre operazioni che modificano la storia o cambiano ramo.
- Può usare comandi di sola lettura (`git status`, `git diff`, `git log`).
- Le modifiche restano nel working tree per la revisione: il commit è sempre un'azione dello studente.

## 6. Checklist prima di dire «fatto»

- [ ] Il codice rispetta ogni AC della spec, e ogni AC ha almeno un test.
- [ ] `npm test` passa senza errori né regressioni.
- [ ] `docs/openapi3.yaml` è aggiornato se sono cambiati endpoint, parametri o schemi.
- [ ] Le differenze tra piano ed esecuzione sono annotate in `plan.md`.
- [ ] Nessun segreto, nessun `console.log` di debug, nessun file non necessario.
