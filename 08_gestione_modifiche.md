# 8. Gestione delle modifiche dopo la baseline

Questa sezione documenta le modifiche significative apportate alla baseline del D1, con una breve sintesi e il collegamento alle relative GitHub Issue e/o Pull Request. La cronologia completa delle modifiche resta tracciata nel repository GitHub.

Dopo la baseline il D1 è un living artifact: contiene sempre lo stato corrente di requisiti, Use Case, User Story, criteri di accettazione e mockup, mentre GitHub conserva la storia e il motivo di ogni modifica. Le decisioni prese prima della baseline sono già riportate nelle sezioni 2–6 (in particolare CLAR-11, CLAR-12 e la tabella «Decisioni del team» della sezione 5) e non compaiono in questa tabella.

**Come viene gestita una modifica**

1. **Apertura.** Chi propone la modifica (revisione del team, docente o Comune) apre una GitHub Issue con l'etichetta `change-request`, indicando il tipo, la descrizione, l'origine e gli artefatti coinvolti.
2. **Analisi d'impatto.** Il team individua gli artefatti impattati seguendo la traceability (sezione 7): RF/RNF, Use Case, User Story, criteri di accettazione e mockup. Gli artefatti dei deliverable successivi (spec, `openapi3.yaml`, codice e test) sono indicati solo se esistono già.
3. **Applicazione.** La modifica viene applicata nella stessa Pull Request agli artefatti del D1 e a quelli successivi coinvolti; la Pull Request chiude la Issue.
4. **Registrazione.** La modifica viene aggiunta alla tabella seguente con un identificatore CH-XX progressivo e lo stato aggiornato.

**Tipi di modifica**

- **Requirement / UC / US / AC / MU Change:** cambia un requisito, uno Use Case, una User Story, un criterio di accettazione o un mockup.
- **Clarification:** rende esplicito un significato prima ambiguo o incompleto, senza cambiare il comportamento richiesto.

**Registro delle modifiche**

| ID | Tipo | Descrizione | Origine | Artefatti impattati | GitHub / Stato |
|---|---|---|---|---|---|
| — | — | Nessuna modifica dopo la baseline v1.0 del D1. | — | — | — |