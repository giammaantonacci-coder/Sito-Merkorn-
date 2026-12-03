"""Merkorn, contenuti delle pagine.

Genera index, servizi, metodo, chi-siamo, contattaci, privacy, cookie, 404 e sitemap.xml:
    python3 src/build.py
Lo stile è in assets/sito.css, i blocchi animati in assets/goo.js, menu e modulo in assets/sito.js.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from partials import ROOT, EMAIL, MARK, page, contact_form  # noqa: E402
from legal import PRIVACY_DOC, COOKIE_DOC  # noqa: E402

# ---------------------------------------------------------------- contenuti condivisi

SERVICES = [
    ("Analisi dei processi",
     "Prima di scrivere codice seguiamo il lavoro in azienda e troviamo dove si ferma. Ti consegniamo la mappa dei processi, con i punti critici e da dove conviene partire.",
     ["Mappa del processo", "Punti critici", "Priorità di intervento"]),
    ("Software su misura",
     "I programmi pronti ti chiedono di cambiare il tuo modo di lavorare, e le differenze le colmano le persone, a mano. Noi costruiamo il software sui tuoi processi: gestionali, portali e piattaforme collegati ai programmi che usi già.",
     ["Gestionali", "Portali", "Piattaforme web", "Integrazioni"]),
    ("UX/UI Design",
     "Un software scomodo viene aggirato con fogli Excel e appunti. Disegniamo le schermate prima del codice e le mettiamo alla prova con il tuo team, quando cambiarle costa ancora poco.",
     ["Prototipi cliccabili", "Test con il tuo team"]),
    ("MVP",
     "Hai un'idea ma non vuoi investire tutto prima di sapere se funziona. Costruiamo la parte essenziale in poche settimane e la mettiamo in mano ai primi utenti: se regge, si continua.",
     ["Prototipo funzionante", "Primi utenti", "Prossimi passi"]),
]
# short versions for the home, each with its own moving pattern
HOME_SERVICES = [
    ("Analisi dei processi", "Troviamo dove si ferma il lavoro e cosa conviene sistemare prima.", "rings"),
    ("Software su misura", "Costruito sui tuoi processi, non preso da un catalogo.", "mosaic"),
    ("UX/UI Design", "Schermate provate con chi le userà, prima di scrivere il codice.", "diag"),
    ("MVP", "La parte essenziale della tua idea, pronta in poche settimane.", "drops"),
]
# specialisations: name, text, tags that scroll
SPECS = [
    ("Industria", "Seguiamo ogni lotto dalla materia prima al prodotto finito e mostriamo come rendono le macchine, mentre lavorano.",
     ["Software MES", "Tracciabilità industriale", "Software performance", "Portale IoT", "OEE"]),
    ("Digitalizzazione d'impresa", "Troviamo i punti in cui il lavoro passa ancora da carta, telefonate e fogli Excel, e li sostituiamo con strumenti digitali.",
     ["Software magazzino", "Business suite", "Ticketing", "Automazione processi"]),
    ("Start up", "Trasformiamo un'idea in un prototipo funzionante in poche settimane, da provare con i primi utenti prima di investire tutto.",
     ["MVP", "Mockup", "App mobile", "GTM software", "SaaS"]),
]

def specs():
    out = ""
    for i, (name, text, tags) in enumerate(SPECS, 1):
        items = "".join(f"<li>{t}</li>" for t in tags)
        out += f'<article class="spec"><div class="spec-h"><span class="n">0{i}</span><h3>{name}</h3><div><p>{text}</p><ul>{items}</ul></div></div></article>'
    return f'<div class="specs">{out}</div>'

# the method: title, text, pattern shown by the sticky grid, result
PHASES = [
    ("Capiamo come lavori", "Seguiamo il lavoro dove succede, dal magazzino all'ufficio, e troviamo dove si perde tempo.", "mosaic", "La mappa dei processi e da dove partire"),
    ("Partiamo da basi solide", "Anagrafiche, utenti e documenti non vanno reinventati. Partiamo da moduli collaudati e investiamo dove la tua azienda è diversa dalle altre.", "drops", "La base del software, con i tuoi dati dentro"),
    ("Costruiamo le parti su misura", "Le funzioni che fanno la differenza arrivano una alla volta. Le provi mentre il progetto va avanti, non tutte insieme alla fine.", "wave", "Un pezzo funzionante a ogni rilascio"),
    ("Rendiamo i dati leggibili", "Un dato che non si legge non serve. Le schermate mettono davanti agli occhi quello che richiede attenzione.", "logo", "Decisioni prese su numeri aggiornati"),
]

FAQ_HOME = [
    ("Cosa fa Merkorn?",
     "Merkorn è una software house di Mottola, in provincia di Taranto, che progetta e sviluppa software su misura per PMI e start up: gestionali, portali, piattaforme web e MVP. Lo stesso team segue analisi dei processi, design delle schermate, sviluppo e assistenza."),
    ("Cos'è un software su misura?",
     "È un programma progettato sui processi e sugli obiettivi di una sola azienda: un gestionale, un portale per clienti e fornitori, una piattaforma web. Segue il tuo modo di lavorare invece di imporne uno."),
    ("Cosa cambia con un software su misura?",
     "Le operazioni ripetitive si fanno in meno passaggi, i dati stanno in un unico posto e le decisioni si prendono su numeri aggiornati."),
    ("Quando conviene rispetto a un programma pronto?",
     "Quando accanto al programma torna fuori il foglio Excel, o quando nessun prodotto sul mercato fa quello che ti serve. Se ti basta un programma pronto, te lo diciamo."),
    ("Quanto costa un software su misura?",
     "Dipende da quante aree deve seguire. Dopo l'analisi ricevi un preventivo diviso per fasi: sai cosa paghi e cosa ricevi, prima di iniziare."),
    ("Quanto tempo serve per sviluppare un software su misura?",
     "Rilasciamo un pezzo alla volta, quindi le prime parti le usi già durante il progetto. La durata complessiva la fissiamo dopo l'analisi, nero su bianco."),
    ("Il software si collega ai programmi che usiamo già?",
     "Sì: contabilità, fatturazione elettronica, e-commerce, CRM. Ogni dato si scrive una volta sola."),
    ("Cos'è un MVP?",
     "MVP sta per minimum viable product: la versione più semplice di un prodotto che si può già mettere in mano ai primi utenti. Serve a capire se un'idea funziona prima di investire nello sviluppo completo; di solito si costruisce in poche settimane."),
    ("Lavorate solo in Puglia?",
     "Siamo a Mottola, in provincia di Taranto, e lavoriamo soprattutto in Puglia. Per il resto d'Italia il primo incontro si fa online."),
]
FAQ_SERVIZI = [
    ("Cos'è l'analisi dei processi aziendali?", "È lo studio di come lavora un'azienda, passaggio per passaggio, per capire dove si perde tempo o si sbaglia. Il risultato è una mappa del processo con i punti critici e le priorità di intervento, utile anche se poi non si sviluppa nessun software."),
    ("Cos'è un software MES?", "MES sta per manufacturing execution system: è il software che collega la pianificazione alla produzione in reparto. Segue ordini di lavoro, avanzamento, materiali, tempi e qualità mentre la produzione è in corso."),
    ("Cos'è l'OEE?", "OEE sta per overall equipment effectiveness ed è l'indicatore che misura quanto rende un impianto. Si calcola moltiplicando disponibilità, prestazioni e qualità: il 100% vuol dire produrre solo pezzi buoni, alla massima velocità, senza fermi."),
    ("Cosa vuol dire tracciabilità industriale?", "Vuol dire poter ricostruire la storia di ogni lotto: materie prime usate, lavorazioni, macchine, operatori e cliente a cui è stato consegnato. Serve per la qualità, per i richiami e per molte certificazioni."),
    ("Si può partire da un solo reparto?", "Sì. Si parte da dove si perde più tempo e il resto si aggiunge dopo."),
    ("Potete importare i dati da Excel o dal vecchio programma?", "Sì. Importiamo anagrafiche, articoli e storici, dopo averli ripuliti da doppioni ed errori."),
    ("Cosa succede dopo il rilascio?", "Il software lo segue lo stesso team che l'ha costruito, con assistenza e aggiornamenti."),
]
FAQ_METODO = [
    ("Quanto costa un software su misura?", "Dipende da quante aree deve seguire. Dopo l'analisi ricevi un preventivo diviso per fasi: sai cosa paghi e cosa ricevi, prima di iniziare."),
    ("Quanto tempo serve?", "Rilasciamo un pezzo alla volta, quindi le prime parti le usi già durante il progetto. La durata complessiva la fissiamo dopo l'analisi, nero su bianco."),
    ("Quando conviene rispetto a un programma pronto?", "Quando accanto al programma torna fuori il foglio Excel. Se ti basta un programma pronto, te lo diciamo."),
]


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


SERVICES_LD = [{"@type": "Service", "name": t, "serviceType": t, "description": d, "provider": {"@id": "https://merkorn.com/#org"},
                "areaServed": ["Taranto", "Bari", "Brindisi", "Lecce", "Matera", "Puglia", "Italia"]} for t, d, _ in SERVICES]

# ---------------------------------------------------------------- pezzi di pagina


def grid(pattern, cols, rows, cls="g", cursor=True, extra=""):
    """A block grid animated by assets/goo.js."""
    c = ' data-cursor="1"' if cursor else ""
    return f'<div class="{cls}" data-goo="{pattern}" data-cols="{cols}" data-rows="{rows}"{c}{extra} aria-hidden="true"></div>'


def caption(*items):
    left = "<span>•</span>".join(f"<span>{x}</span>" for x in items[:-1])
    return f'  <div class="caption caps" aria-hidden="true">{left}<i></i><span>{items[-1]}</span></div>'


def sh(n, h, level="h2"):
    return f'<div class="sh"><span class="caps">{n}</span><{level}>{h}</{level}></div>'


def phero(h1, p, pattern, cols=10, rows=4):
    return f"""  <section class="phero">
    <div><h1>{h1}</h1><p>{p}</p></div>
    {grid(pattern, cols, rows)}
  </section>"""


def end(title, dark=False):
    return f"""  <section class="end{' band-dark' if dark else ''}">
    <div><h2>{title}<span>.</span></h2><p style="margin-top:24px;color:var(--muted);max-width:36ch">Ci vediamo in azienda, guardiamo insieme come lavorate e ti mostriamo cosa può cambiare.</p><div style="margin-top:26px"><a class="btn" href="contattaci.html">Prenota un appuntamento</a></div></div>
    {grid("drops", 9, 4)}
  </section>"""


def faq(items):
    return '<div class="faq">' + "".join(
        f"<details><summary><span>Domanda {i:02d}</span><h3>{q}</h3></summary><p>{a}</p></details>"
        for i, (q, a) in enumerate(items, 1)) + "</div>"


def method(with_results):
    steps = ""
    for i, (t, d, pat, res) in enumerate(PHASES, 1):
        r = f'<p style="margin-top:18px;color:var(--ink)"><span style="color:var(--accent)">Risultato</span> · {res}</p>' if with_results else ""
        steps += f'<div data-pat="{pat}" data-n="0{i}"><b>Fase 0{i}</b><h3>{t}</h3><p>{d}</p>{r}</div>'
    return f"""<div class="split">
      <div class="sticky"><div class="g" id="stickyGoo" aria-hidden="true"></div><div class="caption caps" aria-hidden="true"><span>Fase</span><span id="patLabel">01</span><i></i><span>Merkorn</span></div></div>
      <div class="steps">{steps}</div>
    </div>"""


# the method grid follows the phase in view, and keeps moving while the page scrolls
METHOD_JS = """<script>
(() => {
  const box = document.getElementById('stickyGoo'); if (!box || !window.Goo) return;
  const g = Goo(box, { cols: 7, rows: 7, pattern: 'mosaic', cursor: true, scroll: true });
  const steps = [...document.querySelectorAll('[data-pat]')], label = document.getElementById('patLabel');
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { g.setPattern(e.target.dataset.pat); steps.forEach(s => s.classList.toggle('on', s === e.target)); if (label) label.textContent = e.target.dataset.n; } }), { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach(s => io.observe(s));
})();
</script>"""

# ---------------------------------------------------------------- case study

# each case: page, name, sector line, hero, client text, facts, problems, process, screens, devices text, teaser, logo
CASES = [
    dict(
        page="case-study-kuelle.html", name="Kuelle Sports Center", slug="kuelle", sector="Centro sportivo · Mottola (TA)",
        hero=("Kuelle Sports Center: <span>campi, partite e saldi</span> in un unico gestionale",
              "Un centro sportivo polifunzionale a Mottola, con due campi da padel coperti, beach volley, tennis e soccer e un campo da calcio a 5/6."),
        teaser="Prenotazioni, partite da completare, saldi dei giocatori e turni in un'unica schermata.",
        client_title="Un centro sportivo che cresce ogni stagione.",
        client=("Kuelle è un centro sportivo polifunzionale a Mottola, in provincia di Taranto.",
                "Ogni giorno passano decine di giocatori tra padel, beach e calcio, con lezioni, tornei e una scuola calcio."),
        facts=[("2", "campi da padel coperti"), ("1", "campo beach per volley, tennis e soccer"), ("1", "campo da calcio a 5/6")],
        problems_title="Cinque cose che rubavano tempo ogni giorno.",
        problems=[
            ("L'andamento dei campi non si vedeva", "Quanto erano pieni i campi, quali fasce restavano vuote e quanto rendeva ogni attività si scopriva solo a fine mese, mettendo insieme appunti diversi."),
            ("Prenotazioni sparse", "Le richieste arrivavano per telefono, in chat e di persona. Tenere un calendario unico per padel, beach e calcio voleva dire ricontrollare tutto più volte al giorno."),
            ("Partite da chiudere, un giocatore alla volta", "Quando a una partita mancava qualcuno, la reception cercava i giocatori uno per uno, senza sapere chi aveva il livello giusto ed era libero."),
            ("Saldi e crediti difficili da seguire", "Conti aperti, quote parziali delle squadre e crediti ricaricati erano su supporti diversi: capire chi doveva saldare, e da quando, richiedeva tempo."),
            ("Turni dei dipendenti", "Reception, maestri, bar e manutenzione: chi era in turno e chi registrava gli incassi non era scritto in un posto solo."),
        ],
        steps=[
            ("Capiamo come lavori", "Siamo stati al centro una giornata intera: dalla reception al bar, abbiamo seguito come nasce una prenotazione, come si chiude una partita e come si incassa."),
            ("Partiamo da basi solide", "Anagrafica dei giocatori, campi, listini e cassa sono partiti dai nostri moduli già collaudati, con i dati del centro importati e ripuliti."),
            ("Costruiamo le parti su misura", "Calendario dei campi, partite da completare con l'invito su WhatsApp e credito dei giocatori sono stati costruiti attorno al modo di lavorare di Kuelle."),
            ("Rendiamo i dati leggibili", "Tre schermate, pensate per chi sta in reception: quello che richiede attenzione si vede subito, in verde e giallo come i colori del centro."),
        ],
        screens=[
            ("Andamento campi", "Tutti i campi della giornata, in un colpo d'occhio",
             "Una riga per campo, dalle 9 alle 23. In verde le partite confermate, in giallo quelle a cui mancano giocatori, in rosso le fasce serali ancora libere. Sotto, l'occupazione media di ogni campo e l'incasso diviso per attività.",
             ["Occupazione e incasso di oggi in alto", "Partite incomplete evidenziate", "Fasce libere da proporre"], (1, 2)),
            ("Partite da chiudere", "Il giocatore giusto, con un messaggio",
             "Per ogni partita incompleta il gestionale propone chi invitare: livello compatibile, libero in quell'orario, abituato a giocare in quella fascia. Il messaggio WhatsApp è già pronto e chi risponde per primo entra in partita.",
             ["Giocatori suggeriti per livello e disponibilità", "Invito su WhatsApp in un tocco", "Risposte e conferme registrate"], (3,)),
            ("Giocatori, saldi e dipendenti", "Chi deve saldare, chi ha credito, chi è in turno",
             "La tabella dei saldi mette in cima chi deve pagare da più tempo, con il sollecito pronto. Le ricariche di credito pagano le partite in automatico e ogni movimento registra chi l'ha fatto. A fianco, i turni del giorno.",
             ["Conti aperti ordinati per anzianità", "Credito ricaricato e scalato a ogni partita", "Turni e movimenti di cassa per dipendente"], (4, 5)),
        ],
        devices=("Dalla reception al telefono, lo stesso gestionale.",
                 "In reception si lavora sul computer; a bordo campo o al bar, chi è in turno controlla i campi, chiude una partita e vede chi deve saldare direttamente dal telefono."),
        note="Nelle schermate nomi, cifre e orari sono dimostrativi: i dati reali dei giocatori restano riservati.",
        pattern="mosaic",
    ),
    dict(
        page="case-study-mongelli.html", name="Autoscuola Centrale Mongelli", slug="mongelli", sector="Autoscuola · Mottola (TA)",
        hero=("Autoscuola Centrale Mongelli: <span>lezioni, esami e allievi</span> sotto controllo",
              "Un'autoscuola a Mottola, in via Boito, che prepara allievi per le patenti AM, A2, B, C e CQC, con lezioni di teoria in aula e guide con due istruttori."),
        teaser="Calendario delle guide, gruppi d'esame da quattro e andamento degli allievi in un'unica schermata.",
        client_title="Una nuova autoscuola, organizzata fin dal primo giorno.",
        client=("L'Autoscuola Centrale Mongelli ha aperto a Mottola, in provincia di Taranto.",
                "Due istruttori seguono le guide di auto, moto e mezzi pesanti, mentre in aula si preparano gli allievi all'esame di teoria."),
        facts=[("5", "tipi di patente, da AM a CQC"), ("2", "istruttori per guide e aula"), ("4", "allievi per ogni gruppo d'esame")],
        problems_title="Quattro cose da tenere sempre in ordine.",
        problems=[
            ("Guide e aula su calendari diversi", "Guide con due istruttori, lezioni di teoria e veicoli da condividere: ogni spostamento andava ricontrollato a mano, e le disdette dell'ultimo momento si perdevano."),
            ("Allievi pronti per l'esame, ma quali?", "Capire chi aveva fatto tutte le guide obbligatorie e chi superava i quiz di prova voleva dire scorrere ogni scheda, una per una."),
            ("Gruppi d'esame da comporre", "Gli esami si fanno in gruppi da quattro, per tipo di patente: riempire ogni sessione, senza lasciare posti vuoti, era un incastro da rifare ogni volta."),
            ("Andamento e scadenze poco visibili", "Quanti iscritti, quanti esami superati e quanti da rifare, e quali fogli rosa stavano per scadere, si sapeva solo mettendo insieme dati sparsi."),
        ],
        steps=[
            ("Capiamo come lavori", "Abbiamo seguito una settimana tipo: dalla segreteria che iscrive un allievo all'istruttore che chiude una guida, fino alla prenotazione dell'esame."),
            ("Partiamo da basi solide", "Anagrafica degli allievi, patenti, veicoli e pagamenti sono partiti dai nostri moduli già collaudati."),
            ("Costruiamo le parti su misura", "Calendario di guide e aula, controllo delle guide obbligatorie e composizione dei gruppi d'esame da quattro sono costruiti sulle regole dell'autoscuola."),
            ("Rendiamo i dati leggibili", "Tre schermate per segreteria e istruttori, nei colori del marchio: nero per Cosimo, rosso per Carmen, rosso per quello che richiede attenzione."),
        ],
        screens=[
            ("Panoramica", "Iscritti, esami superati e da rifare",
             "In alto gli iscritti attivi, gli esami sostenuti, quelli superati e quelli da rifare. Il grafico mostra mese per mese superati e da rifare, a fianco l'esito di teoria e pratica, sotto gli iscritti per patente e le scadenze da controllare.",
             ["Esami superati e da rifare, mese per mese", "Iscritti per tipo di patente", "Fogli rosa e documenti in scadenza"], (4,)),
            ("Calendario lezioni", "Guide e aula nella stessa settimana",
             "Le guide sono colorate per istruttore, le lezioni di teoria e gli esami sono in evidenza. Sotto il calendario le note della settimana, a fianco le ore di ogni istruttore, le lezioni di oggi e le guide disdette da recuperare.",
             ["Un colore per ogni istruttore", "Note della settimana sotto il calendario", "Guide disdette da riprogrammare"], (1,)),
            ("Esami", "Gruppi da quattro, già composti",
             "Gli allievi pronti sono divisi in gruppi da quattro per sessione e per patente. Per la pratica si vedono le guide obbligatorie fatte, per la teoria gli errori al quiz di prova. I posti liberi propongono chi è quasi pronto.",
             ["Guide obbligatorie e quiz di prova per allievo", "Posti liberi con gli allievi da proporre", "Elenco di chi deve rifare l'esame"], (2, 3)),
        ],
        devices=("Dalla segreteria all'auto, lo stesso gestionale.",
                 "In segreteria si lavora sul computer; l'istruttore, dal telefono, vede le guide del giorno, il prossimo esame con il suo gruppo e avvisa gli allievi con un tocco."),
        note="Nelle schermate i nomi degli allievi e le cifre sono dimostrativi: i dati reali restano riservati.",
        pattern="drops",
    ),
]


def case_screens(c):
    out = ""
    for i, (cap, title, text, points, solves) in enumerate(c["screens"], 1):
        pts = "".join(f"<li>{p}</li>" for p in points)
        sv = " e ".join(f"0{n}" for n in solves)
        out += f"""<article class="case-screen">
      <div class="txt"><span class="caps">Schermata 0{i} · {cap}</span><h3>{title}</h3><p>{text}</p><ul>{pts}</ul><span class="solves">Risolve {"il problema" if len(solves) == 1 else "i problemi"} {sv}</span></div>
      <figure class="frame"><img src="assets/case/{c['slug']}-{i}.webp" alt="Gestionale di {c['name']}, schermata {cap.lower()}" width="1800" loading="lazy"></figure>
    </article>"""
    return out


def case_page(c, other):
    n = len(c["problems"])
    return f"""{phero(c['hero'][0], c['hero'][1], c['pattern'])}
{caption('Case study', c['name'], 'Mottola (TA)', 'Gestionale su misura')}
  <div class="back"><a class="u" href="case-study.html">← Tutti i case study</a></div>
  <section class="sec">
    {sh('01 / Il cliente', c['client_title'])}
    <div class="case-client">
      <img src="assets/case/{c['slug']}-logo.png" alt="Logo di {c['name']}" width="160" height="160">
      <div><p class="big">{c['client'][0]} <span>{c['client'][1]}</span></p>
        <ul class="facts">{''.join(f'<li><b>{a}</b>{b}</li>' for a, b in c['facts'])}</ul></div>
    </div>
  </section>
  <section class="sec">
    {sh('02 / I problemi', c['problems_title'])}
    <div class="list">{''.join(f'<div class="item"><span class="n">0{i}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(c['problems'], 1))}</div>
  </section>
  <div class="strip" data-goo="wave" data-cols="28" data-rows="1" data-cursor="1" aria-hidden="true"></div>
  <section class="sec" style="padding-top:clamp(60px,8vw,100px)">
    {sh('03 / Il processo', 'Le quattro fasi del nostro metodo, applicate al progetto.')}
    <div class="cols" style="--c:4">{''.join(f'<div><span class="caps">Fase 0{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(c['steps'], 1))}</div>
  </section>
  <section class="sec">
    {sh('04 / La soluzione', 'Tre schermate, costruite sui problemi da risolvere.')}
    <div class="case-screens">{case_screens(c)}</div>
    <div class="case-devices">
      <div class="txt"><span class="caps">Su ogni dispositivo</span><h3>{c['devices'][0]}</h3><p>Le schermate si adattano a computer, tablet e telefono. {c['devices'][1]}</p></div>
      <div class="devices">
        <figure class="frame desk"><img src="assets/case/{c['slug']}-1.webp" alt="Gestionale di {c['name']} da computer" width="1800" loading="lazy"></figure>
        <figure class="phone"><img src="assets/case/{c['slug']}-mobile.webp" alt="Gestionale di {c['name']} da telefono" width="780" loading="lazy"></figure>
      </div>
    </div>
    <p class="case-note">{c['note']}</p>
  </section>
  <section class="sec">
    {sh('Altro case study', other['name'])}
    {case_teaser(other)}
  </section>
{end('Il prossimo è il tuo')}"""


def case_teaser(c, n=None):
    num = f'<span class="caps">Case study {n:02d} · {c["sector"]}</span>' if n else f'<span class="caps">{c["sector"]}</span>'
    return f"""<a class="case-teaser" href="{c['page']}">
      <figure class="frame"><img src="assets/case/{c['slug']}-1.webp" alt="Gestionale di {c['name']}" width="1800" loading="lazy"></figure>
      <div>{num}<h3>{c['name']}</h3><p>{c['teaser']}</p><ul class="mini-probs">{''.join(f'<li>{t}</li>' for t, _ in c['problems'])}</ul><span class="u">Leggi il case study</span></div>
    </a>"""


CASE_HERO = phero('Case study: <span>come lavoriamo</span>, progetto dopo progetto', "Le promesse le fanno tutti. Qui ti mostriamo due gestionali veri: i problemi da cui siamo partiti, come abbiamo lavorato e le schermate che li hanno risolti.", 'logo', 5, 3)
CASE_HUB = f"""{CASE_HERO}
{caption('Case study', 'Progetti reali', 'Mottola (TA)', 'Software su misura')}
  <section class="sec">
    {sh('01 / Il nostro approccio', 'Stesso metodo, soluzioni diverse.')}
    <div class="who"><span></span><p class="big">Un centro sportivo e un'autoscuola hanno poco in comune. <span>Eppure il lavoro parte sempre dallo stesso punto: vedere come si lavora ogni giorno, capire dove si perde tempo e costruire solo quello che serve.</span></p></div>
    <div class="cols" style="--c:4">
      <div><span class="caps">Fase 01</span><h3>Capiamo come lavori</h3><p>Passiamo del tempo con chi usa il gestionale: reception, segreteria, istruttori.</p></div>
      <div><span class="caps">Fase 02</span><h3>Partiamo da basi solide</h3><p>Anagrafiche, listini, cassa e calendari partono dai nostri moduli collaudati.</p></div>
      <div><span class="caps">Fase 03</span><h3>Costruiamo su misura</h3><p>Le parti che fanno la differenza seguono le regole di quel lavoro: partite da completare, gruppi d'esame.</p></div>
      <div><span class="caps">Fase 04</span><h3>Rendiamo i dati leggibili</h3><p>Poche schermate, nei colori del cliente, che mostrano subito cosa richiede attenzione.</p></div>
    </div>
  </section>
  <section class="sec">
    {sh('02 / I progetti', 'Due aziende di Mottola, due gestionali su misura.')}
    <div class="case-list">{''.join(case_teaser(c, i) for i, c in enumerate(CASES, 1))}</div>
  </section>
{end('Il prossimo è il tuo')}"""

CASE_PAGES = [case_page(CASES[0], CASES[1]), case_page(CASES[1], CASES[0])]


# ---------------------------------------------------------------- ux design

UX_IMPACT = [
    ("Meno errori", "Campi chiari e controlli al momento giusto: il dato entra corretto la prima volta, invece di essere corretto dopo."),
    ("Operativi prima", "Una schermata che si capisce da sola riduce la formazione. Chi arriva in azienda impara facendo, non leggendo un manuale."),
    ("Più tempo per il lavoro vero", "Meno passaggi per le operazioni di tutti i giorni. Ogni clic risparmiato si ripete decine di volte al giorno, per ogni persona."),
    ("Lo usano davvero tutti", "Un software scomodo viene aggirato con fogli Excel e appunti. Uno comodo viene usato da tutti, ed è l'unico modo per avere dati completi."),
]
UX_COST = [
    ("Doppio lavoro", "Lo stesso dato scritto nel programma, poi in un foglio Excel, poi in un messaggio. Ogni copia è un'occasione per sbagliare."),
    ("Telefonate all'assistenza", "Se non è chiaro dove cliccare, qualcuno deve chiedere. Il tempo perso è doppio: di chi chiede e di chi risponde."),
    ("Resistenza al cambiamento", "Quando il nuovo programma è più difficile del vecchio metodo, le persone tornano al vecchio metodo. E l'investimento resta fermo."),
    ("Decisioni su dati incompleti", "Se l'inserimento è faticoso, i dati arrivano in ritardo o non arrivano. I numeri sulla schermata non raccontano più l'azienda."),
]
UX_STEPS = [
    ("Osserviamo sul posto", "Passiamo del tempo con chi userà il software: in ufficio, in magazzino, alla reception. Guardiamo cosa fa davvero, non solo cosa dovrebbe fare."),
    ("Disegniamo i flussi", "Mettiamo in fila le operazioni di ogni giorno e togliamo i passaggi inutili, prima ancora di pensare alle schermate."),
    ("Proviamo un prototipo", "Prima di scrivere il codice, le schermate si possono cliccare. Le provi con il tuo team e cambiarle costa pochi minuti, non settimane."),
    ("Miglioriamo con l'uso", "Dopo il rilascio raccogliamo dubbi e richieste di chi lavora ogni giorno con il software, e lo rendiamo più semplice a ogni versione."),
]
FAQ_UX = [
    ("Cos'è la UX?", "UX sta per user experience, l'esperienza di chi usa un prodotto. Nel software vuol dire progettare schermate e passaggi perché siano facili, veloci e senza errori per chi li usa ogni giorno."),
    ("Che differenza c'è tra UX e UI?", "La UX decide cosa c'è in una schermata e in che ordine si fanno le cose. La UI ne cura l'aspetto: colori, caratteri, icone. Servono entrambe, ma si parte sempre dalla UX."),
    ("La progettazione UX fa aumentare i costi?", "È una parte del progetto, non un extra. Cambiare un prototipo costa molto meno che riscrivere un programma già sviluppato, e un software che si usa bene si ripaga con il tempo risparmiato."),
    ("Serve anche per un software interno?", "Soprattutto lì. Un programma di lavoro si usa ogni giorno, per ore: anche un piccolo attrito, ripetuto per mesi, diventa un costo grande."),
]

def ux_compare():
    return f"""<div class="ux-compare">
      <div><div class="g" data-goo="mosaic" data-cols="7" data-rows="4" data-cursor="1" data-speed="1.6" aria-hidden="true"></div><span class="caps">Senza progettazione</span><h3>Tutto c'è, ma niente si trova.</h3><p>Funzioni sparse, passaggi in più, informazioni importanti nascoste tra quelle che non servono.</p></div>
      <div><div class="g" data-goo="breathe" data-cols="7" data-rows="4" data-cursor="1" data-accent="3,1" aria-hidden="true"></div><span class="caps">Con la UX</span><h3>Ogni cosa al suo posto.</h3><p>Quello che serve è davanti agli occhi, nell'ordine in cui lavori. Il resto non disturba.</p></div>
    </div>"""

def numbered(items):
    return '<div class="list">' + "".join(f'<div class="item"><span class="n">{i:02d}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (t, d) in enumerate(items, 1)) + "</div>"

UX = f"""{phero('UX design: il software <span>che si capisce da solo</span>', "Un software può avere tutte le funzioni del mondo. Se è difficile da usare, nessuno le userà. Per questo progettiamo l'esperienza prima del codice.", 'wave')}
{caption('UX design', 'Prototipi', 'Test con chi lo usa', 'Merkorn')}
  <section class="sec">
    {sh('01 / Perché conta', 'Un software vale quanto è facile da usare.')}
    <div class="who"><span></span><div><p class="big">La UX non è una questione estetica. <span>Decide quanto tempo perdono le persone, quanti errori fanno e se il software verrà usato davvero.</span></p></div></div>
    {ux_compare()}
  </section>
  <section class="sec">
    {sh("02 / L'impatto", 'Cosa cambia quando un software è progettato bene.')}
    {numbered(UX_IMPACT)}
  </section>
  <section class="sec">
    {sh('03 / Il costo nascosto', 'Cosa succede quando la UX manca.')}
    {numbered(UX_COST)}
  </section>
  <div class="strip" data-goo="diag" data-cols="28" data-rows="1" data-cursor="1" aria-hidden="true"></div>
  <section class="sec" style="padding-top:clamp(60px,8vw,100px)">
    {sh('04 / Come lavoriamo', 'Si disegna con chi lo userà, si prova prima di costruire.')}
    <div class="cols" style="--c:4">{''.join(f'<div><span class="caps">Passo 0{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(UX_STEPS, 1))}</div>
  </section>
  <section class="sec">
    {sh('05 / Nei nostri progetti', 'La UX, vista dentro due progetti veri.')}
    <div class="list">
      <div class="item"><span class="n">01</span><div><h3>Kuelle Sports Center</h3><p>Chi sta in reception doveva chiudere le partite incomplete cercando i giocatori uno a uno. Oggi il gestionale propone chi invitare e il messaggio WhatsApp parte con un tocco. <a class="u" href="case-study-kuelle.html">Leggi il case study</a></p></div></div>
      <div class="item"><span class="n">02</span><div><h3>Autoscuola Centrale Mongelli</h3><p>Comporre i gruppi d'esame voleva dire incrociare calendari e liste. Oggi gli allievi pronti sono già raggruppati da quattro, per patente. <a class="u" href="case-study-mongelli.html">Leggi il case study</a></p></div></div>
    </div>
  </section>
  <section class="sec">
    {sh('06 / Domande', 'UX design, le domande più comuni.')}
    {faq(FAQ_UX)}
  </section>
{end('Progettiamolo insieme')}"""


RING_PATTERNS = ["wave", "rings", "diag", "breathe"]

def ring(with_results=False):
    steps = "".join(f'<div class="ring-step{" on" if i == 0 else ""}" data-i="{i}"><b>Fase 0{i + 1}</b><h3>{t}</h3><p>{d}</p>'
                    + (f'<p class="res"><span>Risultato</span> · {res}</p>' if with_results else "") + '</div>'
                    for i, (t, d, _, res) in enumerate(PHASES))
    return f"""<div class="ring" id="ring">
      <div class="ring-stick">
        <div class="g" id="ringGoo" aria-hidden="true"></div>
        <div class="ring-text"><div class="ring-count caps" aria-hidden="true"><span id="ringN">01</span> / 04</div><div class="ring-steps">{steps}</div></div>
      </div>
    </div>"""

# the violet block walks clockwise around the edge: top centre, right, bottom, left
RING_JS = """<script>
(() => {
  const box = document.getElementById('ringGoo'), wrap = document.getElementById('ring');
  if (!box || !window.Goo) return;
  const mobile = () => innerWidth <= 860;
  const border = cols => mobile() ? 1 : Math.max(2, Math.round(cols * .22));
  let path = [], pos = 0, target = 0, dir = 1, raf = 0, phase = -1, g = null;
  const ring = { stops: [0, 0, 0, 0] };
  const build = ({ cols, rows }) => {
    path = [];
    for (let c = 0; c < cols; c++) path.push([c, 0]);
    for (let r = 1; r < rows; r++) path.push([cols - 1, r]);
    for (let c = cols - 2; c >= 0; c--) path.push([c, rows - 1]);
    for (let r = rows - 2; r > 0; r--) path.push([0, r]);
    const mc = Math.floor((cols - 1) / 2), mr = Math.floor((rows - 1) / 2);
    ring.stops = [[mc, 0], [cols - 1, mr], [mc, rows - 1], [0, mr]].map(([c, r]) => path.findIndex(p => p[0] === c && p[1] === r));
  };
  // pos is a fractional index along the edge: the violet block slides between cells
  const show = () => {
    if (!g || !path.length) return;
    const n = path.length, i = Math.floor(pos), f = pos - i, a = path[((i % n) + n) % n], b = path[(((i + 1) % n) + n) % n];
    g.setAccentXY(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f);
  };
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let lastT = 0;
  const tick = now => {
    const n = path.length, dt = lastT ? Math.min(now - lastT, 50) / 1000 : 0; lastT = now;
    let left = ((target - pos) * dir % n + n) % n;          // distance still to travel, in the chosen direction
    const speed = Math.max(6, left * 4);                      // cells per second: quick start, gentle arrival
    const step = Math.min(left, speed * dt);
    pos = (((pos + dir * step) % n) + n) % n; left -= step;
    show();
    if (left > .002) raf = requestAnimationFrame(tick); else { pos = target; show(); raf = 0; lastT = 0; }
  };
  const go = d => { dir = d; if (reduce) { pos = target; return show(); } if (!raf) raf = requestAnimationFrame(tick); };
  g = Goo(box, { cols: mobile() ? 5 : 9, rows: mobile() ? 12 : 9, pattern: 'wave', cursor: true, scroll: true, movingAccent: true, oddCols: true, fps: 60,
    hole: (c, r, gr) => { const b = border(gr.cols); return c >= b && c <= gr.cols - 1 - b && r >= 2 && r <= gr.rows - 3; },
    onSize: gr => { build(gr); pos = target = ring.stops[Math.max(phase, 0)]; show(); } });
  build(g.grid); pos = target = ring.stops[0]; show();
  const steps = [...wrap.querySelectorAll('.ring-step')], n = document.getElementById('ringN');
  const pats = PATS;
  const update = () => {
    const r = wrap.getBoundingClientRect(), span = r.height - innerHeight;
    const p = span > 0 ? Math.min(Math.max(-r.top / span, 0), .999) : 0;
    const next = Math.floor(p * steps.length);
    if (next === phase) return;
    const dir = next > phase ? 1 : -1;
    phase = next;
    steps.forEach((s, i) => s.classList.toggle('on', i === phase));
    if (n) n.textContent = '0' + (phase + 1);
    g.setPattern(pats[phase]);
    target = ring.stops[phase]; go(dir);
  };
  addEventListener('scroll', update, { passive: true }); addEventListener('resize', update); update();
})();
</script>""".replace("PATS", str(RING_PATTERNS))

# ---------------------------------------------------------------- home

HOME_FOUR = "".join(f'<div>{grid(p, 3, 3, cls="ico", extra=" data-speed=.8")}<h3>{t}</h3><p>{d}</p></div>' for t, d, p in HOME_SERVICES)

HOME = f"""  <section class="hero">
    <div>
      <h1>Dati chiari.<br>Decisioni <span>migliori.</span></h1>
      <p>Merkorn è una software house in Puglia. Invece di chiederti di adattarti a un programma, guardiamo come lavori e costruiamo il software attorno a te.</p>
      <div class="acts"><a class="btn" href="contattaci.html">Prenota un appuntamento</a><a class="u" href="metodo.html">Come lavoriamo</a></div>
    </div>
    <div class="panel" id="heroGoo" aria-hidden="true"></div>
  </section>
{caption('Merkorn', 'Mottola', 'Puglia', 'Software su misura')}
  <section class="sec">
    {sh('01 / Servizi', 'Ogni servizio risolve un problema preciso.')}
    <div class="four">{HOME_FOUR}</div>
    <div style="margin-top:30px"><a class="u" href="servizi.html">Tutti i servizi</a></div>
  </section>
  <section class="sec">
    {sh('02 / Specializzazioni', 'Dove portiamo più esperienza.')}
    {specs()}
  </section>
  <section class="sec band-dark">
    {sh('03 / UX design', 'Un software vale quanto è facile da usare.')}
    <div class="who"><span></span><div><p class="big">Un software scomodo non lo usa nessuno. <span>Per questo disegniamo ogni schermata con chi la userà ogni giorno, e la proviamo prima di scrivere il codice.</span></p></div></div>
    {ux_compare()}
    <div style="margin-top:30px"><a class="u" href="ux-design.html">Perché la UX conta</a></div>
  </section>
  <div class="strip" data-goo="wave" data-cols="28" data-rows="1" data-cursor="1" aria-hidden="true"></div>
  <section class="sec" style="padding-top:clamp(60px,8vw,100px)">
    {sh('04 / Metodo', 'Quattro fasi, un disegno che cambia.')}
    {ring()}
  </section>
  <section class="sec">
    {sh('05 / Chi siamo', 'Da Mottola, per le PMI.')}
    <div class="who"><span></span><div><p class="big">Merkorn è una software house di Mottola, in provincia di Taranto. <span>Progettiamo e sviluppiamo software su misura per PMI e start up, con lo stesso team dal primo incontro all'assistenza.</span></p>
      <div style="margin-top:30px"><a class="u" href="chi-siamo.html">Conosci il team</a></div></div></div>
  </section>
  <section class="sec">
    {sh('06 / Domande', 'Software su misura, le domande più comuni.')}
    {faq(FAQ_HOME)}
  </section>
{end('Parliamo', dark=True)}"""
HOME_JS = "<script>Goo(document.getElementById('heroGoo'), { cols: 5, rows: 6, pattern: 'cycle', cursor: true, accent: [[3, 4]] });</script>\n" + RING_JS

# ---------------------------------------------------------------- servizi

# programs placed around the logo: inner ring first (the core ones are highlighted), then outer ring
INTEGRATIONS_INNER = ["Fatturazione elettronica", "Contabilità", "Fatture in Cloud", "TeamSystem", "Zucchetti", "WhatsApp Business", "Excel", "Google Workspace"]
INTEGRATIONS_OUTER = ["Microsoft 365", "Teams", "Slack", "Notion", "Shopify", "WooCommerce", "Stripe", "HubSpot", "Zapier"]
CORE = {"Fatturazione elettronica", "Contabilità"}


def orbit():
    import math
    pills = []
    for names, rx, ry, shift in ((INTEGRATIONS_INNER, 27, 31, 0), (INTEGRATIONS_OUTER, 45, 45, .5)):
        n = len(names)
        for i, name in enumerate(names):
            a = math.radians(-90 + (i + shift) * 360 / n)
            x, y = 50 + rx * math.cos(a), 50 + ry * math.sin(a)
            cls = "pill core" if name in CORE else "pill"
            pills.append(f'<li class="{cls}" style="left:{x:.1f}%;top:{y:.1f}%">{name}</li>')
    return f"""<div class="orbit">
      <span class="ring r1" aria-hidden="true"></span><span class="ring r2" aria-hidden="true"></span>
      {grid('logo', 5, 3, cls='hub')}
      <ul aria-label="Programmi che colleghiamo al software">{''.join(pills)}</ul>
    </div>"""


ORBIT = orbit()

SERV_PATTERNS = ["rings", "checker", "diag", "drops"]
SERV_PROBLEMS = [
    ("Il programma non segue il tuo lavoro", "Un software pronto impone i suoi passaggi. Le differenze le coprono le persone, a mano, ogni giorno."),
    ("Excel accanto al programma", "Quello che il programma non sa fare finisce in un file Excel. Dopo un anno i numeri veri stanno lì, non nel software."),
    ("Programmi che non si parlano", "Ordini, fatture e magazzino su sistemi diversi: lo stesso dato si ricopia più volte, e ogni copia può sbagliare."),
    ("Nessuno lo usa volentieri", "Schermate confuse e troppi passaggi: appena possono, le persone tornano al vecchio metodo. <a class=\"u\" href=\"ux-design.html\">Perché la UX conta</a>"),
    ("Dopo il rilascio, nessuno", "Il fornitore consegna e sparisce. Errori aperti, richieste senza risposta, un software che invecchia."),
]
SERV_ROWS = "".join(
    f'<div class="row"><span class="n">0{i}</span><h3>{t}</h3><div><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in tags)}</ul></div>{grid(p, 3, 3)}</div>'
    for i, ((t, d, tags), p) in enumerate(zip(SERVICES, SERV_PATTERNS), 1))
SERVIZI = f"""{phero('Software su misura: <span>prima guardiamo come lavori</span>', "Quattro servizi, ognuno nato da un problema preciso. Puoi sceglierne uno o metterli insieme, con lo stesso team dall'inizio alla fine.", 'checker')}
{caption('Servizi', 'Quattro servizi', 'Tre specializzazioni', 'Un solo team')}
  <section class="sec">
    {sh('01 / I problemi', 'Dove si blocca il software pronto.')}
    <p class="lead-stat">Secondo l'Istat, nel 2025 solo il <b>37,3%</b> delle PMI italiane ha un livello alto di digitalizzazione (<a class="u" href="https://www.istat.it/comunicato-stampa/imprese-e-ict-anno-2025/" target="_blank" rel="noopener">Imprese e ICT, dicembre 2025</a>). Spesso il motivo non è la mancanza di programmi, ma programmi che non seguono il lavoro.</p>
    {numbered(SERV_PROBLEMS)}
  </section>
  <section class="sec">
    {sh('02 / Cosa facciamo', 'Un servizio per ogni problema, sempre le stesse persone.')}
    <div class="rows" style="border-top:0">{SERV_ROWS}</div>
  </section>
  <section class="sec">
    {sh('03 / Specializzazioni', 'Dove portiamo più esperienza.')}
    {specs()}
  </section>
  <section class="sec">
    {sh('04 / Integrazioni', 'Ci colleghiamo ai programmi che usi già.')}
    {ORBIT}
    <p style="color:var(--muted);max-width:56ch;margin-top:24px">Contabilità, fatturazione elettronica, messaggi, documenti e vendite online parlano con il software. Ogni dato si scrive una volta sola.</p>
  </section>
  <section class="sec">
    {sh('05 / Domande', 'Domande sui nostri servizi.')}
    {faq(FAQ_SERVIZI)}
  </section>
{end('Iniziamo')}"""

# ---------------------------------------------------------------- metodo

METODO = f"""{phero('Come sviluppiamo un software <span>su misura</span>', 'Niente salti nel buio. Quattro fasi, e alla fine di ognuna hai in mano qualcosa di concreto da verificare.', 'drops')}
{caption('Metodo', 'Quattro fasi', 'Un risultato per fase')}
  <section class="sec">
    {sh('01 / Le fasi', "Dall'analisi alle schermate.")}
    {ring(True)}
  </section>
  <div class="strip" data-goo="diag" data-cols="28" data-rows="1" data-cursor="1" aria-hidden="true"></div>
  <section class="sec" style="padding-top:clamp(60px,8vw,100px)">
    {sh('02 / Principi', 'Quattro regole per ogni schermata.')}
    <div class="four">
      <div>{grid('logo', 5, 3, cls='ico')}<h3>I numeri che contano, in primo piano</h3><p>Apri la schermata e sai subito come sta andando, senza cercare.</p></div>
      <div>{grid('checker', 3, 3, cls='ico')}<h3>Tutto in un unico posto</h3><p>Ordini, magazzino e fatture si parlano. Ogni dato si scrive una volta sola.</p></div>
      <div>{grid('rings', 3, 3, cls='ico')}<h3>Chiaro al primo sguardo</h3><p>Quello che richiede attenzione si nota prima di tutto il resto.</p></div>
      <div>{grid('breathe', 3, 3, cls='ico')}<h3>Solo quello che ti serve</h3><p>Ogni funzione deve guadagnarsi il suo posto. Il resto toglie spazio.</p></div>
    </div>
    <div style="margin-top:30px"><a class="u" href="ux-design.html">Perché la UX conta</a></div>
  </section>
  <section class="sec">
    {sh('03 / Domande', 'Tempi e costi, senza sorprese.')}
    {faq(FAQ_METODO)}
  </section>
{end('Cominciamo')}"""

# ---------------------------------------------------------------- chi siamo

# partner studios: name, field, description, services, website
PARTNERS = [
    ("GA Studio", "Product design",
     "GA Studio è lo studio di product design di Gianmarco Antonacci. Progetta app, siti web e brand identity, e usa l'intelligenza artificiale per creare foto, video e semplificare i processi. Un solo referente dalla prima call alla consegna, con aggiornamenti ogni settimana.",
     ["App", "Siti web", "Brand identity", "Contenuti con l'AI"],
     "https://gianmarcoantonaccidesigner.it"),
]
PARTNER_ROWS = "".join(
    f'<article class="partner"><div><span class="caps">Studio partner · {field}</span><h3>{name}</h3></div>'
    f'<div><p>{desc}</p><ul>{"".join(f"<li>{t}</li>" for t in tags)}</ul>'
    f'<a class="u" href="{url}" target="_blank" rel="noopener">Visita il sito di {name}</a></div>{grid("rings", 3, 3)}</article>'
    for name, field, desc, tags, url in PARTNERS)

CHI = f"""{phero('Una software house che <span>prima viene a vedere</span>', 'Siamo a Mottola, in provincia di Taranto. Un buon software si costruisce guardando il lavoro vero, non una lista di requisiti. Per questo, prima di proporre qualcosa, veniamo a vedere.', 'logo', 5, 3)}
{caption('Chi siamo', 'Mottola', 'Taranto', 'Puglia')}
  <section class="sec">
    {sh('01 / Missione', 'Il digitale, comprensibile e utile.')}
    <div class="who"><span></span><p class="big">Troppi software vengono comprati e poi abbandonati. <span>Noi vogliamo il contrario: software che le persone delle PMI pugliesi usano volentieri, perché sono stati disegnati con loro e provati sul posto.</span></p></div>
    <ul class="facts"><li><b>2026</b>anno di fondazione, a Mottola (TA)</li><li><b>4</b>ruoli in un solo team: commerciale, project management, design, sviluppo</li><li><b>1</b>team che segue il progetto dall'analisi all'assistenza</li></ul>
  </section>
  <section class="sec">
    {sh('02 / Il team', 'Le persone che seguono il tuo progetto.')}
    <div class="team">
      <div>{grid('breathe', 3, 3)}<h3>Sales manager</h3><p>Il tuo primo contatto. Viene in azienda, ascolta e ti porta una proposta con tempi e costi scritti.</p></div>
      <div>{grid('rings', 3, 3)}<h3>Project manager e data analyst</h3><p>Traduce le tue esigenze in requisiti chiari e ti tiene aggiornato su ogni passo del progetto.</p></div>
      <div>{grid('diag', 3, 3)}<h3>Product designer</h3><p>Disegna le schermate e le prova con chi le userà, prima che si scriva il codice.</p></div>
      <div>{grid('mosaic', 3, 3)}<h3>Developer</h3><p>Scrive il software, lo collega ai programmi che usi già e lo segue anche dopo il rilascio.</p></div>
    </div>
  </section>
  <section class="sec">
    {sh('03 / Come costruiamo', 'Fondamenta riusabili, superficie su misura.')}
    <div class="layers">
      <div><b>Livello 03</b><div><strong>Le tue schermate</strong><span>Disegnate su come lavori.</span></div>{grid('logo', 5, 3)}</div>
      <div><b>Livello 02</b><div><strong>Componenti su misura</strong><span>Le funzioni specifiche della tua azienda.</span></div>{grid('wave', 8, 2)}</div>
      <div><b>Livello 01</b><div><strong>Moduli collaudati</strong><span>La base solida da cui partire.</span></div>{grid('checker', 8, 2)}</div>
    </div>
  </section>
  <section class="sec">
    {sh('04 / Impegni', 'Tre promesse, nero su bianco.')}
    <div class="three">
      <div><h3>Esempi veri, non teorie</h3><p>Ogni proposta parte da situazioni già viste in altre aziende, con soluzioni che hanno già funzionato.</p></div>
      <div><h3>Tempi e costi scritti prima</h3><p>Durata e costo di ogni fase li concordiamo prima di iniziare. Niente sorprese a metà strada.</p></div>
      <div><h3>Lo stesso team, anche dopo</h3><p>Chi scrive il software lo segue nel tempo. Non sparisce dopo la consegna.</p></div>
    </div>
  </section>
  <section class="sec">
    {sh('05 / Partner', 'Lavoriamo con studi di cui ci fidiamo.')}
    <div class="partners">{PARTNER_ROWS}</div>
  </section>
{end('Conosciamoci')}"""

# ---------------------------------------------------------------- contattaci

CONTATTI = f"""{phero('Parliamo della <span>tua azienda</span>', 'Raccontaci cosa ti fa perdere tempo. Ti risponde una persona del team, e il primo incontro è senza impegno.', 'mosaic')}
{caption('Contatti', 'Mottola', 'Puglia', 'Rispondiamo personalmente')}
  <section class="sec" style="padding-top:clamp(50px,6vw,80px)">
    <div class="contact-block">
      <div class="info">
        <div><small>Email</small><output id="mail-addr">{EMAIL}</output><button class="copy" type="button" data-copy="mail-addr" style="margin-top:12px">Copia indirizzo</button></div>
        <div><small>Sede</small><a href="https://maps.app.goo.gl/npZnGgNFNNix1mri9" target="_blank" rel="noopener">Via Carlo Alberto della Chiesa 12<br>74017 Mottola (TA)</a></div>
        <div><small>Dove lavoriamo</small><b>Soprattutto in Puglia. Per il resto d'Italia il primo incontro si fa online.</b></div>
      </div>
      {contact_form()}
    </div>
  </section>
  <div class="strip" data-goo="wave" data-cols="28" data-rows="1" data-cursor="1" aria-hidden="true" style="margin:clamp(80px,10vw,130px) 0 40px"></div>"""

# ---------------------------------------------------------------- legali e 404


def legal(h1, p, doc, n):
    return f"""{phero(h1, p, 'checker', 8, 3)}
{caption(n, 'Merkorn S.r.l.s.', 'Mottola (TA)')}
  <section class="sec" style="padding-top:clamp(40px,5vw,70px)">
    <div class="doc">{doc}</div>
  </section>"""


PRIVACY = legal('Informativa sul trattamento dei <span>dati personali</span>',
                'Come trattiamo i dati di chi visita il sito e di chi ci scrive, ai sensi degli articoli 13 e 14 del Regolamento UE 2016/679 (GDPR).',
                PRIVACY_DOC, 'Privacy policy')
COOKIE = legal('Come usiamo i <span>cookie</span>',
               'Quali cookie usa il sito merkorn.com, a cosa servono e come potete cambiare le vostre scelte.',
               COOKIE_DOC, 'Cookie policy')

E404 = f"""  <section class="e404">
    <div>
      <div class="num">404<span>.</span></div>
      <h1>Questa pagina si è spostata.</h1>
      <p>L'indirizzo che hai aperto non esiste più, ma il resto è al suo posto.</p>
      <div class="acts"><a class="btn" href="index.html">Torna alla home</a><a class="u" href="contattaci.html">Contattaci</a></div>
    </div>
    <div class="g" id="lostGoo" aria-hidden="true"></div>
  </section>"""
E404_JS = "<script>Goo(document.getElementById('lostGoo'), { cols: 6, rows: 6, pattern: 'cycle', cursor: true });</script>"

# ---------------------------------------------------------------- pagine

# path, <title>, meta description, body, scripts, structured data
PAGES = [
    ("index.html", "Software su misura per PMI e start up | Merkorn",
     "Merkorn è una software house in Puglia che progetta e sviluppa software su misura: gestionali, portali, piattaforme web e MVP, partendo da come lavori.",
     HOME, HOME_JS, [faq_ld(FAQ_HOME)]),
    ("ux-design.html", "UX/UI design per software su misura | Merkorn",
     "Perché la UX conta in un software: meno errori, formazione più breve, più tempo per il lavoro vero. Come la progettiamo con chi lo userà.",
     UX, "", [faq_ld(FAQ_UX)]),
    ("metodo.html", "Come sviluppiamo un software su misura | Merkorn",
     "Il metodo Merkorn per sviluppare software su misura: analisi dei processi, moduli collaudati, componenti su misura e interfacce semplici da usare.",
     METODO, RING_JS, [faq_ld(FAQ_METODO)]),
    ("servizi.html", "Software su misura, UX/UI design e MVP | Merkorn",
     "Analisi dei processi, software su misura, UX/UI design e MVP. Specializzazioni in industria, digitalizzazione d'impresa e start up.",
     SERVIZI, "", SERVICES_LD + [faq_ld(FAQ_SERVIZI)]),
    ("chi-siamo.html", "Software house a Taranto e in Puglia per PMI | Merkorn",
     "Merkorn è una software house di Mottola (Taranto): sales manager, project manager, product designer e developer che sviluppano software su misura per PMI.",
     CHI, "", []),
    ("case-study.html", "Case study: software su misura realizzati | Merkorn",
     "I progetti di Merkorn: il gestionale di Kuelle Sports Center e quello dell'Autoscuola Centrale Mongelli, dai problemi di partenza alle schermate.",
     CASE_HUB, "", []),
    ("case-study-kuelle.html", "Case study: gestionale per centro sportivo | Merkorn",
     "Come Merkorn ha costruito il gestionale di Kuelle Sports Center a Mottola: andamento dei campi, partite da completare con WhatsApp, saldi dei giocatori e turni.",
     CASE_PAGES[0], "", []),
    ("case-study-mongelli.html", "Case study: gestionale per autoscuola | Merkorn",
     "Come Merkorn ha costruito il gestionale dell'Autoscuola Centrale Mongelli a Mottola: calendario delle guide, gruppi d'esame da quattro e andamento degli allievi.",
     CASE_PAGES[1], "", []),
    ("contattaci.html", "Preventivo software su misura | Merkorn",
     "Contatta Merkorn per un appuntamento o un preventivo per un software su misura. Primo incontro in azienda o online, senza impegno.",
     CONTATTI, "", []),
    ("404.html", "Pagina non trovata | Merkorn",
     "La pagina cercata si è spostata. Torna alla home di Merkorn.",
     E404, E404_JS, []),
    ("privacy.html", "Privacy policy | Merkorn",
     "Privacy policy di Merkorn: come trattiamo i dati di chi visita il sito e di chi ci contatta, ai sensi del GDPR.",
     PRIVACY, "", []),
    ("cookie.html", "Cookie policy | Merkorn",
     "Quali cookie usa il sito di Merkorn, a cosa servono e come modificare le scelte sul consenso.",
     COOKIE, "", []),
]

if __name__ == "__main__":
    from datetime import date
    for path, title, desc, body, scripts, ld in PAGES:
        html = page(path, title, desc, body, scripts, ld)
        if path == "404.html":
            # served at any missing address: absolute base for links and assets, kept out of search results
            html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1)
            html = html.replace('content="index, follow, max-image-preview:large, max-snippet:-1"', 'content="noindex, follow"')
            html = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n', "", html)
            html = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", html, flags=re.S)
        (ROOT / path).write_text(html, encoding="utf-8")
        print("scritto", path)
    today = date.today().isoformat()
    urls = "".join(
        f"<url><loc>https://merkorn.com/{'' if p == 'index.html' else p}</loc><lastmod>{today}</lastmod>"
        f"<priority>{'1.0' if p == 'index.html' else '0.3' if p in ('privacy.html', 'cookie.html') else '0.8'}</priority></url>"
        for p, *_ in PAGES if p != "404.html")
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    print("scritto sitemap.xml")
