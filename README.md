# 🌳 Treento – Gestione del verde pubblico di Trento

> **Progetto del corso di Ingegneria del Software**
> *Dipartimento di Ingegneria e Scienza dell'Informazione (DISI) – Università degli Studi di Trento – A.A. 2026/2027*

<!-- Badge da attivare dopo la configurazione di GitHub Actions:
[![Node.js CI](https://github.com/<owner>/<repo>/actions/workflows/node.js.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/node.js.yml)
-->
![Node.js >= 22](https://img.shields.io/badge/Node.js-%3E%3D22-green.svg) ![OpenAPI 3.0](https://img.shields.io/badge/OpenAPI-3.0-brightgreen.svg)

---

## 📑 Indice

1. [📖 Il progetto](#1--il-progetto)
2. [👥 Il team](#2--il-team)
3. [🧠 Metodo di lavoro: Spec-Driven Development](#3--metodo-di-lavoro-spec-driven-development)
4. [📐 Architettura e modelli UML](#4--architettura-e-modelli-uml)
5. [📋 Product backlog e sprint](#5--product-backlog-e-sprint)
6. [🌿 Git workflow e convenzioni](#6--git-workflow-e-convenzioni)
7. [🚀 Installazione, configurazione ed esecuzione](#7--installazione-configurazione-ed-esecuzione)
8. [📚 Documenti del progetto](#8--documenti-del-progetto)

---

## 1. 📖 Il progetto

**Treento** è la web app dell'ufficio del verde del Comune di Trento. Riunisce in un unico quadro le informazioni oggi sparse tra cartografia, gestionale, contratti, segnalazioni dei cittadini e corrispondenza con le ditte, e aiuta il personale a decidere dove e quando intervenire.

- **Mappa e stato delle zone:** il territorio è diviso in zone, ognuna con uno stato – 🟢 in ordine, 🟡 richiede attenzione, 🔴 richiede lavori, ⚪ dati insufficienti – calcolato da interventi, controlli, segnalazioni e anomalie.
- **Consigli di intervento:** il sistema propone cosa fare e perché; la decisione resta sempre al personale.
- **Interventi e ordini:** dall'intervento all'ordine alla ditta titolare del contratto del lotto, fino al controllo dei lavori.

**Ruoli:** DEC (Direttore dell'Esecuzione del Contratto), RUP (Responsabile Unico del Progetto), Amministratore. Gli account sono creati dall'amministratore: non esiste registrazione autonoma.

### Architettura in breve

- **Backend (`/src`)**: API REST con **Node.js (ES Modules)** ed **Express 5**, persistenza su **MongoDB** con **Mongoose**, autenticazione **JWT**, contratto delle API in **OpenAPI 3** (`docs/openapi3.yaml`) consultabile con Swagger UI su `/api-docs`.
- **Frontend (`/frontend`)**: single page application **Vue 3** + **Vite** + **Vue Router**, mappa con **Leaflet** e cartografia **OpenStreetMap**.
- **Qualità**: test con **Jest** e **Supertest**, integrazione continua e deploy con **GitHub Actions** e **Render**.

---

## 2. 👥 Il team

| Membro | Ruolo nel progetto |
|---|---|
| _(nome)_ | Sviluppo (specifiche, piani, codice e test con l'agente), Product Owner |
| _(nome)_ | Revisione delle Pull Request, verifica dei test e degli AC, documentazione |
| _(nome)_ | Revisione delle Pull Request, verifica dei test e degli AC, documentazione |

Ogni Pull Request è approvata da un membro diverso da chi l'ha aperta.

---

## 3. 🧠 Metodo di lavoro: Spec-Driven Development

Lo sviluppo è assistito da un agente AI (OpenCode), vincolato dalle specifiche: lo studente definisce requisiti, contratti e test, l'agente esegue, lo studente verifica. Le regole per l'agente sono in [`AGENTS.md`](AGENTS.md).

```mermaid
flowchart LR
    A["User Story e AC<br><i>(D1)</i>"] --> B["spec.md<br><i>Given/When/Then, API, classi, DB</i>"]
    B --> C["openapi3.yaml"]
    C --> D["plan.md<br><i>approvato da una persona</i>"]
    D --> E["Test (rossi)"]
    E --> F["Codice (verdi)"]
    F --> G["Pull Request<br><i>review + CI</i>"]
    G -->|merge| H["develop"]
```

Per ogni User Story: Issue → ramo `feature/us-NN-slug` → `specs/<epica>/us-NN-slug/spec.md` → `docs/openapi3.yaml` → `plan.md` → test → codice → Pull Request con review → merge.

---

## 4. 📐 Architettura e modelli UML

I diagrammi dei componenti e delle classi sono aggiornati alla fine di ogni sprint in [`docs/diagrams/`](docs/diagrams/) (`CMP-S1`, `CLS-S1`, …, `CMP-FIN`, `CLS-FIN`).

_(Da completare alla fine dello Sprint 1 con il modello di dominio e la mappa degli endpoint.)_

---

## 5. 📋 Product backlog e sprint

Il backlog completo, con stato delle User Story ed epiche, è in [`docs/backlog.md`](docs/backlog.md).

| Fase | Date | Obiettivo |
|---|---|---|
| Sprint 0 – Preparazione | 16/12 – 29/12 | Repository, ambiente, dati iniziali, CI, deploy di prova |
| Sprint 1 – Accesso e mappa | 04/01 – 11/01 | Accesso, ruoli, account, mappa con lo stato delle zone |
| Sprint 2 – Stato delle zone | 12/01 – 19/01 | Calcolo dello stato e motivazione, anomalie, scheda ed elenco delle zone |
| Sprint 3 – Interventi e ordini | 20/01 – 27/01 | Interventi, contratto e ditta, ordine e invio, avanzamento |
| Sprint 4 – Consigli e controlli | 28/01 – 04/02 | Consigli di intervento, avvio dei lavori da un consiglio, controllo positivo |
| Sprint 5 – Riserva | 05/02 – 12/02 | Controllo negativo, sollecito, ritardi, proposta dell'ordine, filtri |

### Diario degli sprint

_(Compilato alla chiusura di ogni sprint: obiettivo, User Story completate, modifiche a codice e API, diagrammi aggiornati, test, uso dell'agente e retrospettiva.)_

---

## 6. 🌿 Git workflow e convenzioni

Il repository usa **GitFlow**:

- **`main`** – versione stabile; ogni merge avvia test e deploy.
- **`develop`** – integrazione degli sprint.
- **`feature/us-NN-slug`** – una User Story (es. `feature/us-01-login`), con Pull Request verso `develop`.
- **`fix/…`**, **`docs/…`** – correzioni e documentazione.

I commit seguono i **Conventional Commits**: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`, `ci`, con riferimento alla Issue (es. `feat(auth): add login endpoint (#12)`).

Le modifiche ai requisiti dopo la baseline del D1 passano da una Issue con etichetta `change-request` e sono registrate nella sezione 8 del D1.

---

## 7. 🚀 Installazione, configurazione ed esecuzione

**Prerequisiti:** Node.js ≥ 22, npm ≥ 10, un database MongoDB (locale o MongoDB Atlas).

```bash
git clone <url-del-repository>
cd treento
npm run install:all          # dipendenze di backend e frontend
cp .env.example .env         # poi inserire i valori reali
npm run seed                 # carica i dati iniziali (zone, lotti, ditte, contratti, account di prova)
npm run dev                  # backend su http://localhost:8080
npm run dev:frontend         # frontend su http://localhost:5173
npm test                     # test automatici
```

_(Comandi e variabili d'ambiente da confermare alla fine dello Sprint 0.)_

---

## 8. 📚 Documenti del progetto

| Documento | Dove |
|---|---|
| D1 – Descrizione del progetto e requisiti | [`docs/D1/`](docs/D1/) |
| Requisiti per lo sviluppo (estratto del D1) | [`docs/requirements.md`](docs/requirements.md) |
| Product backlog | [`docs/backlog.md`](docs/backlog.md) |
| Contratto delle API (OpenAPI 3) | [`docs/openapi3.yaml`](docs/openapi3.yaml) |
| Specifiche e piani delle User Story | [`specs/`](specs/) |
| Istruzioni per l'agente | [`AGENTS.md`](AGENTS.md) |
