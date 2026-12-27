## Cosa cambia
Closes #<issue> – US-NN <titolo>

<breve descrizione delle modifiche>

## Definition of Done
- [ ] Il codice è nel ramo `feature/us-NN-slug` e la PR punta a `develop`.
- [ ] Ogni AC-USNN-YY ha un test automatico (o una verifica manuale documentata in `plan.md`).
- [ ] `npm test` passa in locale e la CI è verde.
- [ ] `spec.md` e `plan.md` sono presenti; le differenze tra piano ed esecuzione sono annotate.
- [ ] `docs/openapi3.yaml` descrive ogni endpoint nuovo o modificato.
- [ ] `docs/backlog.md` è aggiornato con lo stato della US.
- [ ] RNF pertinenti verificati (browser RNF-01, italiano RNF-02, tempi RNF-03, accessibilità RNF-05, sicurezza RNF-07).
- [ ] Nessuna credenziale nel repository (`.env` escluso, `.env.example` solo con i nomi).
- [ ] Traceability aggiornata: RF → US → AC → test.

## Come verificarlo
Passi per il revisore (comandi, account di prova da usare, schermate da controllare).

## Screenshot
Per le modifiche al frontend: desktop e mobile.

## Prompt usati
Prompt principali dati all'agente per spec, piano e implementazione.
