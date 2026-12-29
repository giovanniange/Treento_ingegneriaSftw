"""Dati di esempio per ditte, contratti, account del personale e configurazione iniziale di Treento.

Tutti i nomi, le partite IVA e gli indirizzi email sono inventati. Le partite IVA (00000000001…) sono volutamente
non valide, così non possono coincidere con quelle di aziende reali. Gli indirizzi usano il dominio
riservato example.org (RFC 2606), quindi nessun ordine o sollecito di prova può arrivare a una persona reale.
"""
import json
import os

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'seed')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'lotti.json'), encoding='utf-8') as f:
    lotti = json.load(f)


def margine(giorni, direzione):
    """Margine entro cui il DEC può spostare una scadenza (CLAR-03): 'anticipo', 'posticipo' o 'entrambe'."""
    return dict(giorni=giorni, direzione=direzione) if giorni else None


ditte = []
nomi = ['Verdealpe Servizi S.r.l.', 'Giardini dell\'Adige Soc. Coop.', 'Ortoverde Manutenzioni S.r.l.', 'Prati e Viali S.n.c.',
        'Collina Verde S.r.l.', 'Parchi Trentini Servizi Soc. Coop.', 'Fioritura Manutenzioni S.r.l.']
for i, n in enumerate(nomi, 1):
    ditte.append(dict(codice=f'D{i:02d}', ragioneSociale=n, partitaIva=f'{i:011d}', email=f'ordini@ditta{i}.example.org',
                      telefono=f'0461 000 0{i:02d}', competenze=['manutenzione del verde'], attiva=True))
ditte.append(dict(codice='D08', ragioneSociale='Arbor Clima Potature S.r.l.', partitaIva='00000000008', email='ordini@ditta8.example.org',
                  telefono='0461 000 008', competenze=['potature specializzate', 'valutazioni di stabilità'], attiva=True))
ditte.append(dict(codice='D09', ragioneSociale='Costruzioni Verdi Trentino S.r.l.', partitaIva='00000000009', email='ordini@ditta9.example.org',
                  telefono='0461 000 009', competenze=['lavori e manutenzioni straordinarie'], attiva=True))

TUTTE = ['parco', 'giardino', 'area verde', 'area gioco', 'area cani', 'viale alberato']
CON_PRATO = ['parco', 'giardino', 'area verde', 'area gioco', 'area cani']
a_corpo = [
    dict(codice='SFALCIO', descrizione='Sfalcio dei prati', tipoLavoro='sfalcio', tipologieZona=CON_PRATO,
         frequenzaGiorni=30, finestra=dict(dal='04-01', al='10-31'), margine=None),
    dict(codice='SIEPI', descrizione='Potatura di siepi e arbusti', tipoLavoro='potatura', tipologieZona=['parco', 'giardino', 'area verde'],
         scadenze=['06-30', '10-31'], margine=None),
    dict(codice='FOGLIE', descrizione='Raccolta delle foglie', tipoLavoro='pulizia', tipologieZona=TUTTE,
         frequenzaGiorni=15, finestra=dict(dal='10-15', al='12-15'), margine=None),
    dict(codice='FONT-CHIUS', descrizione='Chiusura delle fontane', tipoLavoro='chiusura fontane', categoriaElemento='fontana',
         scadenze=['11-15'], margine=margine(15, 'anticipo'), notaMargine='in caso di gelo precoce (CLAR-03)'),
    dict(codice='FONT-APERT', descrizione='Riapertura delle fontane', tipoLavoro='apertura fontane', categoriaElemento='fontana',
         scadenze=['04-15'], margine=margine(15, 'posticipo'), notaMargine='in caso di gelo tardivo'),
    dict(codice='IRR-APERT', descrizione='Apertura degli impianti irrigui', tipoLavoro='apertura impianti irrigui', tipologieZona=['parco', 'giardino'],
         scadenze=['04-15'], margine=margine(10, 'entrambe'), notaMargine='secondo l\'andamento della stagione'),
    dict(codice='IRR-CHIUS', descrizione='Chiusura degli impianti irrigui', tipoLavoro='chiusura impianti irrigui', tipologieZona=['parco', 'giardino'],
         scadenze=['10-15'], margine=margine(10, 'entrambe'), notaMargine='secondo l\'andamento della stagione'),
    dict(codice='GIOCHI-ISP', descrizione='Ispezione visiva dei giochi', tipoLavoro='controllo giochi', categoriaElemento='gioco',
         frequenzaGiorni=30, finestra=dict(dal='01-01', al='12-31'), margine=None),
]
a_misura = [
    dict(codice='POT-ALB', descrizione='Potatura di un albero (altezza fino a 12 m)', tipoLavoro='potatura', unita='cad', prezzo=180.0),
    dict(codice='ABB-ALB', descrizione='Abbattimento di un albero con rimozione della ceppaia', tipoLavoro='abbattimento', unita='cad', prezzo=450.0),
    dict(codice='NUOVO-ALB', descrizione='Messa a dimora di un nuovo albero', tipoLavoro='sostituzione', unita='cad', prezzo=320.0),
    dict(codice='TRATT-FITO', descrizione='Trattamento fitosanitario di un albero', tipoLavoro='trattamento', unita='cad', prezzo=90.0),
    dict(codice='SOST-GIOCO', descrizione='Sostituzione di un gioco', tipoLavoro='sostituzione', unita='cad', prezzo=2500.0),
    dict(codice='RIP-GIOCO', descrizione='Riparazione di un gioco', tipoLavoro='riparazione', unita='cad', prezzo=300.0),
    dict(codice='SOST-PANCH', descrizione='Sostituzione di una panchina', tipoLavoro='sostituzione', unita='cad', prezzo=700.0),
    dict(codice='RIP-PANCH', descrizione='Riparazione di una panchina', tipoLavoro='riparazione', unita='cad', prezzo=150.0),
    dict(codice='RIP-FONT', descrizione='Riparazione di una fontana', tipoLavoro='riparazione', unita='cad', prezzo=400.0),
    dict(codice='AIUOLA', descrizione='Rifacimento di un\'aiuola', tipoLavoro='sostituzione', unita='m²', prezzo=35.0),
]
contratti = []
for i, l in enumerate(lotti, 1):
    contratti.append(dict(codice=f'C-{l["codice"]}', tipo='manutenzione del verde', ditta=f'D{i:02d}', lotti=[l['codice']],
                          dal='2025-03-01', al='2028-02-29', decRiferimento='dec1' if i <= 4 else 'dec2',
                          lavorazioniACorpo=a_corpo, lavorazioniAMisura=a_misura, varianti=[], attivo=True))
tutti = [l['codice'] for l in lotti]
contratti.append(dict(codice='C-POT', tipo='potature specializzate', ditta='D08', lotti=tutti, dal='2025-01-01', al='2027-12-31',
                      decRiferimento='dec1', lavorazioniACorpo=[], varianti=[], attivo=True, lavorazioniAMisura=[
    dict(codice='POT-TREE', descrizione='Potatura in tree climbing di un albero oltre 12 m', tipoLavoro='potatura', unita='cad', prezzo=380.0),
    dict(codice='VTA', descrizione='Valutazione di stabilità (VTA) di un albero', tipoLavoro='controllo stabilità', unita='cad', prezzo=120.0),
    dict(codice='CONSOL', descrizione='Consolidamento della chioma', tipoLavoro='trattamento', unita='cad', prezzo=600.0)]))
contratti.append(dict(codice='C-STR', tipo='lavori e manutenzioni straordinarie', ditta='D09', lotti=tutti, dal='2026-01-01', al='2027-12-31',
                      decRiferimento='dec2', lavorazioniACorpo=[], varianti=[], attivo=True, lavorazioniAMisura=[
    dict(codice='VIALETTI', descrizione='Rifacimento della pavimentazione dei vialetti', tipoLavoro='riparazione', unita='m²', prezzo=60.0),
    dict(codice='RECINZ', descrizione='Rifacimento di una recinzione', tipoLavoro='riparazione', unita='m', prezzo=85.0),
    dict(codice='PAV-GIOCHI', descrizione='Posa di pavimentazione antitrauma', tipoLavoro='sostituzione', unita='m²', prezzo=95.0)]))

utenti = [
    dict(username='admin', nome='Paolo', cognome='Gentili', email='admin@treento.example.org', ruolo='amministratore'),
    dict(username='rup', nome='Giulia', cognome='Conti', email='rup@treento.example.org', ruolo='rup'),
    dict(username='dec1', nome='Laura', cognome='Ferrari', email='dec1@treento.example.org', ruolo='dec'),
    dict(username='dec2', nome='Marco', cognome='Rinaldi', email='dec2@treento.example.org', ruolo='dec'),
]
for u in utenti:
    u.update(attivo=True, passwordDaVariabile='SEED_PASSWORD', primoAccessoCompletato=True)

configurazione = dict(
    tolleranzaConfineM=2,
    statoZone=dict(pesi=dict(ultimoIntervento=1, lavorazioniScadute=1, controlliNegativi=1, segnalazioniAperte=1, meteo=1, anomalieElementi=1),
                   soglie=dict(giallo=0.34, rosso=0.67), notaSoglie='stesso peso per tutti i fattori; soglie da calibrare durante lo sviluppo (CLAR-12)',
                   datiNonAggiornatiMesi=12),
    segnalazioni=dict(periodoAcquisizioneGiorni=2, programmazionePrevaleGiorni=7),
    notifiche=dict(preavvisoScadenzeGiorni=3, ritardoNotificaRupGiorni=15, livelli=['bassa', 'media', 'alta']),
    allegati=dict(formati=['application/pdf'], dimensioneMassimaMB=10),
    tipologieZona=[
        dict(nome='parco', frequenze=[dict(tipoLavoro='sfalcio', giorni=30, finestra=dict(dal='04-01', al='10-31'))]),
        dict(nome='giardino', frequenze=[dict(tipoLavoro='sfalcio', giorni=30, finestra=dict(dal='04-01', al='10-31'))]),
        dict(nome='area verde', frequenze=[dict(tipoLavoro='sfalcio', giorni=45, finestra=dict(dal='04-01', al='10-31'))]),
        dict(nome='area gioco', frequenze=[dict(tipoLavoro='controllo giochi', giorni=30, finestra=dict(dal='01-01', al='12-31'))]),
        dict(nome='area cani', frequenze=[dict(tipoLavoro='sfalcio', giorni=30, finestra=dict(dal='04-01', al='10-31'))]),
        dict(nome='viale alberato', frequenze=[dict(tipoLavoro='potatura', giorni=365, finestra=dict(dal='11-15', al='03-15'))]),
    ],
    # frequenze per categoria di elemento, usate dove il contratto non fissa tempistiche (RF-22, RF-24).
    # Una finestra con 'dal' successivo ad 'al' scavalca la fine dell'anno (es. 15/11 → 15/03).
    categorieElemento=[
        dict(nome='albero', frequenze=[dict(tipoLavoro='potatura', giorni=365, finestra=dict(dal='11-15', al='03-15')),
                                       dict(tipoLavoro='controllo stabilità', giorni=730, finestra=dict(dal='01-01', al='12-31'))]),
        dict(nome='fontana', frequenze=[dict(tipoLavoro='pulizia', giorni=30, finestra=dict(dal='04-15', al='11-15'))]),
        dict(nome='aiuola', frequenze=[dict(tipoLavoro='pulizia', giorni=30, finestra=dict(dal='04-01', al='10-31'))]),
        dict(nome='panchina', frequenze=[dict(tipoLavoro='riparazione', giorni=365, finestra=dict(dal='03-01', al='05-31'))]),
        dict(nome='gioco', frequenze=[dict(tipoLavoro='controllo giochi', giorni=30, finestra=dict(dal='01-01', al='12-31'))]),
    ],
    tipiLavoro=['sfalcio', 'potatura', 'abbattimento', 'sostituzione', 'riparazione', 'trattamento', 'pulizia', 'controllo giochi',
                'controllo stabilità', 'chiusura fontane', 'apertura fontane', 'apertura impianti irrigui', 'chiusura impianti irrigui'],
    modelliOrdine=[
        dict(tipoLavoro=t, campiObbligatori=['zona', 'contratto', 'voci', 'scadenza', 'descrizione'], documentiRichiesti=d)
        for t, d in [('potatura', []), ('abbattimento', ['relazione di stabilità (PDF)']), ('sostituzione', []),
                     ('riparazione', []), ('trattamento', ['scheda del prodotto fitosanitario (PDF)']), ('controllo stabilità', [])]
    ],
)
for name, data in [('ditte', ditte), ('contratti', contratti), ('utenti', utenti), ('configurazione', configurazione)]:
    with open(os.path.join(out, f'{name}.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
print(len(ditte), 'ditte', len(contratti), 'contratti', len(utenti), 'utenti')
