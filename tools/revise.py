"""Run with Python 3.10+ after exporting the complete site, before deployment.
Keep a copy of this script outside the export. Never deploy a placeholder build.
"""
import re
from pathlib import Path
from html import unescape

root = Path(__file__).resolve().parents[1]
pages = {p.parent.relative_to(root).as_posix():p for p in root.rglob('index.html')}
home = pages['.'].read_text()
if 'Quale parole' not in pages['religioni/corpo'].read_text() and 'Quali parole' not in pages['religioni/corpo'].read_text():
    raise SystemExit('Verificare il contenuto della pagina Corpo prima di procedere')
legal = re.search('<nav class="shell footer-legal".*?</nav>',home,re.S)[0]
links = {}
for slug,labels in {
    'dio-in-una-parola':'Dio in una parola|scrivere una parola su Dio',
    'immagini-di-dio':'immagini di Dio',
    'sacro-profano':'sacro e profano',
    'racconti-origine':'racconti di origine|Enuma Elish e Genesi|leggere un racconto di origine',
    'religioni-nuovissime':'creare una religione|creare una religione immaginaria',
    'riti':'riti|creare un rito|costruire un rito di passaggio',
    'preghiera':'preghiera','cibo':'cibo|cibo e religioni','corpo':'corpo',
    'abe-dividere-unire':'Abe','liberta-religiosa-pluralismo':'libertà religiosa|pluralismo',
    'fratture-generative':'fratture generative','donne-religioni':'donne e religioni',
    'legge-sacra':'legge sacra','coscienza':'coscienza|immagini della coscienza',
    'sviluppo-morale':'sviluppo morale','legge-sacra-potere':'legge e potere',
    'gesu-legge-sacra':'Gesù e la legge sacra|Beatitudini',
    'male-tentazione-perdono':'male, tentazione, perdono',
    'crisi-degli-dei-morte-destino':'morte e destino|KAOS','nuovi-sacri':'nuovi sacri',
    'ia-relazione':'IA e religione','homo-deus-datismo':'Homo Deus',
    'palantir-protezione-anticristo':'Palantir','corpo-perfetto-uglies':'Uglies',
}.items():
    path, = [k for k in pages if Path(k).name==slug]
    for label in labels.split('|'):
        links[label] = '/'+path+'/'

def years(s):
    if 'class="button year-entry"' in s:
        return s
    urls = iter(re.findall('class="path-card" href="(/i-cinque-anni/[^"]+)"',s))
    def card(m):
        url = next(urls)
        year = url.split('/')[2].split('-')[0]
        part = m[0].replace('   </div>\n   <div class="year-lists">',f'    <a class="button year-entry" href="{url}">Entra in {year}</a>\n   </div>\n   <div class="year-lists">')
        themes, materials = part.split('Materiali forti')
        if year=='terza':
            materials=materials.replace('<li>libertà religiosa</li><li>fratture generative</li><li>donne e religioni</li>','')
        if year=='quarta':
            materials=materials.replace('<li>sviluppo morale</li><li>Gesù e la Legge</li>','')
        if year=='quinta':
            themes=themes.replace('<li>Nietzsche</li><li>Camus</li><li>Halík</li>',"<li>la morte di Dio</li><li>l’assurdo</li><li>la fede e il dubbio</li>")
        def item(m):
            label=m[1]
            if label.startswith('Uglies /'):
                return '<li><a href="'+links['Uglies']+'">Uglies</a> / Pretty &amp; Perfetti</li>'
            return f'<li><a href="{links[label]}">{label}</a></li>' if label in links else m[0]
        return re.sub('<li>([^<]+)</li>',item,themes+'Materiali e spunti'+materials)
    s=re.sub('<article class="year-card year-card--rich">.*?</article>',card,s,flags=re.S)
    assert s.count('class="button year-entry"')==5
    return re.sub('<!-- [═]+ 5. CARD FINALI.*?</section>','',s,flags=re.S)

edits = {
    'Quale parole aiutano':'Quali parole aiutano',
    'un padre israeliano e di una madre palestinese':'una madre israelo-americana e di un padre palestinese-americano',
    'Torna alla pagina-soglia.':'Torna all’inizio della sezione.',
    'Otto esempi reali.':'Otto esempi tra religione, filosofia, parodia e provocazione.',
    '>Dataismo<':'>Datismo<','Camus e Halik:':'Camus e Halík:',
    'Seconda: riti e appartenenza':'Seconda: riti e corpo',
    'Terza: libertà e pluralismo':'Terza: libertà e scelta',
    ' — DIO. UNA DOMANDA<':' | DIO. UNA DOMANDA<',
    ' — DIO. UNA DOMANDA"':' | DIO. UNA DOMANDA"',
    'Non impariamo risposte. Alleniamo domande.':'Guardiamo, discutiamo, prendiamo posizione.',
    'Non chiediamo solo: che cosa credono le religioni? Chiediamo: <em>che cosa fanno ripetere?</em> Perché una religione':'Quali gesti ripeti ogni giorno? <em>Come mai proprio quelli?</em> Una religione',
    'Non chiediamo solo: che cosa è permesso o vietato? Chiediamo: <em>come nasce una scelta giusta?</em> Perché una legge':'Una regola ti dice che cosa è permesso. <em>Ma come nasce una scelta giusta?</em> Una legge',
    'Alla fine di questa soglia dovrebbe restare una consapevolezza semplice: la religione non nasce solo per spiegare. Nasce anche per abitare domande troppo grandi.':'Ci sono domande troppo grandi per una risposta sola. Le religioni offrono parole e gesti per restare davanti a quelle domande.',
    'Alla fine di questa soglia dovrebbe restare una consapevolezza semplice: la religione non è solo dottrina. È anche vita quotidiana.':'Quali gesti ti hanno formato? La religione prende forma nella vita quotidiana.',
    'Alla fine di questa soglia dovrebbe restare una consapevolezza semplice: credere non è solo ricevere. È anche scegliere. E scegliere non significa fare tutto da soli — significa capire che rapporto voglio avere con ciò che ho ricevuto.':'Che rapporto voglio avere con ciò che ho ricevuto? Anche questa scelta fa parte del credere.',
    'Che cosa taglieresti per essere accettato?':'Che cosa ti senti di dover nascondere per essere accettato?',
    'Il corpo, la cura, il taglio':'Il corpo, la cura e la paura di restare fuori',
    'Tagliare per diventare perfetti':'Quanto costa sembrare perfetti?',
    'La voce del successo spesso dice: taglia ciò che ti rende debole, lento, fragile, diverso.':'Per avere successo, ti dicono, devi nascondere ogni fragilità.',
    'Perché se taglio tutto ciò che mi rende imperfetto, forse taglio anche ciò che mi rende umano.':'Se nascondo tutto ciò che mi rende imperfetto, chi riesce ancora a conoscermi davvero?',
    'Ma il punto più interessante è questo: nelle grandi tradizioni spirituali, "tagliare" non significa diventare più belli, vincenti o perfetti.':'Che differenza c’è tra rinunciare a qualcosa per piacere agli altri e rinunciarvi per essere più liberi?',
    'Il mondo dice:</strong> taglia ciò che ti rende fragile.':'Per essere accettato</strong> potrei nascondere la mia fragilità.',
    'La sapienza spirituale spesso dice:</strong> taglia ciò che ti rende chiuso.':'In un cammino spirituale</strong> potrei lasciare andare la pretesa di bastare a me stesso.',
    "Sono due tagli molto diversi. Uno vuole produrre un corpo accettabile. L'altro vuole aprire una persona più libera.":'In quale delle due situazioni mi sentirei più libero di chiedere aiuto?',
    'Tagliare o tenere?':'Che cosa vorresti tenere?',
    'La società ti chiede di diventare più accettabile. Che cosa ti chiede di tagliare?':'Che cosa ti senti spinto a nascondere per sentirti parte del gruppo?',
    "'difetti fisici'":"'aspetti del mio corpo'","'vecchio me'":"'il mio passato'",
    "Mi viene chiesto di tagliare '+_cp.r1+', ma voglio tenere ":"Sento di dover nascondere «'+_cp.r1+'». Vorrei tenere con me «",
    "con me «'+_cp.r2;":"con me «'+_cp.r2+'»';",
}
for old in ['Questa traccia resta sul tuo dispositivo. Non viene inviata.', 'La parola resta sul tuo dispositivo. Non viene inviata.']:
    edits[old]='Il sito non invia né salva questa risposta. Se vuoi conservarla, copiala prima di uscire.'
for old,new in [('Piaget','Jean Piaget, psicologo'),('Kohlberg','Lawrence Kohlberg, psicologo'),('Gilligan','Carol Gilligan, psicologa'),('Bandura','Albert Bandura, psicologo'),('Rulla e la libertà interiore','Luigi M. Rulla, gesuita e psichiatra')]:
    edits['>'+old+'</h3>']='>'+new+'</h3>'

edits.update({
    "Se non condividi un'esperienza":"Se non condividi un’esperienza",
    "sono d'accordo'":"sono d’accordo'",
    'che domanda educativa apre':'quale domanda fa nascere',
    'La domanda educativa non è':'La domanda non è',
    'Nessun dato inviato, nessun salvataggio.':'Il sito non invia né salva le tue risposte. Se vuoi conservarle, copiale prima di uscire.',
    'Gigio è un assistente automatico: le sue risposte sono generate da un’intelligenza artificiale.':'Gigio è una guida basata sull’intelligenza artificiale. Evita di scrivere dati personali in chat. Se qualcosa ti preoccupa, parlane con una persona adulta di cui ti fidi.',
})
scenes = {
    'prima':('Tornando da un viaggio raccogli un sasso. Anni dopo lo riconosceresti tra mille. Un amico ti chiede perché lo tieni ancora. Che cosa gli racconti?', 'sacro e profano'),
    'seconda':('A cena qualcuno spezza il pane e ne passa un pezzo a tutti. Una sera manca una persona e il gesto si interrompe. Di che cosa vi accorgete?', 'riti'),
    'terza':('La tua classe visita un luogo di culto. Una compagna vorrebbe partecipare alla preghiera, un altro preferisce restare in silenzio. Come fareste spazio a entrambi?', 'libertà religiosa'),
    'quarta':('Nella chat di classe gira una foto che umilia un compagno. L’ha mandata il tuo migliore amico. Ti scrive in privato «Non dire che sono stato io». Che cosa gli rispondi?', 'coscienza'),
    'quinta':('Una piattaforma ha indovinato le ultime dieci canzoni che volevi ascoltare. Ora ti propone anche il corso di laurea più adatto a te. Che cosa vorresti sapere prima di darle credito?', 'Homo Deus'),
}

for key,path in pages.items():
    s=path.read_text()
    if "footer-legal" not in s:
        s=s.replace('</footer>',legal+'</footer>')
    if key.startswith('i-cinque-anni/') and 'class="shell scene"' not in s:
        scene, label = scenes[Path(key).name.split('-')[0]]
        block = f'<aside class="shell scene"><p class="eyebrow">Immagina</p><p>{scene}</p><a class="text-link" href="{links[label]}">Esplora «{label}»</a></aside>'
        s=s.replace('</section>', '</section>'+block,1)
    if key=='i-cinque-anni':
        s=years(s)
    if key.startswith('religioni/'):
        s=s.replace('class="hero"','class="hero lesson-intro"',1)
    if key=='dio-coscienza-liberta/coscienza':
        s=re.sub('(<div class="co-lista-voci"[^>]*>).*?</div>',r'\1La coscienza può essere una voce, un allarme, una luce. O una domanda che non ti lascia in pace.</div>',s,flags=re.S)
        s=re.sub('<div class="co-img-card"([^>]*)> (.*?) <h3[^>]*>([^<]*)</h3> (.*?) </div>',r'<details class="co-img-card"\1><summary>\2 \3</summary>\4</details>',s)
        assert s.count('<details class="co-img-card"')==10
    s=re.sub('<p class="eyebrow" data-astro-cid-[a-z0-9]+></p>','',s)
    for old,new in edits.items():
        s=s.replace(old,new)
    if key=='privacy' and 'id="spotify"' not in s:
        s=s.replace('Questo sito non utilizza cookie di profilazione e non utilizza strumenti pubblicitari.','Il curatore non utilizza strumenti pubblicitari o cookie propri di profilazione. I servizi esterni sono descritti qui sotto.')
        s=s.replace('<h2 id="gigio">','<h2 id="spotify">Podcast su Spotify</h2><p>La pagina iniziale carica il lettore solo quando scegli «Carica il lettore Spotify». Da quel momento il tuo browser si collega a Spotify, che può ricevere dati tecnici e utilizzare cookie. Puoi continuare a usare il sito anche senza attivare il lettore. Consulta le informative di Spotify sulla <a href="https://www.spotify.com/it/legal/privacy-policy/">privacy</a> e sui <a href="https://www.spotify.com/it/legal/cookies-policy/">cookie</a>.</p><h2 id="gigio">')
    if key=='.' and '<iframe ' in s:
        frame=re.search('<iframe .*?</iframe>',s)[0]
        url=re.search('src="([^"]+)"',frame)[1]
        s=s.replace(frame,'''<div class="podcast-player"><p>Attivando il lettore ti colleghi a Spotify, che può usare cookie. <a href="/privacy/#spotify">Scopri di più</a></p>
<button type="button" class="button" id="load-podcast" data-src="'''+url+'''">Carica il lettore Spotify</button>
<a class="text-link" href="'''+url.replace('/embed/','/')+'''">Apri su Spotify</a></div>
<script>
document.getElementById('load-podcast').addEventListener('click', function () {
  const player = document.createElement('iframe');
  player.title = 'MI INSEGNI — podcast su Spotify';
  player.src = this.dataset.src;
  player.width = '100%';
  player.height = '352';
  player.allow = 'autoplay; encrypted-media; fullscreen; picture-in-picture';
  this.parentNode.replaceChildren(player);
  player.focus();
});
</script>''')
    if Path(key).name in ['corpo','corpo-perfetto-uglies','crisi-degli-dei-morte-destino','preghiera','male-tentazione-perdono'] and 'class="shell care-note"' not in s:
        s=s.replace('</main>','<aside class="shell care-note">Puoi lasciare una domanda senza risposta. Se qualcosa ti pesa, parlane con una persona adulta di cui ti fidi.</aside></main>')
    if 'href="/lettura.css"' not in s:
        s=s.replace('</head>','<link rel="stylesheet" href="/lettura.css"></head>')
    path.write_text(s)
for js in (root/'_astro').glob('QuestionDeck.*.js'):
    s=js.read_text().replace('href:"/filosofia"','href:"/la-domanda/credere-non-credere-cercare/"').replace('a.dataset.showAiPopup="true"','a.dataset.showAiPopup=String(window.matchMedia("(min-width: 901px) and (hover: hover)").matches)')
    js.write_text(s)
