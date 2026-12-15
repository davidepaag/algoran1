import re
v1=open('/tmp/wl/site/index.html').read()
css=v1[v1.index('<style>')+7:v1.index('</style>')]
css+='''
/* v2: apertura da locandina */
.hero{position:relative;height:100vh;height:100svh;min-height:600px;overflow:hidden;background:#000;z-index:1}
.hero picture,.hero picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero picture img{object-position:70% 30%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.7) 0,rgba(0,0,0,.15) 38%,rgba(0,0,0,.25) 60%,rgba(0,0,0,.92) 100%)}
.hero .in{position:absolute;z-index:2;left:max(18px,5vw);right:max(18px,5vw);bottom:calc(env(safe-area-inset-bottom,0px) + 34px);display:flex;flex-direction:column;gap:16px;align-items:flex-start}
.hero h1{font-size:clamp(44px,6.2vw,104px);line-height:.98;max-width:13ch;margin:0}
.hero .sub{margin:0;font-size:clamp(17px,1.5vw,21px);color:#e6e0d8;max-width:46ch;text-shadow:0 2px 14px rgba(0,0,0,.6)}
.meta{display:flex;flex-wrap:wrap;gap:6px 14px;font-weight:600;font-size:15px;color:#fff}
.meta span+span::before{content:"";display:inline-block;width:5px;height:5px;border-radius:50%;background:var(--red);margin-right:14px;vertical-align:middle}
@media(max-width:899px){
 .hero{height:auto;min-height:0}
 .hero picture{position:relative;display:block;height:72svh}
 .hero::after{height:72svh;bottom:auto;background:linear-gradient(180deg,rgba(0,0,0,.35) 0,transparent 25%,transparent 55%,#070707 100%)}
 .hero picture img{object-position:50% 35%}
 .hero .in{position:relative;left:auto;right:auto;bottom:auto;margin-top:-90px;padding:0 max(18px,5vw) 40px}
 .nav .btn{display:none}
}
@media(min-width:900px){
 .hero::after{background:linear-gradient(90deg,rgba(0,0,0,.92) 0,rgba(0,0,0,.6) 34%,transparent 62%),linear-gradient(0deg,#070707 0,transparent 22%)}
 .hero .in{left:max(6vw,calc((100vw - 1320px)/2));right:auto;width:min(52vw,760px);top:50%;bottom:auto;transform:translateY(-50%)}
 .hero picture img{object-position:center}
}
.card small{display:block;margin-top:22px;font:500 clamp(17px,1.6vw,22px)/1.45 Inter,sans-serif;color:#d6d0c8;text-transform:none;max-width:36ch;margin-inline:auto}
.card{text-align:center}
.row4{grid-auto-columns:minmax(240px,1fr)}
.proof{list-style:none;margin:34px 0 0;padding:0;display:grid;gap:0;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));border-top:1px solid var(--line)}
.proof li{padding:22px 20px 22px 0;border-bottom:1px solid var(--line);display:flex;gap:16px;align-items:baseline;font-size:clamp(18px,1.6vw,21px);font-weight:600}
.proof li::before{content:"";flex:none;width:10px;height:10px;background:var(--red);border-radius:2px;transform:translateY(-2px)}
.close{margin:28px 0 0;font-size:clamp(18px,1.6vw,21px);color:#d9d3cb;max-width:56ch}
.incl{list-style:none;padding:0;margin:26px 0 30px;display:grid;gap:12px}
.incl li{display:flex;gap:12px;align-items:baseline;color:#e2dcd4}
.incl li::before{content:"✓";color:var(--red);font-weight:700;flex:none}
.offer2{display:grid;gap:clamp(32px,5vw,72px);grid-template-columns:minmax(0,1fr)}
@media(min-width:960px){.offer2{grid-template-columns:minmax(0,6fr) minmax(0,5fr);align-items:start}}
.nav{position:fixed;z-index:45;inset:0 0 auto;display:flex;align-items:center;justify-content:space-between;padding:22px max(18px,5vw) 12px;transition:background .3s}
.nav.on{background:rgba(7,7,7,.88);backdrop-filter:blur(10px)}
.logo{font:400 26px/1 Anton,Impact,sans-serif;letter-spacing:.08em;text-decoration:none}
.logo b{color:var(--red);font-weight:400}
.nav .btn{min-height:44px;font-size:17px;padding:0 20px}
#bar{z-index:46}
.cmp{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));margin-top:36px}
.cmp div{border:1px solid #2a2523;border-radius:16px;padding:24px 22px;background:#0d0c0c}
.cmp h3{font-size:clamp(24px,2.1vw,30px);margin:0 0 10px;line-height:1.05;text-transform:uppercase}
.cmp div:not(.us) h3{text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:3px;color:#8f8882}
.cmp p{margin:0;color:#cfc8bf}
.cmp .us{background:var(--red);border-color:var(--red)}
.cmp .us p{color:#fff}
.box{background:#100e0e;border:1px solid #2a2523;border-radius:20px;padding:clamp(22px,3vw,36px)}
'''
css=css.replace('.st[data-p=t] .tx{top:calc(13svh + 10px)}','.st[data-p=t] .tx{top:calc(12svh + 30px)}')

STORY0=[
 dict(card="Le regole <em>sono cambiate</em>",small="Fino a ieri, per un sito, un'app o un video ti serviva qualcuno che lo facesse al posto tuo. Oggi l'intelligenza artificiale li mette nelle mani di chiunque sappia usarla."),
 dict(i='w15',p='t',t=[('p',"Da qui in avanti ci sono due tipi di persone."),('s',"Chi continua a comprare un pezzo alla volta, e chi impara a costruire da solo quello che gli serve."),('r',"Tu da che parte stai?")],alt="Wairen in mezzo a un capannone: a sinistra una coda di persone che compra scatole tutte uguali, a destra un banco dove si costruisce"),
]
STORY1=[
 dict(i='w03',p='t',t=[('p',"Ce l'hai anche tu, una lista così."),('s',"Il sito da rifare, l'app per le prenotazioni, i video che vedi fare agli altri e che ti dici che un giorno farai anche tu.")],alt="Wairen tiene una lista scritta a mano lunghissima che si srotola lungo un corridoio"),
 dict(i='w04',p='b',t=[('p',"Ogni anno qualcuno ti vende un pezzo: il corso, il programma del momento, il preventivo dell'agenzia."),('r',"E la lista resta uguale")],alt="Wairen seduto in poltrona mentre centinaia di scontrini gli piovono addosso"),
 dict(card="Non è colpa tua. <em>È il sistema dei pezzi.</em>",small="Chi ti vende un pezzo alla volta guadagna proprio quando torni a ricomprarne un altro."),
 dict(i='w05',p='t',t=[('p',"Gli strumenti per costruire quasi tutto esistono già, e sono alla portata di chiunque."),('s',"Quello che nessuno ti insegna è come si ragiona con l'IA e come si collegano gli strumenti tra loro, fino al lavoro finito.")],alt="Wairen in un capannone buio tra computer e telecamere scollegati, con due cavi rossi in mano"),
]
STORY2=[
 dict(i='w10',p='b',t=[('big',"Questa pagina è la prova"),('p',"Le foto, i testi e anche io siamo fatti con l'intelligenza artificiale, dalla stessa squadra che ti starà accanto.")],alt="Wairen a braccia conserte davanti a una parete di schermi in una sala di montaggio"),
]
STORY3=[
 dict(i='w11',p='t',t=[('p',"Dietro di me ci sono tre ragazzi che lavorano nel marketing e sui social da quando avevano 22 anni."),('s',"Uno segue le pubblicità, uno la strategia, una l'immagine dei marchi. Sono loro che ti affiancano, dalla prima voce all'ultima.")],alt="Wairen in primo piano, dietro tre ragazzi di spalle davanti a una parete di foto e bozzetti"),
]
STORY4=[
 dict(i='w12',p='b',t=[('p',"Immagina il 31 gennaio: riapri la lista e la prima voce è spuntata, fatta con le tue mani."),('r',"E sai già come fare la seconda")],alt="Wairen all'alba su un tetto con la lista tutta spuntata in rosso"),
 dict(i='w13',p='t',t=[('p',"Oppure la rimetti nel cassetto, e tra un anno la riapri uguale."),('r',"La lista non si accorcia da sola")],alt="Wairen seduto a terra accanto a un cassettone impolverato, fogli del calendario sparsi"),
]
STEPS=[
 ('w06',"Scegliamo la prima voce","Fissiamo insieme cosa dovrai saper costruire alla fine, e lo mettiamo per iscritto.","Wairen cerchia di rosso una riga della lista appesa al muro"),
 ('w07',"La costruisci tu, con noi accanto","Impari usando l'IA sulla tua cosa vera: provi, sbagli, correggi, e ogni volta capisci perché.","Wairen seduto accanto a una persona al portatile, indica lo schermo"),
 ('w08',"Colleghiamo tutti gli strumenti","Li mettiamo in fila insieme, così lavorano uno dopo l'altro fino al lavoro finito.","Wairen collega con un cavo rosso portatile, fotocamera, telefono e una casetta"),
 ('w09',"Poi la rifai da solo","Quando hai finito sai rifarla, e passi alla voce dopo senza richiamare nessuno.","Wairen si allontana da un grande plastico bianco finito, all'alba"),
]
PROOF=["Una piattaforma che scrive e impagina i caroselli per i social","Le analisi dei concorrenti, fatte in automatico","I piani editoriali dei clienti, mese per mese","Uno studio di montaggio per i video","Siti web in 3D","Un personaggio come me, con la sua voce e i suoi video"]
FAQ=[
 ("Quanto costa?","Dipende da quante persone siete e da cosa vuoi costruire: in un posto entrano fino a 8 persone, che si dividono la spesa. Te lo diciamo in chiamata, con i numeri davanti."),
 ("Devo saper programmare?","No. Devi saper spiegare cosa vuoi, come lo spiegheresti a un collega bravo. Il resto lo impari facendo, sulla tua cosa."),
 ("Ho già fatto un corso e non mi è servito","Un corso ti spiega gli strumenti uno alla volta e poi ti lascia solo. Qui costruisci una cosa tua dall'inizio alla fine, con noi accanto, finché non la sai rifare."),
 ("Quanto tempo mi serve?","Dipende dalla voce che scegli. Lo stabiliamo insieme in chiamata, con un calendario che sta dentro la tua settimana vera."),
 ("E se non ci arrivo?","All'inizio fissiamo insieme il traguardo e lo scriviamo. Se non ci arrivi, continuiamo con te finché non ci arrivi."),
 ("Online o in sede?","Online, affiancato sul tuo progetto, se sei da solo. In sede, nella tua azienda, se siete una squadra."),
 ("Chi è Wairen?","Sono un personaggio creato con l'intelligenza artificiale da Espandity. Ogni foto di questa pagina è fatta con l'IA: se ci siamo riusciti con me, pensa a cosa puoi costruire tu."),
]
cnt=[0]
TOT=len(STORY0+STORY1+STORY2+STORY3+STORY4)-2
def frame(s):
  if 'card' in s:
    sm=f"<small>{s['small']}</small>" if s.get('small') else ''
    return f'<section class="card"><div class="grain"></div><div><p>{s["card"]}</p>{sm}</div></section>'
  cnt[0]+=1;k=cnt[0]
  seg=''.join(f'<i class="{"f" if j<k else ""}"></i>' for j in range(TOT))
  tx=''
  for c,v in s['t']:
    tx+= f'<p class="big">{v}</p>' if c=='big' else f'<span class="r">{v}</span>' if c=='r' else f'<p class="{"s" if c=="s" else ""}">{v}</p>'
  return f'''<section class="st" data-p="{s['p']}"><div class="amb" style="background-image:url(img/{s['i']}.webp)"></div><div class="fr"><img src="img/{s['i']}.webp" alt="{s['alt']}" loading="lazy"><div class="hd"><div class="seg">{seg}</div><div class="who"><img src="img/avatar.webp" alt="">wairen</div></div></div><div class="tx">{tx}</div></section>'''
def stories(L): return ''.join(frame(s) for s in L)
steps=''.join(f'<figure class="tile"><div class="ph" data-n="{n+1}"><img src="img/{i}.webp" alt="{a}" loading="lazy"></div><h3>{h}</h3><p>{p}</p></figure>' for n,(i,h,p,a) in enumerate(STEPS))
proof=''.join(f'<li>{x}</li>' for x in PROOF)
faq=''.join(f'<details{" open" if n==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for n,(q,a) in enumerate(FAQ))

html=f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wairen · La lista che rimandi, costruita da te</title>
<meta name="claude:search" content="Pagina di arrivo cinematografica per un percorso che insegna a costruire con l'intelligenza artificiale, raccontata da Wairen, un personaggio creato con l'IA. Si apre come la locandina di una serie, poi foto verticali che si impilano come storie, i quattro passi del metodo, le prove, l'offerta e un modulo per prenotare una chiamata. Nero e rosso, titoli alti e stretti.">
<meta name="description" content="Il sito, l'app, i video che rimandi da anni: impari a costruirli con l'intelligenza artificiale, sul tuo progetto vero, con noi accanto. 4 posti a gennaio, online o in sede. Prenota la chiamata.">
<meta property="og:title" content="La lista che rimandi da anni, adesso la costruisci tu">
<meta property="og:description" content="Impari a costruire con l'intelligenza artificiale sul tuo progetto vero, con noi accanto. 4 posti a gennaio.">
<meta property="og:image" content="img/og.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#070707">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23d7141e'/%3E%3Ctext x='16' y='24' font-family='Impact,Arial' font-size='22' fill='white' text-anchor='middle'%3EW%3C/text%3E%3C/svg%3E">
<style>{css}</style>
</head>
<body>
<div id="bar"></div>
<nav class="nav" id="nav"><a class="logo" href="#top">WAIREN<b>.</b></a><a class="btn red" href="#prenota">Prenota la chiamata</a></nav>

<header class="hero" id="top">
 <picture><source media="(min-width:900px)" srcset="img/w02.webp"><img src="img/w01.webp" alt="Wairen alla scrivania di notte, sotto una lampada, mostra una lista scritta a mano tirata fuori dal cassetto" fetchpriority="high"></picture>
 <div class="in">
  <h1 class="big">La lista che rimandi da anni, adesso la costruisci tu</h1>
  <p class="sub">Il sito, l'app, i video, il progetto che hai in testa da sempre. Non è un corso: lo costruisci tu, con l'intelligenza artificiale e con noi accanto, finché non lo sai rifare da solo.</p>
  <div class="meta"><span>4 posti a gennaio</span><span>Online o in sede</span><span>Fino a 8 persone per posto</span></div>
  <div class="cta"><a class="btn red" href="#prenota">Prenota la chiamata</a><a class="btn ghost" href="#storia">Come funziona ↓</a></div>
 </div>
</header>

<main id="storia">{stories(STORY0)}{stories(STORY1)}</main>

<section class="band" id="passi">
 <div class="wrap">
  <h2>Quattro passi, dalla lista al lavoro finito</h2>
  <p class="lead">Non ti diamo un altro pezzo. Ti insegniamo a costruire, partendo da una cosa che ti serve davvero.</p>
  <div class="row row4" id="row">{steps}</div>
  <div class="ctl"><button type="button" id="pv" aria-label="Precedente">←</button><button type="button" id="nx" aria-label="Successivo">→</button></div>
 </div>
</section>

<div>{stories(STORY2)}</div>

<section class="band" id="prove">
 <div class="wrap">
  <h2>Tutto quello che usiamo, ce lo siamo costruito da soli</h2>
  <ul class="proof">{proof}</ul>
  <p class="close">Ognuna di queste cose era una voce della nostra lista. Il metodo che ti insegniamo è lo stesso con cui le abbiamo costruite.</p>
 </div>
</section>

<div>{stories(STORY3)}</div>

<section class="band" id="confronto">
 <div class="wrap">
  <h2>Perché non è un altro corso</h2>
  <p class="lead">Per costruire la tua lista hai quattro strade. Tre le conosci già.</p>
  <div class="cmp">
   <div><h3>Il corso a ore</h3><p>Ti spiega gli strumenti uno alla volta. Finite le ore, resti da solo davanti alla tua cosa.</p></div>
   <div><h3>L'agenzia</h3><p>Lo fa al posto tuo. Comodo, ma per ogni modifica dipendi da qualcun altro.</p></div>
   <div><h3>I video gratis</h3><p>Tanti trucchi salvati, nessun lavoro finito.</p></div>
   <div class="us"><h3>Costruirla con noi</h3><p>Costruisci la tua cosa vera, con noi accanto, finché è finita e la sai rifare. Poi è tua, e lo è anche il metodo.</p></div>
  </div>
 </div>
</section>

<section class="band" id="percorso">
 <div class="wrap offer2">
  <div>
   <h2>Il percorso: impari costruendo la tua lista</h2>
   <p class="lead">Non lezioni da guardare. Ti affianchiamo mentre costruisci la tua cosa, finché non è finita e la sai rifare da solo.</p>
   <ul class="incl">
    <li>Affiancamento sul tuo progetto vero, una voce alla volta</li>
    <li>Gli strumenti scelti e collegati insieme a te, fino al lavoro finito</li>
    <li>Online se sei da solo, in sede se siete una squadra</li>
    <li>Fino a 8 persone nello stesso posto, che si dividono la spesa</li>
   </ul>
   <div class="cta"><a class="btn red" href="#prenota">Prenota la chiamata</a></div>
  </div>
  <div class="box">
   <div class="nums">
    <div class="num"><b>4</b><span>posti a gennaio</span></div>
    <div class="num"><b>8</b><span>persone al massimo per posto</span></div>
    <div class="num"><b>1</b><span>traguardo scritto insieme</span></div>
   </div>
   <div class="promise"><strong>Se non ci arrivi, continuiamo</strong><span>All'inizio fissiamo insieme cosa dovrai saper costruire. Se non ci arrivi, andiamo avanti con te finché non ci arrivi.</span></div>
   <p class="note">Il prezzo dipende da quante persone siete e da cosa vuoi costruire: te lo diciamo in chiamata.</p>
  </div>
 </div>
</section>

<div>{stories(STORY4)}</div>

<section class="band" id="prenota">
 <div class="wrap form">
  <div>
   <h2>Prenota la chiamata. Ti richiamiamo noi.</h2>
   <p class="lead">Ci racconti la tua lista, ti spieghiamo come lavoriamo e quanto costa nel tuo caso. Se il percorso non fa per te, te lo diciamo subito.</p>
   <form id="f" novalidate>
    <div class="two">
     <label for="nome">Nome<input id="nome" name="nome" autocomplete="given-name" required></label>
     <label for="tel">Telefono<input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" required></label>
    </div>
    <label for="mail">Email<input id="mail" name="mail" type="email" autocomplete="email" required></label>
    <label for="cosa">La prima voce della tua lista<input id="cosa" name="cosa" placeholder="Per esempio: il sito della mia attività"></label>
    <label for="quando">Quando vorresti iniziare?
     <select id="quando" name="quando"><option value="">Scegli</option><option>A gennaio</option><option>Entro tre mesi</option><option>Più avanti</option></select>
    </label>
    <label class="ck" for="priv"><input type="checkbox" id="priv" required> Ho letto l'informativa privacy e voglio essere ricontattato per questa richiesta.</label>
    <label class="ck" for="mkt"><input type="checkbox" id="mkt"> Voglio ricevere anche novità e contenuti di Espandity (facoltativo).</label>
    <div><button class="btn red" type="submit">Prenota la chiamata</button></div>
    <p class="note" id="err" role="alert"></p>
   </form>
   <div id="ok" role="status"><strong>Fatto. Ti chiamiamo noi.</strong>Intanto tieni a portata di mano la tua lista: partiamo da lì.</div>
  </div>
  <figure><img src="img/w14.webp" alt="Wairen porge la cornetta di un telefono rosso" loading="lazy"></figure>
 </div>
</section>

<section class="band" id="domande">
 <div class="wrap faq">
  <h2>Le domande che ti fai adesso</h2>
  <div>{faq}</div>
 </div>
</section>

<footer>
 <div class="wrap">
  <p>Wairen è un personaggio generato con l'intelligenza artificiale. Le foto di questa pagina sono create con l'IA. I risultati dipendono dal progetto scelto e dal tuo impegno.</p>
  <p><a href="#prenota">Prenota la chiamata</a> · <a href="#domande">Domande</a> · © 2026 Espandity · Informativa privacy · Cookie</p>
 </div>
</footer>

<a class="btn red" id="fix" href="#prenota">Prenota la chiamata</a>

<script>
{{
const bar=document.getElementById('bar');const M=12;
bar.innerHTML=Array.from({{length:M}},()=>'<i><b></b></i>').join('');
const bs=[...bar.children];const fix=document.getElementById('fix');const pren=document.getElementById('prenota');
const onScroll=()=>{{const h=document.documentElement;const r=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);const on=Math.round(r*M);
 bs.forEach((b,j)=>b.classList.toggle('on',j<on));const pr=pren.getBoundingClientRect();
 fix.classList.toggle('on',innerWidth<900&&h.scrollTop>innerHeight*.9&&!(pr.top<innerHeight&&pr.bottom>0));}};
const nav=document.getElementById('nav');addEventListener('scroll',()=>nav.classList.toggle('on',scrollY>40),{{passive:true}});
addEventListener('scroll',onScroll,{{passive:true}});onScroll();
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting)e.target.classList.add('in')}}),{{threshold:.35}});
document.querySelectorAll('.st').forEach(s=>io.observe(s));
const row=document.getElementById('row');
const go=d=>{{const t=row.querySelector('.tile');row.scrollBy({{left:d*(t.offsetWidth+18),behavior:'smooth'}})}};
document.getElementById('pv').addEventListener('click',()=>go(-1));document.getElementById('nx').addEventListener('click',()=>go(1));
row.tabIndex=0;row.addEventListener('keydown',e=>{{if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)}});
const f=document.getElementById('f'),err=document.getElementById('err');
f.addEventListener('submit',e=>{{e.preventDefault();
 const miss=[['nome','il nome'],['tel','il telefono'],['mail',"l'email"]].filter(([id])=>!document.getElementById(id).value.trim()).map(x=>x[1]);
 if(miss.length){{err.textContent='Manca '+miss.join(', ')+'.';return}}
 if(!document.getElementById('priv').checked){{err.textContent='Serve il consenso per richiamarti.';return}}
 err.textContent='';f.style.display='none';document.getElementById('ok').style.display='block';}});
}}
</script>
</body>
</html>'''
open('index.html','w').write(html)
print(len(html))
