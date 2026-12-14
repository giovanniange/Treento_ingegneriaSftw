from gen import flow, dot


@flow('UF-01_accesso')
def uf01():
    N = [('s', 'start', ''),
         ('a1', 'user', 'Apre Treento dal browser'),
         ('v1', 'screen', 'Schermata di accesso', 'MU-Fig.1'),
         ('d0', 'dec', 'Ricorda la\npassword?'),
         ('a2', 'user', 'Inserisce nome utente\ne password'),
         ('d1', 'dec', 'Credenziali\ncorrette?'),
         ('d2', 'dec', '5° tentativo\nfallito?'),
         ('v2', 'screen', 'Messaggio di errore generico\ne tentativi rimasti'),
         ('v3', 'warn', 'Account bloccato per 30 minuti\n(si sblocca da solo o\nlo sblocca l\'amministratore)'),
         ('d3', 'dec', 'Password\ntemporanea?'),
         ('d4', 'dec', 'Ricevuta da\nmeno di 72 ore?'),
         ('v4', 'warn', 'Password temporanea scaduta:\nchiederne una nuova\nall\'amministratore'),
         ('a3', 'user', 'Imposta la password personale', 'MU-Fig.2'),
         ('v6', 'ok', 'Pagina iniziale del proprio ruolo\nDEC e RUP: mappa delle zone (MU-Fig.3)\nAmministratore: account (MU-Fig.17)'),
         ('r1', 'user', 'Chiede il recupero e indica\nl\'email istituzionale', 'MU-Fig.2'),
         ('v5', 'screen', 'Conferma generica: se l\'account esiste\narriva un collegamento valido 10 minuti'),
         ('r2', 'user', 'Apre il collegamento\nricevuto via email'),
         ('d5', 'dec', 'Collegamento\nancora valido?'),
         ('r3', 'user', 'Sceglie la nuova password'),
         ('e1', 'end', ''), ('e2', 'end', ''), ('e3', 'end', '')]
    E = [('s', 'a1'), ('a1', 'v1'), ('v1', 'd0'),
         ('d0', 'a2', 'sì'), ('a2', 'd1'),
         ('d1', 'd2', 'no'), ('d2', 'v2', 'no'), ('v2', 'a2', None, 'constraint=false'),
         ('d2', 'v3', 'sì'), ('v3', 'e1'),
         ('d1', 'd3', 'sì'), ('d3', 'v6', 'no'), ('d3', 'd4', 'sì'),
         ('d4', 'v4', 'no'), ('v4', 'e2'), ('d4', 'a3', 'sì'), ('a3', 'v6'), ('v6', 'e3'),
         ('d0', 'r1', 'no'), ('r1', 'v5'), ('v5', 'r2'), ('r2', 'd5'),
         ('d5', 'r1', 'no', 'constraint=false'), ('d5', 'r3', 'sì'), ('r3', 'v1', None, 'constraint=false')]
    return dot('UF-01', N, E)


@flow('UF-02_consiglio')
def uf02():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Mappa delle zone colorate per stato', 'MU-Fig.3'),
         ('a1', 'user', 'Filtra la mappa o cerca una zona\n(oppure la sceglie dall\'elenco)', 'MU-Fig.3 · MU-Fig.4'),
         ('v2', 'screen', 'Scheda sintetica: stato con motivo,\nultimi lavori, segnalazioni aperte', 'MU-Fig.3'),
         ('a2', 'user', 'Apre la scheda completa'),
         ('v3', 'screen', 'Scheda della zona: stato, «perché è di questo colore»,\nconsigli di intervento, contratti del lotto', 'MU-Fig.5'),
         ('d0', 'dec', 'Zona grigia per\ndati non aggiornati?'),
         ('a0', 'user', 'Chiede di calcolare lo stato\ncon i dati disponibili'),
         ('d1', 'dec', 'Ci sono consigli\nattivi?'),
         ('v4', 'screen', 'Nessun lavoro consigliato:\nindicata la prossima scadenza'),
         ('a3', 'user', 'Legge il consiglio e,\nse serve, la motivazione completa'),
         ('d2', 'dec', 'Decisione\ndel DEC'),
         ('r1', 'user', 'Indica motivazione\ne data di riesame'),
         ('o1', 'ok', 'Consiglio rimandato:\nriproposto alla data indicata'),
         ('n1', 'user', 'Indica la motivazione\n(es. già eseguito, verificato sul posto)'),
         ('o2', 'ok', 'Consiglio tolto da quelli attivi;\ndecisione registrata'),
         ('d3', 'dec', 'Posizione nel\ncontratto?'),
         ('c1', 'screen', 'Lavorazione a corpo prevista\ncon la sua scadenza'),
         ('l1', 'link', 'Sollecito alla ditta o controllo\n→ UF-04'),
         ('l2', 'link', 'Bozza di intervento precompilata\n→ UF-03'),
         ('l3', 'link', 'Intervento e richiesta al RUP\n→ UF-06'),
         ('g', 'user', 'Facoltativo: giudica\nl\'utilità del consiglio'),
         ('e1', 'end', ''), ('e2', 'end', '')]
    E = [('s', 'v1'), ('v1', 'a1'), ('a1', 'v2'), ('v2', 'a2'), ('a2', 'v3'), ('v3', 'd0'),
         ('d0', 'a0', 'sì'), ('a0', 'v3', None, 'constraint=false'), ('d0', 'd1', 'no'),
         ('d1', 'v4', 'no'), ('v4', 'e1'), ('d1', 'a3', 'sì'), ('a3', 'd2'),
         ('d2', 'r1', 'rimandare'), ('r1', 'o1'), ('o1', 'g'),
         ('d2', 'n1', 'non necessario'), ('n1', 'o2'), ('o2', 'g'),
         ('d2', 'd3', 'avviare i lavori'),
         ('d3', 'c1', 'a corpo'), ('c1', 'l1'),
         ('d3', 'l2', 'a misura'), ('d3', 'l3', 'non previsto'),
         ('g', 'e2')]
    return dot('UF-02', N, E)


@flow('UF-03_intervento_ordine')
def uf03():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Bozza di intervento precompilata\n(da consiglio, da segnalazione o manuale)', 'MU-Fig.8'),
         ('a1', 'user', 'Verifica zona, lavori, scadenza\ne costo stimato; conferma'),
         ('d1', 'dec', 'Sovrapposto a un\naltro lavoro?'),
         ('a2', 'user', 'Conferma comunque, sposta il periodo\no collega al lavoro esistente'),
         ('d2', 'dec', 'Previsto da un\ncontratto attivo?'),
         ('l1', 'link', 'Lavoro non previsto:\nrichiesta al RUP → UF-06'),
         ('o1', 'ok', 'Intervento salvato «da ordinare»\ncon contratto e ditta'),
         ('d3', 'dec', 'Preparare subito\nl\'ordine?'),
         ('v2', 'screen', 'Resta tra i lavori da ordinare\nnella dashboard', 'MU-Fig.13'),
         ('v3', 'screen', 'Ordine precompilato dal modello,\ncon testo proposto dal sistema', 'MU-Fig.9'),
         ('a3', 'user', 'Controlla e modifica il testo,\nallega i documenti richiesti'),
         ('d4', 'dec', 'Ordine\ncompleto?'),
         ('w1', 'warn', 'Indicati campi e documenti mancanti:\ninvio bloccato'),
         ('v4', 'screen', 'Anteprima del messaggio\nalla ditta'),
         ('a4', 'user', 'Conferma esplicitamente l\'invio'),
         ('o2', 'ok', 'Ordine inviato dalla posta istituzionale:\nstato «ordine inviato»', 'MU-Fig.10'),
         ('v5', 'screen', 'Notifica: risposta della ditta collegata\nall\'intervento', 'MU-Fig.15'),
         ('d5', 'dec', 'La ditta\naccetta?'),
         ('w2', 'warn', 'Intervento di nuovo «da ordinare»'),
         ('a5', 'user', 'Aggiorna lo stato: accettato,\nin corso, concluso', 'MU-Fig.10'),
         ('d6', 'dec', 'Lavoro\nconcluso?'),
         ('a6', 'user', 'Sollecita la ditta con un nuovo termine\n(la scadenza originale resta registrata)'),
         ('o3', 'ok', '«Concluso, in attesa di controllo»:\nnon conta come ritardo'),
         ('l2', 'link', 'Controllo del lavoro\n→ UF-04'),
         ('e1', 'end', ''), ('e2', 'end', ''), ('e3', 'end', ''), ('e4', 'end', '')]
    E = [('s', 'v1'), ('v1', 'a1'), ('a1', 'd1'),
         ('d1', 'a2', 'sì'), ('a2', 'd2'), ('d1', 'd2', 'no'),
         ('d2', 'l1', 'no'), ('l1', 'e1'), ('d2', 'o1', 'sì'), ('o1', 'd3'),
         ('d3', 'v2', 'no'), ('v2', 'e2'), ('d3', 'v3', 'sì'), ('v3', 'a3'), ('a3', 'd4'),
         ('d4', 'w1', 'no'), ('w1', 'a3', None, 'constraint=false'), ('d4', 'v4', 'sì'), ('v4', 'a4'), ('a4', 'o2'),
         ('o2', 'v5'), ('v5', 'd5'), ('d5', 'w2', 'no'), ('w2', 'e3'), ('d5', 'a5', 'sì'), ('a5', 'd6'),
         ('d6', 'a6', 'no, scadenza\nsuperata'), ('a6', 'v5', None, 'constraint=false'), ('d6', 'o3', 'sì'), ('o3', 'l2'), ('l2', 'e4')]
    return dot('UF-03', N, E)


@flow('UF-04_controllo')
def uf04():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Notifica di lavoro concluso o di\nlavorazione a corpo in scadenza', 'MU-Fig.15'),
         ('v2', 'screen', 'Lavori da controllare\n(conclusi, a corpo scaduti, da ricontrollare)'),
         ('a1', 'user', 'Sceglie il lavoro e fa il sopralluogo'),
         ('a2', 'user', 'Registra data, elementi controllati,\nnote e fotografie', 'MU-Fig.11'),
         ('d1', 'dec', 'Esito del\ncontrollo?'),
         ('a3', 'user', 'Descrive la riserva'),
         ('o1', 'ok', 'Lavoro chiuso e inserito nello storico;\nstato della zona ricalcolato'),
         ('v3', 'screen', 'Proposta di chiudere le\nsegnalazioni collegate'),
         ('d2', 'dec', 'Carenze da far\nsistemare?'),
         ('l1', 'link', 'Nuovo intervento\n→ UF-03'),
         ('a4', 'user', 'Descrive le carenze'),
         ('d3', 'dec', 'Già sollecitato e\ntermine scaduto?'),
         ('d4', 'dec', 'Penale o nuovo\nsollecito?'),
         ('v4', 'screen', 'Sollecito precompilato\ncon le carenze', 'MU-Fig.11'),
         ('a5', 'user', 'Indica il nuovo termine e invia'),
         ('w1', 'warn', 'Lavoro di nuovo da eseguire;\nla zona resta nel suo stato'),
         ('a6', 'user', 'Sceglie il sollecito di riferimento\ne indica il motivo'),
         ('w2', 'warn', 'Penale registrata\nper ditta e contratto'),
         ('e1', 'end', ''), ('e2', 'end', ''), ('e3', 'end', ''), ('e4', 'end', '')]
    E = [('s', 'v1'), ('v1', 'v2'), ('v2', 'a1'), ('a1', 'a2'), ('a2', 'd1'),
         ('d1', 'o1', 'positivo'), ('d1', 'a3', 'con riserva'), ('a3', 'o1'), ('o1', 'v3'), ('v3', 'd2'),
         ('d2', 'l1', 'sì'), ('d2', 'e1', 'no'), ('l1', 'e4'),
         ('d1', 'a4', 'negativo'), ('a4', 'd3'),
         ('d3', 'v4', 'no'), ('d3', 'd4', 'sì'), ('d4', 'v4', 'nuovo sollecito'), ('d4', 'a6', 'penale'),
         ('a6', 'w2'), ('w2', 'e2'),
         ('v4', 'a5'), ('a5', 'w1'), ('w1', 'e3')]
    return dot('UF-04', N, E)


@flow('UF-05_segnalazione')
def uf05():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Notifica delle nuove segnalazioni\n(acquisite ogni 2 giorni o su richiesta)', 'MU-Fig.15'),
         ('v2', 'screen', 'Elenco delle segnalazioni,\nemergenze in evidenza', 'MU-Fig.7'),
         ('d0', 'dec', 'È un\'emergenza?'),
         ('m1', 'user', 'Consulta foto, posizione ed elemento\ne prende in carico l\'emergenza'),
         ('dm', 'dec', 'Emergenza\nconfermata?'),
         ('m2', 'user', 'La riclassifica come ordinaria\no la chiude indicando il motivo'),
         ('dmi', 'dec', 'Intervento già aperto\nsull\'elemento?'),
         ('om', 'ok', 'Emergenza collegata\nall\'intervento esistente'),
         ('lm', 'link', 'Intervento urgente precompilato\n→ UF-03'),
         ('a1', 'user', 'Apre la segnalazione\n(o il gruppo di duplicati)'),
         ('d1', 'dec', 'Zona e classificazione\ncorrette?'),
         ('a2', 'user', 'Corregge zona, elemento,\ntipologia o urgenza'),
         ('d2', 'dec', 'Gruppo di duplicati\nproposto?'),
         ('a3', 'user', 'Conferma il gruppo\no ne separa qualcuna'),
         ('a4', 'user', 'Prende in carico\n(vale per tutto il gruppo)'),
         ('d3', 'dec', 'Lavoro già programmato\nentro 7 giorni?'),
         ('o1', 'ok', 'Collegata a quel lavoro:\nla programmazione prevale'),
         ('d4', 'dec', 'Serve un\nlavoro?'),
         ('a5', 'user', 'Collega a un intervento aperto\no ne crea uno nuovo'),
         ('l1', 'link', 'Intervento\n→ UF-03'),
         ('a6', 'user', 'Chiude la segnalazione con il motivo\n(non pertinente, già risolta)'),
         ('e1', 'end', ''), ('e2', 'end', ''), ('e3', 'end', ''), ('e4', 'end', ''), ('e5', 'end', '')]
    E = [('s', 'v1'), ('v1', 'v2'), ('v2', 'd0'),
         ('d0', 'm1', 'sì'), ('m1', 'dm'), ('dm', 'm2', 'no'), ('m2', 'e1'), ('dm', 'dmi', 'sì'),
         ('dmi', 'om', 'sì'), ('om', 'e2'), ('dmi', 'lm', 'no'), ('lm', 'e3'),
         ('d0', 'a1', 'no'), ('a1', 'd1'), ('d1', 'a2', 'no'), ('a2', 'd2'), ('d1', 'd2', 'sì'),
         ('d2', 'a3', 'sì'), ('a3', 'a4'), ('d2', 'a4', 'no'), ('a4', 'd3'),
         ('d3', 'o1', 'sì'), ('o1', 'e4'), ('d3', 'd4', 'no'),
         ('d4', 'a5', 'sì'), ('a5', 'l1'), ('d4', 'a6', 'no'), ('a6', 'e5')]
    return dot('UF-05', N, E)


@flow('UF-06_richiesta_rup')
def uf06():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Intervento classificato\n«non previsto dal contratto»', 'MU-Fig.8'),
         ('a1', 'user', 'Compila la richiesta: variante o\nnuovo affidamento, motivazione,\nstima dei costi, documenti'),
         ('v2', 'screen', 'Intervento «in attesa di\ndecisione del RUP»'),
         ('r1', 'screen', 'Notifica e elenco delle\nrichieste in attesa', 'MU-Fig.12'),
         ('r2', 'user', 'Esamina richiesta, documenti,\nzona e contratto del lotto'),
         ('rd', 'dec', 'Decisione\ndel RUP'),
         ('r3', 'user', 'Scrive la motivazione\n(obbligatoria)'),
         ('r4', 'user', 'Conferma la modalità\n(anche diversa da quella chiesta)'),
         ('r5', 'note', 'Procedura di affidamento\nfuori da Treento'),
         ('r6', 'user', 'Registra la variante o\nil nuovo contratto', 'MU-Fig.16'),
         ('v3', 'warn', 'Notifica del rifiuto\ncon la motivazione'),
         ('d1', 'dec', 'Come\nprocedere?'),
         ('a2', 'user', 'Annulla l\'intervento\nindicando il motivo'),
         ('v4', 'screen', 'Notifica: contratto\ndi affidamento disponibile'),
         ('a3', 'user', 'Associa il contratto\nall\'intervento'),
         ('l1', 'link', 'Preparazione e invio\ndell\'ordine → UF-03'),
         ('e1', 'end', ''), ('e2', 'end', '')]
    E = [('s', 'v1'), ('v1', 'a1'), ('a1', 'v2'), ('v2', 'r1'), ('r1', 'r2'), ('r2', 'rd'),
         ('rd', 'r3', 'respinge'), ('r3', 'v3'), ('v3', 'd1'),
         ('d1', 'a1', 'modifica e reinoltra', 'constraint=false'), ('d1', 'a2', 'annulla'), ('a2', 'e1'),
         ('rd', 'r4', 'accoglie'), ('r4', 'r5', None, 'style=dashed'), ('r5', 'r6', None, 'style=dashed'), ('r6', 'v4'),
         ('v4', 'a3'), ('a3', 'l1'), ('l1', 'e2')]
    lanes = [('DEC', '#f3f8fd', ['s', 'v1', 'a1', 'v2', 'v3', 'd1', 'a2', 'v4', 'a3', 'l1', 'e1', 'e2']),
             ('RUP', '#fbf7ec', ['r1', 'r2', 'rd', 'r3', 'r4', 'r5', 'r6'])]
    return dot('UF-06', N, E, lanes=lanes)


@flow('UF-07_zone_proposte')
def uf07():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Zone proposte del lotto sulla mappa,\ndistinte da quelle approvate', 'MU-Fig.6'),
         ('a1', 'user', 'Seleziona una o più zone proposte'),
         ('v2', 'screen', 'Perimetro, nome proposto, lotto\ne composizione della zona'),
         ('d1', 'dec', 'Va\ncorretta?'),
         ('d2', 'dec', 'Tipo di\ncorrezione'),
         ('u1', 'user', 'Sceglie zone confinanti\ne chiede l\'unione', 'MU-Fig.6'),
         ('ud', 'dec', 'Confinanti e\nnello stesso lotto?'),
         ('uw', 'warn', 'Unione non consentita:\nindicato il motivo'),
         ('u2', 'user', 'Conferma nome (della zona più\nestesa) e tipologia'),
         ('p1', 'user', 'Traccia la linea di divisione\no sposta i punti del perimetro'),
         ('pd', 'dec', 'Resta nel lotto e\nsenza sovrapposizioni?'),
         ('pw', 'warn', 'Indicata la parte fuori lotto\no sovrapposta (proposta di\nridurre la zona vicina)'),
         ('n1', 'user', 'Modifica nome, tipologia\no quartiere'),
         ('v3', 'screen', 'Effetti della modifica: elementi,\ninterventi e segnalazioni coinvolti'),
         ('a2', 'user', 'Conferma la modifica'),
         ('a3', 'user', 'Chiede l\'approvazione\ndelle zone pronte'),
         ('d3', 'dec', 'Nome, perimetro,\ntipologia e lotto\npresenti?'),
         ('w3', 'warn', 'Indicato cosa manca:\nla zona resta da completare'),
         ('v4', 'screen', 'Riepilogo con i contratti\nattivi sul lotto'),
         ('a4', 'user', 'Conferma'),
         ('o1', 'ok', 'Zona operativa: stato calcolato e\nscadenze a corpo nel calendario', 'MU-Fig.14'),
         ('e1', 'end', ''), ('e2', 'end', '')]
    E = [('s', 'v1'), ('v1', 'a1'), ('a1', 'v2'), ('v2', 'd1'),
         ('d1', 'd2', 'sì'), ('d1', 'a3', 'no'),
         ('d2', 'u1', 'unire'), ('u1', 'ud'), ('ud', 'uw', 'no'), ('uw', 'u1', None, 'constraint=false'), ('ud', 'u2', 'sì'), ('u2', 'v3'),
         ('d2', 'p1', 'ridisegnare'), ('p1', 'pd'), ('pd', 'pw', 'no'), ('pw', 'p1', None, 'constraint=false'), ('pd', 'v3', 'sì'),
         ('d2', 'n1', 'rinominare'), ('n1', 'v3'),
         ('v3', 'a2'), ('a2', 'a3'),
         ('a3', 'd3'), ('d3', 'w3', 'no'), ('w3', 'e2'), ('d3', 'v4', 'sì'), ('v4', 'a4'), ('a4', 'o1'), ('o1', 'e1')]
    return dot('UF-07', N, E)


@flow('UF-08_account')
def uf08():
    N = [('s', 'start', ''),
         ('v1', 'screen', 'Elenco degli account con ruolo e stato', 'MU-Fig.17'),
         ('d0', 'dec', 'Che cosa\nserve?'),
         ('c1', 'user', 'Inserisce nome, cognome,\nemail istituzionale e ruolo'),
         ('cd', 'dec', 'Email già usata da\nun account attivo?'),
         ('cw', 'warn', 'Account non creato:\nemail già in uso'),
         ('co', 'ok', 'Account creato: password\ntemporanea (72 ore) inviata'),
         ('b1', 'user', 'Seleziona l\'account bloccato\ne sceglie «Sblocca ora»'),
         ('bo', 'ok', 'Sbloccato prima dei 30 minuti;\naccesso tecnico registrato', 'MU-Fig.19'),
         ('p1', 'user', 'Sceglie «Reimposta password»'),
         ('po', 'ok', 'Nuova password temporanea\ninviata, la precedente non vale più'),
         ('r0', 'screen', 'Il ruolo non è modificabile:\nserve un nuovo account'),
         ('r1', 'user', 'Disattiva il vecchio account\nindicando la motivazione'),
         ('rd', 'dec', 'DEC di riferimento di\ncontratti o con\ninterventi aperti?'),
         ('rw', 'warn', 'Avviso: il RUP aggiorna i contratti,\nun altro DEC prende gli interventi'),
         ('ro', 'ok', 'Account disattivato:\nla storia delle azioni resta'),
         ('e1', 'end', ''), ('e2', 'end', ''), ('e3', 'end', '')]
    E = [('s', 'v1'), ('v1', 'd0'),
         ('d0', 'c1', 'nuovo membro'), ('c1', 'cd'), ('cd', 'cw', 'sì'), ('cw', 'c1', None, 'constraint=false'), ('cd', 'co', 'no'), ('co', 'e1'),
         ('d0', 'b1', 'account bloccato'), ('b1', 'bo'), ('bo', 'e2'),
         ('d0', 'p1', 'password\nscaduta o persa'), ('p1', 'po'), ('po', 'e3'),
         ('d0', 'r0', 'cambio di ruolo'), ('r0', 'r1'), ('r1', 'rd'), ('rd', 'rw', 'sì'), ('rw', 'ro'), ('rd', 'ro', 'no'),
         ('ro', 'c1', 'crea il nuovo account\n(anche con la stessa email)', 'constraint=false')]
    return dot('UF-08', N, E)

