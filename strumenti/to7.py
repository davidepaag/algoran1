import re,sys
K=sys.argv[1] if len(sys.argv)>1 else 'A'
FONTS={'A':('Bricolage Grotesque','bricolage-grotesque',[400,600,700],700,'-.045em','.95'),
'B':('Inter Tight','inter-tight',[500,600],600,'-.05em','.93'),
'C':('Syne','syne',[600,700],700,'-.04em','.96'),
'D':('Unbounded','unbounded',[500,600],600,'-.04em','1.02')}
fam,slug,ws,W,LS,LH=FONTS[K]
s=open('/tmp/w3/build6.py').read()
def R(x,y):
    global s
    assert x in s, x[:80]; s=s.replace(x,y)
a=s.index('@font-face');b=s.index('/* 70%')
ff=''.join(f"@font-face{{font-family:'{fam}';src:url(font/{slug}-latin-{w}-normal.woff2) format('woff2');font-weight:{w};font-display:swap}}\n" for w in ws)
ff+=''.join(f"@font-face{{font-family:'Inter Tight';src:url(font/inter-tight-latin-{w}-normal.woff2) format('woff2');font-weight:{w};font-display:swap}}\n" for w in (400,500,600))
s=s[:a]+ff+s[b:]
R("--disp:'Instrument Serif',Georgia,'Times New Roman',serif;--body:Geist,system-ui",f"--disp:'{fam}',system-ui,sans-serif;--body:'Inter Tight',system-ui")
R("h1,h2,.disp{font-family:var(--disp);font-weight:400;letter-spacing:-.015em;line-height:1}",f"h1,h2,.disp{{font-family:var(--disp);font-weight:{W};letter-spacing:{LS};line-height:{LH}}}")
R("h1{font-size:clamp(60px,8.6vw,136px);line-height:.95}",f"h1{{font-size:{'clamp(44px,5.6vw,92px)' if K=='D' else 'clamp(52px,7.4vw,120px)'};line-height:{LH}}}")
R("h2{font-size:clamp(46px,5.8vw,92px);line-height:.98;max-width:13ch}",f"h2{{font-size:{'clamp(34px,4.2vw,64px)' if K=='D' else 'clamp(40px,5vw,80px)'};max-width:14ch}}")
s=re.sub(r"\.sig,h1 em,h2 em,\.disp em,\.tx em\{[^}]*\}",".sig,h1 em,h2 em,.disp em,.tx em{font-style:normal;color:var(--red)}",s)
s=re.sub(r"font:400 (\d+px/[\d.]+) var\(--disp\);letter-spacing:-\.01em",lambda m:f"font:{W} {m.group(1)} var(--disp);letter-spacing:-.03em",s)
R(".sign{margin-top:32px;font:italic 400 40px/1.1 var(--disp);color:var(--red)}",f".sign{{margin-top:32px;font:{W} 30px/1.1 var(--disp);letter-spacing:-.03em;color:var(--red)}}")
R(".logo{font:600 15px/1 var(--body);letter-spacing:.34em;",f".logo{{font:{W} 22px/1 var(--disp);letter-spacing:-.03em;")
R("font:400 26px/28px var(--disp);letter-spacing:-.01em",f"font:{W} 20px/24px var(--disp);letter-spacing:-.03em")
# forme morbide: niente quadrato
css_add=f"""
/* forme morbide */
.ph,.vc{{border-radius:22px}}
.box,.note,#ok{{border-radius:28px}}
.cmp .r.us{{border-radius:20px;border-left:0;padding-left:24px;padding-right:24px}}
input,select{{border-radius:14px}}
.stk:not(.hero),.ch{{border-radius:32px 32px 0 0}}
.nav{{top:12px;left:12px;right:12px;border-radius:999px;border:1px solid rgba(255,255,255,.08);background:rgba(16,16,16,.55);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px)}}
.nav.on{{background:rgba(16,16,16,.82);border-color:rgba(255,255,255,.1)}}
.nav .wrap{{height:64px;max-width:none;padding:0 8px 0 24px}}
.btn::after{{content:none}}
.btn{{padding:0 30px}}

.chips{{display:flex;gap:8px;flex-wrap:wrap}}
.chip{{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.14);background:linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.02));font:500 13px/18px var(--body);color:#ececec;letter-spacing:.01em}}
.chip::before{{content:'';width:6px;height:6px;border-radius:50%;background:var(--red);flex:none}}
.hero{{padding:12px}}
.hero .card2{{position:absolute;inset:12px;border-radius:32px;overflow:hidden}}
.hero::after{{inset:12px;border-radius:32px}}
@media (min-width:900px){{.ch .fr{{border-radius:28px}}}}
@media (max-width:899px){{
 .nav{{top:10px;left:10px;right:10px}} .nav .wrap{{height:48px;padding:0 6px 0 16px}} .logo{{font-size:19px}}
 .hero{{padding:0 0 28px;position:relative!important;top:auto!important}}
 .hero .card2{{position:relative;inset:auto;margin:72px 10px 0;border-radius:28px;height:44svh;min-height:300px;aspect-ratio:auto}}
 .hero picture{{position:absolute;inset:0;height:100%;min-height:0}} .hero picture img{{object-position:50% 12%}}
 .hero .shade{{display:none}}
 .hero::after{{display:none}}
 .hero .wrap{{margin-top:20px;position:relative;z-index:2}}
 .hero h1{{font-size:38px}} .hero .chips{{width:100%;justify-content:center;gap:10px}} .hero .lead{{margin-top:12px;font-size:16px;line-height:23px}} .hero .go{{margin-top:18px!important}}
 h1{{font-size:44px}} h2{{font-size:38px}}
 .lead{{font-size:17px;line-height:26px}}
 .go{{gap:16px}}
 .btn{{min-height:54px}}
 .stk{{position:relative!important;top:auto!important}}
 .ch{{display:flex;flex-direction:column;padding:68px 10px 84px;position:sticky;height:100svh!important;min-height:0!important;gap:16px}}
 .ch .tx{{position:static!important;transform:none!important;padding:0 6px;left:auto;right:auto}}
 .ch .fr{{position:relative;inset:auto;flex:1 1 auto;width:100%;height:auto;aspect-ratio:auto;min-height:0;margin-top:0;border-radius:24px}}
 .ch .fr img{{transform:none!important}}
 .ch .fr img{{object-position:50% 20%}} .ch .fr img[src*=w04],.ch .fr img[src*=w12]{{object-position:50% 26%}} .ch .fr img[src*=w05]{{object-position:50% 45%}} .ch .tx{{flex:none}}
 .ch .fr::after{{display:none}} .ch .amb{{display:none}}
 .ch[data-p=c]{{justify-content:center}}
 .step .ph,.form .ph{{aspect-ratio:9/16}}
 .tx .disp{{font-size:34px}} .tx p:not(.disp){{margin-top:12px;font-size:16px;line-height:24px}} .tx .sign{{font-size:22px!important;margin-top:14px}}
 .ch[data-p=c] .tx .disp{{font-size:40px}}
}}
"""
i_=s.index('"""\n\nVIDS'); s=s[:i_]+css_add+s[i_:]
# apertura: foto in una carta arrotondata
R("<picture><source","<div class=\"card2\"><picture><source")
R("fetchpriority=\"high\"></picture>","fetchpriority=\"high\"></picture><div class=\"shade\"></div></div>")
R('<div class="go"><a class="btn" href="#prenota">Prenota la chiamata</a><span class="small">4 posti a gennaio · online o in sede</span></div>',
  '<div class="go"><a class="btn" href="#prenota">Prenota la chiamata</a><div class="chips"><span class="chip">4 posti a gennaio</span><span class="chip">Online o in sede</span></div></div>')
R('<a class="logo" href="#top">WAIREN<b>.</b></a>\n <ul','<a class="logo" href="#top">wairen<b>.</b></a>\n <ul')
R('<link rel="preload" href="font/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="font/geist-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>',
 f'<link rel="preload" href="font/{slug}-latin-{W}-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="font/inter-tight-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>')
s=s.replace("const stk=[...document.querySelectorAll('.stk')];","const stk=[...document.querySelectorAll('.stk,.ch')];")
open('/tmp/w3/build7.py','w').write(s)
print('ok',K)
s=open('/tmp/w3/build7.py').read()
TILES=[("Gestionali su misura","Clienti, ordini, magazzino, turni: il programma fatto sulla tua azienda, non il contrario."),
("App per l'azienda","Le abbiamo costruite per aziende che oggi le gestiscono e le modificano da sole."),
("Ricerche fatte dall'IA","Concorrenti, mercato, prezzi: le fai fare all'IA e ti torna un rapporto pronto da leggere."),
("Pubblicità che lavorano da sole","Testi, immagini e controllo delle campagne, collegati e automatizzati."),
("Siti e pagine che vendono","Come questa: scritta, disegnata e messa online con l'IA."),
("Video e foto","Spot, contenuti e un personaggio come me, con la sua voce."),
("Contenuti per i social","Caroselli, storie e piani del mese, preparati in automatico."),
("Tutto collegato","Gli strumenti che si passano il lavoro uno con l'altro, senza che tu debba copiare e incollare.")]
tiles=''.join(f'<article class="tile2 rv"><div class="ph"><img src="img/t{i+1}.webp" alt="Wairen: {t}" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div></article>' for i,(t,d) in enumerate(TILES))
sec=f'''<section class="alt stk" id="tutto">
 <div class="wrap">
  <div class="head rv">
   <h2>Non solo video. <em>Puoi costruire tutto.</em></h2>
   <p class="mu">Con lo stesso metodo abbiamo costruito gestionali, app per aziende che oggi se le gestiscono da sole, ricerche e pubblicità automatizzate. Ecco cosa puoi mettere nella tua lista.</p>
  </div>
  <div class="tiles">{tiles}</div>
  <div class="go rv" style="margin-top:48px"><a class="btn" href="#prenota">Dimmi cosa vuoi costruire</a></div>
 </div>
</section>
'''
a=s.index('<section class="alt stk" id="metodo">')
s=s[:a]+sec+s[a:]
s=s.replace("/* scorrimento a strati",""".tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:64px}
.tile2{background:var(--g2);border:1px solid var(--line);border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.tile2 .ph{aspect-ratio:4/5;border:0;border-radius:0}
.tile2 .ph img{transition:transform .8s ease}.tile2:hover .ph img{transform:scale(1.04)}
.tile2 .tt{padding:20px 22px 24px}
.tile2 .n2{font:600 13px/1 var(--body);color:var(--red);letter-spacing:.04em}
.tile2 h3{margin-top:12px;font:600 21px/1.15 var(--disp);letter-spacing:-.03em}
.tile2 p{margin-top:8px;font-size:15px;line-height:22px;color:var(--mu)}
@media (max-width:1100px){.tiles{grid-template-columns:repeat(8,46%);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-right:calc(var(--side)*-1);padding-right:var(--side)}.tiles::-webkit-scrollbar{display:none}.tile2{scroll-snap-align:start}}
@media (max-width:899px){.tiles{grid-template-columns:repeat(8,78%);gap:12px;margin-top:40px}.tile2 h3{font-size:19px}.tile2 p{font-size:14px;line-height:20px}}
/* scorrimento a strati""",1)
R_old='<p class="lead">Impari a usare l\'intelligenza artificiale sul tuo progetto vero, finché non lo sai rifare da solo.</p>'
assert R_old in s
s=s.replace(R_old,'<p class="lead">Gestionali, app, ricerche, pubblicità, video: impari a costruirli con l\'intelligenza artificiale, e poi li gestisci da solo.</p>')
s=s.replace('<li><a href="#lavori">I lavori</a></li>','<li><a href="#lavori">I lavori</a></li><li><a href="#tutto">Cosa costruisci</a></li>')
s=s.replace("const stk=[...document.querySelectorAll('.stk')];","const stk=[...document.querySelectorAll('.stk,.ch')];")
open('/tmp/w3/build7.py','w').write(s)

# ---- sezione "da vicino": foto con indicazioni come nei caroselli ----
import json as _j
VIC=_j.load(open('/tmp/w3/ind/pins.json'))
def _pin(p):
    x,y,side,txt=p
    return f'<span class="pin" data-s="{side}" style="left:{x}%;top:{y}%"><i></i><u></u><b>{txt}</b></span>'
_sl=''
for k,v in enumerate(VIC):
    _sl+=f'''<article class="vs rv"><figure class="pimg"><img src="img/{v["img"]}.webp" alt="Wairen: {v["t"]}" loading="lazy" width="900" height="1125">{''.join(_pin(p) for p in v["pins"])}</figure><div class="vt"><span class="n2">{k+1:02d} / {len(VIC):02d}</span><h3>{v["t"]}</h3><p>{v["d"]}</p></div></article>'''
vsec=f'''<section class="stk" id="vicino">
 <div class="wrap">
  <div class="head rv">
   <h2>Guardale da vicino. <em>Funzionano così.</em></h2>
   <p class="mu">Otto cose che puoi costruire, spiegate punto per punto. Scorri di lato.</p>
  </div>
  <div class="vrow">{_sl}</div>
  <div class="varr"><button type="button" aria-label="Indietro" data-d="-1">&larr;</button><button type="button" aria-label="Avanti" data-d="1">&rarr;</button></div>
 </div>
</section>
'''
s=open('/tmp/w3/build7.py').read()
a=s.index('<section class="alt stk" id="metodo">')
s=s[:a]+vsec+s[a:]
s=s.replace("/* scorrimento a strati",""".vrow{display:grid;grid-auto-flow:column;grid-auto-columns:40%;gap:20px;margin-top:64px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-right:calc(var(--side)*-1);padding-right:var(--side)}
.vrow::-webkit-scrollbar{display:none}
.vs{scroll-snap-align:start}
.pimg{position:relative;aspect-ratio:4/5;border-radius:24px;overflow:hidden;background:#111;border:1px solid var(--line)}
.pimg img{width:100%;height:100%;object-fit:cover}
.pin{position:absolute;display:flex;align-items:center;transform:translate(-7px,-50%);opacity:0;transition:opacity .5s ease .4s}
.pin[data-s=l]{flex-direction:row-reverse;transform:translate(calc(-100% + 7px),-50%)}
.vs.in .pin{opacity:1}.vs.in .pin:nth-of-type(2){transition-delay:.7s}.vs.in .pin:nth-of-type(3){transition-delay:1s}
.pin i{flex:none;width:14px;height:14px;border-radius:50%;background:var(--red);box-shadow:0 0 0 3px #fff}
.pin u{flex:none;width:26px;height:2px;background:#fff}
.pin b{font:600 13px/1.2 var(--body);color:#fff;background:var(--red);padding:7px 11px;border-radius:999px;white-space:nowrap}
.vt{padding:20px 4px 0}
.vt .n2{font:600 13px/1 var(--body);color:var(--red);letter-spacing:.04em}
.vt h3{margin-top:12px;font:600 24px/1.1 var(--disp);letter-spacing:-.03em}
.vt p{margin-top:8px;font-size:16px;line-height:24px;color:var(--mu);max-width:44ch}
.varr{display:flex;gap:10px;margin-top:28px}
.varr button{width:52px;height:52px;border-radius:50%;border:1px solid var(--line);background:var(--g2);color:#fff;font-size:20px;cursor:pointer}
.varr button:hover{background:var(--red);border-color:var(--red)}
.pin{opacity:1!important}
.pin i{transform:scale(0);transition:transform .45s cubic-bezier(.3,1.7,.5,1)}
.pin u{transform:scaleX(0);transform-origin:left center;transition:transform .35s ease}
.pin[data-s=l] u{transform-origin:right center}
.pin b{opacity:0;transform:translateX(-10px);transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1)}
.pin[data-s=l] b{transform:translateX(10px)}
.vs.in .pin i{transform:scale(1)}.vs.in .pin u{transform:scaleX(1)}.vs.in .pin b{opacity:1;transform:none}
.vs.in .pin:nth-of-type(1) i{transition-delay:.3s}.vs.in .pin:nth-of-type(1) u{transition-delay:.55s}.vs.in .pin:nth-of-type(1) b{transition-delay:.75s}
.vs.in .pin:nth-of-type(2) i{transition-delay:1.1s}.vs.in .pin:nth-of-type(2) u{transition-delay:1.35s}.vs.in .pin:nth-of-type(2) b{transition-delay:1.55s}
.vs.in .pin:nth-of-type(3) i{transition-delay:1.9s}.vs.in .pin:nth-of-type(3) u{transition-delay:2.15s}.vs.in .pin:nth-of-type(3) b{transition-delay:2.35s}
.vs .pimg img{transform:scale(1.06);transition:transform 2.4s cubic-bezier(.2,.6,.2,1)}.vs.in .pimg img,.vs.in.pimg img{transform:none}
.pin i{width:10px!important;height:10px!important;background:#fff!important;box-shadow:0 0 0 4px rgba(215,20,30,.55)!important}
.pin u{width:22px!important;height:1px!important;background:rgba(255,255,255,.75)!important}
.pin b{background:rgba(10,10,10,.62)!important;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.16);color:#fff;font:500 12px/1.2 var(--body)!important;letter-spacing:.01em;padding:6px 10px!important;border-radius:8px!important}
@media (max-width:899px){.pin b{font-size:10.5px!important;padding:5px 8px!important}.pin u{width:14px!important}.pin i{width:8px!important;height:8px!important;box-shadow:0 0 0 3px rgba(215,20,30,.55)!important}}
@media (max-width:899px){.vrow{grid-auto-columns:88%;gap:12px;margin-top:40px}.pin b{font-size:11px;padding:6px 9px}.pin u{width:16px}.pin i{width:11px;height:11px}.vt h3{font-size:21px}.vt p{font-size:15px;line-height:22px}.varr{display:none}}
/* scorrimento a strati""",1)
s=s.replace('</body>','''<script>(function(){{var r=document.querySelector('.vrow');if(!r)return;document.querySelectorAll('.varr button').forEach(function(b){{b.addEventListener('click',function(){{var w=r.querySelector('.vs').getBoundingClientRect().width+20;r.scrollBy({{left:w*+b.dataset.d,behavior:'smooth'}})}})}})}})();</script>
</body>''',1)
s=s.replace("const stk=[...document.querySelectorAll('.stk')];","const stk=[...document.querySelectorAll('.stk,.ch')];")
open('/tmp/w3/build7.py','w').write(s)

# ---- sezione sicurezza: fuffa, paura e urgenza ----
SIC=_j.load(open('/tmp/w3/ind/sic.json'))
_pts=[("Mentre costruisci, non va online niente.","Lavori in privato, sul tuo progetto. Nessuno vede niente finché non decidi tu che è pronto."),
("Esce un pezzo alla volta, dopo le prove.","Si prova, si corregge e si riprova. Poi va online, e da lì lo migliori con il tempo."),
("È l'IA stessa a insegnarti la sicurezza.","Le chiedi di controllare il tuo lavoro, trovare i punti deboli e spiegarti come chiuderli. Noi facciamo così ogni giorno, con prove vere prima di ogni passo.")]
_pl=''.join(f'<li class="rv"><span class="n2">{i+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(_pts))
ssec=f'''<section class="alt stk" id="sicurezza">
 <div class="wrap sicg">
  <div class="sict">
   <div class="head rv">
    <h2>Ti hanno venduto paura. <em>Noi ti insegniamo a costruire.</em></h2>
    <p class="mu">Ora ti starai chiedendo se è sicuro. Te lo chiedi perché in giro si vende soprattutto fuffa, paura e urgenza: «è pericoloso», «corri prima che sia tardi», «compra questo pezzo e sei a posto». La paura serve a farti ricomprare. La verità è molto più semplice.</p>
   </div>
   <ul class="sicl">{_pl}</ul>
  </div>
  <figure class="pimg rv vs sicf"><img src="img/{SIC["img"]}.webp" alt="Wairen lavora in una stanza privata, chiusa" loading="lazy" width="900" height="1125">{''.join(_pin(p) for p in SIC["pins"])}</figure>
 </div>
</section>
'''
s=open('/tmp/w3/build7.py').read()
a=s.index('<section class="alt stk" id="metodo">')
s=s[:a]+ssec+s[a:]
s=s.replace("/* scorrimento a strati",""".sicg{display:grid;grid-template-columns:1.1fr .9fr;gap:64px;align-items:center}
.sicl{list-style:none;margin:40px 0 0;padding:0;display:grid;gap:24px}
.sicl li{display:grid;grid-template-columns:44px 1fr;gap:12px;padding-top:24px;border-top:1px solid var(--line)}
.sicl .n2{font:600 13px/1.6 var(--body);color:var(--red);letter-spacing:.04em}
.sicl h3{font:600 21px/1.15 var(--disp);letter-spacing:-.03em}
.sicl p{margin-top:8px;font-size:16px;line-height:24px;color:var(--mu)}
@media (max-width:899px){.sicg{grid-template-columns:1fr;gap:40px}.sicf{order:2}.sicl h3{font-size:19px}.sicl p{font-size:15px;line-height:22px}}
/* scorrimento a strati""",1)
s=s.replace("const stk=[...document.querySelectorAll('.stk')];","const stk=[...document.querySelectorAll('.stk,.ch')];")

old_pin="const pin=()=>stk.forEach(el=>{{el.style.top=Math.min(0,innerHeight-el.offsetHeight)+'px'}});\npin();addEventListener('resize',pin);addEventListener('load',pin);new ResizeObserver(pin).observe(document.body);"
assert old_pin in s
new_pin="let VH=document.documentElement.clientHeight,VW=innerWidth;\nconst pin=()=>stk.forEach(el=>{{const t=Math.min(0,VH-el.offsetHeight)+'px';if(el.style.top!==t)el.style.top=t}});\npin();addEventListener('resize',()=>{{if(innerWidth!==VW){{VW=innerWidth;VH=document.documentElement.clientHeight;pin()}}}});addEventListener('load',pin);new ResizeObserver(pin).observe(document.body);"
s=s.replace(old_pin,new_pin)
s=s.replace("/* scorrimento a strati",".tiles,.vrow,.reel{overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;scroll-behavior:smooth}\n/* scorrimento a strati",1)

s=s.replace('<div class="reel" id="reel">','<div class="sub rv"><span class="n2">01</span><h3>Video da film</h3><em>5 video · scorri</em></div>\n  <div class="reel" id="reel">',1)
s=s.replace('<div class="cars">','<div class="sub rv"><span class="n2">02</span><h3>Caroselli</h3><em>4 caroselli · scorri</em></div>\n  <div class="cars">',1)
s=s.replace('<div class="extra">','<div class="sub rv"><span class="n2">03</span><h3>Il personaggio e questo sito</h3></div>\n  <div class="extra">',1)
s=s.replace("/* scorrimento a strati",""".sub{display:flex;align-items:baseline;gap:14px;margin:72px 0 0;padding-top:22px;border-top:1px solid var(--line)}
.sub .n2{font:600 13px/1 var(--body);color:var(--red);letter-spacing:.04em}
.sub h3{font:600 24px/1.1 var(--disp);letter-spacing:-.03em}
.sub em{margin-left:auto;font:500 13px/1 var(--body);font-style:normal;color:var(--mu)}
.sub+.reel,.sub+.cars,.sub+.extra{margin-top:24px}
@media (min-width:900px){.sub em{display:none}}
@media (max-width:899px){.sub{margin-top:48px}.sub h3{font-size:20px}
 #lavori .cars{grid-template-columns:repeat(4,70%);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-right:calc(var(--side)*-1);padding-right:var(--side);overscroll-behavior-x:contain;gap:12px}
 #lavori .cars::-webkit-scrollbar{display:none}#lavori .cars figure{scroll-snap-align:start}
 #lavori .extra{grid-template-columns:1fr;position:relative}#lavori .extra .ph{position:absolute;top:20px;right:20px;width:72px;height:72px;border-radius:50%;z-index:2;border:2px solid var(--red)}#lavori .extra .note .disp{padding-right:84px}#lavori .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
 #lavori .extra .note{padding:20px}#lavori .extra .note .disp{font-size:24px}}
/* scorrimento a strati""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- sezione piattaforma ricreata con Higgsfield ----
PL=_j.load(open('/tmp/w3/ind/plat.json'))
def _pt(x,c=''): return f'<article class="pt rv {c}"><figure class="pimg"><img src="img/{x["img"]}.webp" alt="{x["t"]}" loading="lazy" width="{x["w"]}" height="{x["h"]}"></figure><h3>{x["t"]}</h3><p>{x["d"]}</p></article>'
psec=f'''<section class="stk" id="piattaforma">
 <div class="wrap">
  <div class="head rv">
   <h2>Ci siamo costruiti una piattaforma. <em>Con l'IA.</em></h2>
   <p class="mu">Non l'abbiamo comprata: l'abbiamo costruita noi, con lo stesso metodo che impari. Ogni giorno prepara i contenuti, monta i video, legge i numeri e risponde alle domande.</p>
  </div>
  <div class="ptiles">{''.join(_pt(x) for x in PL)}</div>
  <p class="pnote">Foto e schermate ricostruite con l'IA partendo dalla piattaforma vera.</p>
 </div>
</section>
'''
s=open('/tmp/w3/build7.py').read()
a=s.index('<section class="alt stk" id="sicurezza">')
s=s[:a]+psec+s[a:]
s=s.replace("/* scorrimento a strati",""".ptop{display:grid;grid-template-columns:1.87fr 1fr;gap:16px;margin-top:56px;align-items:start}
.ptiles{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 20px;margin-top:56px;align-items:start}
.pt .pimg{aspect-ratio:auto!important;height:auto!important;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:#0a0a0a}
.pt .pimg img{display:block;width:100%;height:auto!important;position:static!important;object-fit:contain}
.pt h3{margin-top:16px;font:600 20px/1.15 var(--disp);letter-spacing:-.03em}
.pt p{margin-top:6px;font-size:15px;line-height:22px;color:var(--mu);max-width:46ch}
.pnote{margin-top:28px;font-size:12px;color:var(--mu)}
@media (max-width:899px){.ptop{grid-template-columns:1fr;gap:36px;margin-top:36px}.pside{width:78%}
 .ptiles{grid-template-columns:repeat(6,84%);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain;margin-right:calc(var(--side)*-1);padding-right:var(--side);gap:12px;margin-top:36px}
 .ptiles::-webkit-scrollbar{display:none}.pt{scroll-snap-align:start}.pt h3{font-size:18px}.pt p{font-size:14px;line-height:20px}.pt .pimg{border-radius:14px}}
/* scorrimento a strati""",1)


s=s.replace('<section class="ch card" data-p="c"><div class="tx rv">','<section class="ch" data-p="b"><div class="amb" style="background-image:url(img/w16.webp)"></div><div class="fr"><img src="img/w16.webp" alt="Wairen davanti a una vetrina dove ogni pezzo si vende a parte, col suo cartellino rosso" loading="lazy"></div><div class="tx rv">',1)
s=s.replace("Wairen in un capannone buio tra computer e telecamere scollegati, con due cavi rossi in mano","Wairen in una galleria buia tra strumenti esposti e scollegati, con un cavo rosso staccato in mano")
s=s.replace("Wairen seduto accanto a una persona al portatile, indica lo schermo","Un'imprenditrice costruisce la sua app, Wairen dietro di lei le indica lo schermo")
s=s.replace("Wairen collega con un cavo rosso portatile, fotocamera, telefono e una casetta","Visti dall'alto: computer, telecamera, telefono e tablet collegati in fila da un solo cavo rosso")
open('/tmp/w3/build7.py','w').write(s)

# ---- 16:46 Davide: dopo le domande si vedeva il capitolo fermo dietro + due pulsanti ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("footer{padding:64px 0 112px;border-top:1px solid var(--line)}","footer{padding:64px 0 112px;border-top:1px solid var(--line);position:relative;z-index:2;background:#000}",1)
s=s.replace("fix.classList.toggle('on',scrollY>innerHeight*.9&&!(pr.top<innerHeight&&pr.bottom>0));","const cb=[...document.querySelectorAll('.ch .btn')].some(b=>{{const r=b.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}});\n fix.classList.toggle('on',scrollY>innerHeight*.9&&pr.top>innerHeight&&!cb);",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 16:53 Davide: modulo più moderno (a passi, scelte a pulsante) ----
s=open('/tmp/w3/build7.py').read()
a=s.index('   <form id="f" novalidate>'); b=s.index('   </form>',a)+len('   </form>')
form='''   <form id="f" class="wiz" novalidate>
    <div class="wbar"><span id="wn">1 di 3</span><i><b id="wb"></b></i></div>
    <fieldset class="st on" data-s="1">
     <legend>Qual è la prima voce della tua lista?</legend>
     <div class="chips2" data-for="cosa"><button type="button">Un sito</button><button type="button">Un'app o un gestionale</button><button type="button">Video e social</button><button type="button">Pubblicità automatiche</button><button type="button">Ricerche con l'IA</button><button type="button">Altro</button></div>
     <label class="fl"><input id="cosa" name="cosa" placeholder=" "><span>Oppure scrivila tu</span></label>
     <div class="wnav"><button class="btn wgo" type="button" data-to="2">Avanti</button></div>
    </fieldset>
    <fieldset class="st" data-s="2">
     <legend>Quando vorresti iniziare?</legend>
     <div class="chips2 one" data-for="quando"><button type="button">A gennaio</button><button type="button">Entro tre mesi</button><button type="button">Più avanti</button></div>
     <input type="hidden" id="quando" name="quando">
     <div class="wnav"><button class="wback" type="button" data-to="1">Indietro</button><button class="btn wgo" type="button" data-to="3">Avanti</button></div>
    </fieldset>
    <fieldset class="st" data-s="3">
     <legend>Dove ti chiamiamo?</legend>
     <label class="fl"><input id="nome" name="nome" autocomplete="given-name" placeholder=" " required><span>Nome</span></label>
     <label class="fl"><input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" placeholder=" " required><span>Telefono</span></label>
     <label class="fl"><input id="mail" name="mail" type="email" autocomplete="email" placeholder=" " required><span>Email</span></label>
     <label class="ck" for="priv"><input type="checkbox" id="priv" required><span>Ho letto l'informativa privacy e voglio essere ricontattato per questa richiesta.</span></label>
     <label class="ck" for="mkt"><input type="checkbox" id="mkt"><span>Voglio ricevere anche le novità di Wairen (facoltativo).</span></label>
     <div class="wnav"><button class="wback" type="button" data-to="2">Indietro</button><button class="btn" type="submit">Prenota la chiamata</button></div>
     <p class="wsafe">Ti richiamiamo entro un giorno lavorativo. Niente spam.</p>
    </fieldset>
    <p id="err" role="alert"></p>
   </form>'''
s=s[:a]+form+s[b:]
s=s.replace("/* domande */","""/* modulo a passi */
.wiz{scroll-margin-top:96px;margin-top:40px;display:block;padding:28px;border:1px solid var(--line);border-radius:28px;background:linear-gradient(180deg,#141414,#0c0c0c)}
.wbar{display:flex;align-items:center;gap:14px;font:600 12px/1 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--mu)}
.wbar i{flex:1;height:3px;border-radius:3px;background:#262626;overflow:hidden}.wbar b{display:block;height:100%;width:33.3%;background:var(--red);border-radius:3px;transition:width .4s ease}
.st{display:none;border:0;padding:0;margin:24px 0 0;min-width:0}.st.on{display:grid;gap:16px;animation:wIn .45s ease both}
@keyframes wIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.st legend{padding:0;margin-bottom:16px;font:600 26px/1.15 var(--disp);letter-spacing:-.03em;color:#fff}
.chips2{display:flex;flex-wrap:wrap;gap:10px}
.chips2 button{min-height:46px;padding:0 18px;border-radius:999px;border:1px solid #333;background:#181818;color:#e6e6e6;font:500 15px/1 var(--body);cursor:pointer;transition:border-color .2s,background .2s,color .2s}
.chips2 button:hover{border-color:#666}
.chips2 button.sel{background:var(--red);border-color:var(--red);color:#fff}
.fl{position:relative;display:block}
.fl input{min-height:58px;padding:22px 18px 8px;border-radius:16px;background:#181818;border:1px solid #333}
.fl input:focus{border-color:var(--red)}
.fl span{position:absolute;left:18px;top:19px;font:400 16px/20px var(--body);color:var(--mu);pointer-events:none;transition:all .2s ease}
.fl input:focus+span,.fl input:not(:placeholder-shown)+span,.fl.has span{top:9px;font-size:12px;line-height:14px;color:#bbb}
.wiz .ck{margin-top:4px}
.wnav{display:flex;align-items:center;gap:12px;margin-top:8px}
.wnav .btn{flex:1}
.wback{min-height:52px;padding:0 20px;border-radius:999px;border:1px solid #333;background:transparent;color:#ddd;font:500 15px/1 var(--body);cursor:pointer}
.wsafe{font-size:13px;color:var(--mu)}
#ok{border-radius:28px}
@media (max-width:899px){.wiz{padding:20px;border-radius:22px;margin-top:28px}.st legend{font-size:22px}.chips2 button{font-size:14px;min-height:44px;padding:0 15px}}
/* domande */""",1)
s=s.replace("f.addEventListener('submit',e=>{{e.preventDefault();","""const wn=document.getElementById('wn'),wb=document.getElementById('wb');
const go=n=>{{document.querySelectorAll('.st').forEach(x=>x.classList.toggle('on',x.dataset.s==n));wn.textContent=n+' di 3';wb.style.width=(n*33.34)+'%';err.textContent='';const t=f.getBoundingClientRect().top;if(t<0||t>innerHeight*.5)f.scrollIntoView({{behavior:'smooth',block:'start'}});}};
const fh=()=>f.querySelectorAll('.fl').forEach(l=>l.classList.toggle('has',!!l.querySelector('input').value));f.addEventListener('input',fh);
f.querySelectorAll('[data-to]').forEach(b=>b.addEventListener('click',()=>go(+b.dataset.to)));
f.querySelectorAll('.chips2').forEach(g=>g.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{{
 const inp=document.getElementById(g.dataset.for);
 g.querySelectorAll('button').forEach(x=>x.classList.toggle('sel',x===b));inp.value=b.textContent==='Altro'?'':b.textContent;fh();
 if(g.dataset.for==='quando')setTimeout(()=>go(3),250);else if(b.textContent==='Altro')inp.focus();}})));
f.addEventListener('submit',e=>{{e.preventDefault();""",1)
s=s.replace("if(miss.length){{err.textContent='Manca '+miss.join(', ')+'.';return}}","if(miss.length){{go(3);err.textContent='Manca '+miss.join(', ')+'.';return}}",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 17:12 Laura/Davide: foto moderne e coerenti col testo, alt aggiornati ----
s=open('/tmp/w3/build7.py').read()
for a,b in [("Wairen alla scrivania di notte, sotto una lampada, con una lista scritta a mano","Wairen seduto a un tavolo nero con un MacBook, su fondo rosso, guarda in camera"),
 ("A sinistra una fila di persone che compra scatole grigie, a destra Wairen al banco di lavoro","Wairen in un loft luminoso, dietro di lui un sito, un'app, una telecamera e un rapporto fatti da una persona sola"),
 ("Wairen tiene una lista scritta a mano lunghissima che si srotola lungo un corridoio","Wairen mostra il telefono con la lista delle cose da fare: il sito, l'app per le prenotazioni, i video"),
 ("Wairen in poltrona mentre centinaia di scontrini gli piovono addosso","Wairen seduto tra scatole mai aperte con il cartellino del prezzo rosso e fatture per terra"),
 ("Wairen cerchia di rosso una riga della lista appesa al muro","Wairen cerchia di rosso la prima voce della lista scritta su una lavagna di vetro"),
 ("Wairen seduto a terra accanto a un cassettone impolverato, fogli del calendario sparsi","Wairen chiude un cassetto nero con dentro il foglio della lista"),
 ("Wairen porge la cornetta di un telefono rosso","Wairen su fondo rosso porge il telefono con una chiamata in arrivo")]:
    s=s.replace(a,b)
open('/tmp/w3/build7.py','w').write(s)

# ---- 17:33 controllo completo ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("<s>I video gratis</s>","<s>I tutorial in rete</s>",1)
s=s.replace('<meta property="og:image" content="img/og.jpg">','<meta property="og:image" content="https://algoran1.pages.dev/img/og.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:url" content="https://algoran1.pages.dev/">\n<meta property="og:locale" content="it_IT">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="canonical" href="https://algoran1.pages.dev/">\n<meta name="theme-color" content="#000000">',1)
import re as _re
s=_re.sub(r'(<div class="fr"><img src="img/w\d+\.webp" alt="[^"]*")( loading="lazy")?>',lambda m:m.group(1)+' width="1080" height="1920" decoding="async"'+(m.group(2) or '')+'>',s)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","footer p a{display:inline-block;padding:12px 2px}\n/* domande */",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 18:00 Davide «vai proviamo»: migliorie di design ----
s=open('/tmp/w3/build7.py').read()
import re as _re
_v=iter(['a','b','a','b','c','a','b']);_n=iter(range(1,8))
s=_re.sub(r'<section class="ch" data-p="(\w)">(<div class="amb"[^>]*></div><div class="fr">)',lambda m:f'<section class="ch" data-p="{m.group(1)}" data-v="{next(_v)}">'+m.group(2)+'',s)
s=s.replace('<body>\n','<body>\n<div id="prog" aria-hidden="true"></div>\n',1)
s=s.replace("/* domande */","""#prog{position:fixed;top:0;left:0;width:100%;height:2px;background:var(--red);transform-origin:0 50%;transform:scaleX(0);z-index:60;pointer-events:none}
.ch .cn{position:absolute;top:14px;right:18px;z-index:3;font:300 40px/1 var(--body);letter-spacing:-.04em;color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(0,0,0,.45)}
@media (min-width:900px){.ch .cn{top:auto;bottom:20px;right:22px;font-size:48px}}
@keyframes kb{from{scale:1}to{scale:1.08}}
.ch.in .fr img{animation:kb 16s ease-out forwards}
@media (max-width:899px){
.ch{padding:64px 10px 16px!important;gap:16px!important}
.ch .fr{flex:1 1 auto!important}
.ch .tx{height:38svh;display:flex;flex-direction:column;justify-content:flex-start}
.ch .tx p:not(.disp):not(.sign){font-size:16px;line-height:1.5;color:#d6d6d6;max-width:34ch}
.ch[data-v=a] .fr{position:absolute!important;inset:64px 10px 10px!important;width:auto!important;height:auto!important}
.ch[data-v=a] .fr img{object-position:50% 30%!important}
.ch[data-v=a] .fr::after{display:block!important;content:'';position:absolute;inset:0;z-index:1;background:linear-gradient(0deg,rgba(0,0,0,.95) 0,rgba(0,0,0,.78) 32%,rgba(0,0,0,.35) 52%,transparent 68%)}
.ch[data-v=a] .tx{position:absolute!important;left:28px!important;right:28px!important;top:auto!important;bottom:30px!important;height:auto;z-index:2;padding:0!important}
.ch[data-v=c] .tx{order:-1;height:auto;padding-top:8px}
.ch[data-v=c] .tx .disp{font-size:54px!important;line-height:.96}
.ch[data-v=c] .fr{order:2}
.ch[data-v=c] .tx p:not(.disp){margin-top:14px}
#tutto .tiles{grid-template-columns:1fr 1fr!important;overflow:visible!important;margin-right:0!important;padding-right:0!important;gap:10px!important}
#tutto .tile2{border-radius:18px}
#tutto .tile2 .ph{aspect-ratio:1/1}
#tutto .tile2 p{display:none}
#tutto .tile2 .tt{padding:12px 14px 14px}
#tutto .tile2 h3{font-size:16px;margin-top:6px}
}
/* domande */""",1)
old="fix.classList.toggle('on',scrollY>innerHeight*.9&&pr.top>innerHeight&&!cb);"
assert old in s
s=s.replace(old,"const ic=[...document.querySelectorAll('.ch')].some(c=>{{const r=c.getBoundingClientRect();return r.top<=4&&r.bottom>=innerHeight-4}});\n fix.classList.toggle('on',scrollY>innerHeight*.9&&pr.top>innerHeight&&!cb&&!ic);\n document.getElementById('prog').style.transform='scaleX('+Math.min(1,scrollY/(document.documentElement.scrollHeight-innerHeight))+')';",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 18:08 Davide «vai facciamolo»: capitoli sul computer, passaggi, vetrina, domande, modulo ----
s=open('/tmp/w3/build7.py').read()
import re as _re
_names=[('lavori','I lavori'),('tutto','Cosa costruisci'),('vicino','Da vicino'),('piattaforma','La piattaforma'),('sicurezza','La sicurezza'),('metodo','Il metodo'),('confronto','Il confronto'),('percorso','Il percorso'),('prenota','La chiamata'),('domande','Le domande')]
for _i,(_id,_nm) in enumerate(_names,1):
    _a=s.index(f'id="{_id}">');_b=s.index('<h2',_a)
    s=s[:_b]+f'<p class="eyb">{_nm}</p>'+s[_b:]
s=s.replace('<div id="prog" aria-hidden="true"></div>','<div id="prog" aria-hidden="true"></div>\n<div id="lb" role="dialog" aria-modal="true" aria-label="Video"><button id="lbx" type="button" aria-label="Chiudi">×</button><figure><video id="lbv" playsinline loop muted></video><figcaption id="lbc"></figcaption></figure></div>',1)
s=s.replace("/* domande */","""/* 18:08 */
.eyb{display:flex;align-items:center;gap:12px;margin:0 0 22px;font:500 12px/1 var(--body);letter-spacing:.16em;text-transform:uppercase;color:#9a9a9a}
.eyb{white-space:nowrap}
.eyb::before{content:'';width:8px;height:8px;border-radius:50%;background:var(--red);flex:none}
.eyb::after{content:'';flex:0 0 56px;height:1px;background:#3a3a3a}
.alt{border-top-color:transparent!important;border-bottom-color:transparent!important;background:linear-gradient(180deg,var(--bg) 0,var(--g1) 200px,var(--g1) calc(100% - 200px),var(--bg) 100%)!important}
.vc{cursor:pointer}
.vc .play{position:absolute;left:12px;bottom:12px;z-index:2;display:inline-flex;align-items:center;gap:8px;padding:8px 14px 8px 10px;border-radius:999px;background:rgba(10,10,10,.6);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.16);font:500 13px/1 var(--body);color:#fff}
.vc .play::before{content:'';width:0;height:0;border-left:9px solid #fff;border-top:6px solid transparent;border-bottom:6px solid transparent;margin-left:4px}
#lb{position:fixed;inset:0;z-index:80;display:none;align-items:center;justify-content:center;background:rgba(0,0,0,.92);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);padding:24px}
#lb.on{display:flex;animation:lbin .3s ease both}
@keyframes lbin{from{opacity:0}to{opacity:1}}
#lb figure{margin:0;height:min(86svh,1100px);aspect-ratio:9/16;max-width:100%;position:relative}
#lb video{width:100%;height:100%;object-fit:cover;border-radius:22px;background:#000;box-shadow:0 40px 120px rgba(0,0,0,.8)}
#lb figcaption{margin-top:12px;text-align:center;font:500 15px/1.3 var(--body);color:#ddd}
#lbx{position:absolute;top:16px;right:16px;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.2);background:rgba(20,20,20,.7);color:#fff;font:300 30px/1 var(--body);cursor:pointer;z-index:2}
#domande details[open] p{animation:fq .45s ease both}
@keyframes fq{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
#prenota{position:relative;overflow:hidden}
#prenota .form{position:static}
#prenota .form>.rv:first-child{position:relative;z-index:2}
#prenota .form>.ph{position:absolute!important;margin:0!important;border:0!important;border-radius:0!important;aspect-ratio:auto!important;z-index:0}
#prenota .form>.ph img{width:100%;height:100%;object-fit:cover}
#prenota .form>.ph::after{content:'';position:absolute;inset:0}
#prenota .wiz{background:rgba(14,14,14,.62)!important;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border-color:rgba(255,255,255,.1)!important}
@media (min-width:900px){
.ch[data-v=a] .amb{display:none}
.ch[data-v=a] .fr{inset:0 0 0 38%!important;height:100svh!important;width:auto!important;aspect-ratio:auto!important;border-radius:0!important;box-shadow:none}
.ch[data-v=a] .fr img{object-position:50% 22%}
.ch[data-v=a] .fr::after{display:block!important;background:linear-gradient(90deg,#000 0,rgba(0,0,0,.6) 18%,transparent 45%)!important}
.ch[data-v=a] .cn{bottom:32px;right:40px}
.ch[data-v=c] .fr{right:auto!important;left:max(6vw,calc((100vw - 1200px)/2));top:14svh!important;height:72svh!important}
.ch[data-v=c] .tx{left:auto!important;right:max(6vw,calc((100vw - 1200px)/2))!important;width:min(50vw,660px)!important;top:50%!important;bottom:auto!important;transform:translateY(-50%)!important}
.ch[data-v=c] .tx .disp{font-size:clamp(60px,6.6vw,108px)!important;max-width:11ch}
#domande .faq{grid-template-columns:1fr!important;gap:40px!important}
#domande .faq>div{display:grid;grid-template-columns:1fr 1fr;column-gap:56px;align-items:start}
#domande .faq>div details:nth-child(2){border-top:1px solid var(--line)}
#prenota .form{grid-template-columns:minmax(0,600px) 1fr!important}
#prenota .form>.ph{top:0;right:0;bottom:0;width:52%}
#prenota .form>.ph::after{background:linear-gradient(90deg,var(--bg) 0,rgba(0,0,0,.35) 30%,transparent 60%),linear-gradient(0deg,rgba(0,0,0,.5),transparent 30%)}
}
@media (max-width:899px){
#prenota{padding-top:0!important}
#prenota .form>.ph{display:block!important;top:0;left:0;right:0;height:72svh;width:auto!important;opacity:1!important;transform:none!important}
#prenota .form>.ph::after{background:linear-gradient(0deg,var(--bg) 0,rgba(0,0,0,.55) 35%,transparent 70%)}
#prenota .form>.rv:first-child{padding-top:52svh}
.vc .play{font-size:12px}
}
/* domande */""",1)
s=s.replace('<div class="vc">','<div class="vc"><span class="play">Guarda</span>')
s=s.replace("document.querySelectorAll('video').forEach(v=>vo.observe(v));","""document.querySelectorAll('.vc video').forEach(v=>vo.observe(v));
const lb=document.getElementById('lb'),lbv=document.getElementById('lbv'),lbc=document.getElementById('lbc');
const lbClose=()=>{{lb.classList.remove('on');lbv.pause();lbv.removeAttribute('src');lbv.load();document.body.style.overflow=''}};
document.querySelectorAll('.vc').forEach(c=>c.addEventListener('click',()=>{{const v=c.querySelector('video'),src=v.querySelector('source').src;const cap=c.parentElement.querySelector('.cap b');
 lbv.src=src;lbv.poster=v.poster;lbc.textContent=cap?cap.textContent:'';lb.classList.add('on');document.body.style.overflow='hidden';lbv.play().catch(()=>{{}});}}));
document.getElementById('lbx').addEventListener('click',lbClose);lb.addEventListener('click',e=>{{if(e.target===lb)lbClose()}});addEventListener('keydown',e=>{{if(e.key==='Escape')lbClose()}});
{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 18:18 video in loop nell'apertura (MAGI-2) ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('<div class="shade"></div></div>','<video class="hv" muted loop playsinline autoplay preload="metadata" aria-hidden="true"></video><div class="shade"></div></div>',1)
s=s.replace("/* domande */",""".hero .hv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:70% 30%;opacity:0;transition:opacity .8s ease}
.hero .hv.on{opacity:1}
.hero .card2{background:#000}
.hero picture{opacity:0;transition:opacity .6s ease}
.hero.nov picture{opacity:1}
.hero .hv{transition:none}
@media (min-width:900px){.hero .hv{inset:auto 0 0 auto;width:74%;height:auto;aspect-ratio:16/9;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 24%),linear-gradient(180deg,transparent 0,#000 20%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent 0,#000 24%),linear-gradient(180deg,transparent 0,#000 20%);mask-composite:intersect}}
@media (max-width:899px){.hero .hv,.hero picture img{object-position:50% 50%!important}.hero .card2{height:54svh!important}}
/* domande */""",1)
s=s.replace("{{const d0=document.querySelector('#domande details');","""{{const hv=document.querySelector('.hero .hv');if(hv){{const dk=matchMedia('(min-width:900px)').matches;hv.loop=false;hv.src=dk?'vid/hero-d.mp4':'vid/hero-m.mp4';hv.addEventListener('playing',()=>hv.classList.add('on'),{{once:true}});setTimeout(()=>{{if(!hv.classList.contains('on'))document.querySelector('.hero').classList.add('nov')}},2500);hv.play().catch(()=>{{}});}}}}
{{const d0=document.querySelector('#domande details');""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 18:43 Davide: niente numeri; mentre scorri si deve leggere tutto ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('<div class="stats"><div><b>5</b><span>video da film</span></div><div><b>4</b><span>caroselli</span></div><div><b>1</b><span>sito intero</span></div></div>','',1)
s=s.replace("/* domande */",""".n2,.n{display:none!important}
.sicl li{grid-template-columns:1fr!important}
#fix{transition:transform .35s ease,opacity .35s ease}
#fix.hid{transform:translateY(140%);opacity:0;pointer-events:none}
/* domande */""",1)
s=s.replace("document.getElementById('prog').style.transform=","{{const y=scrollY;fix.classList.toggle('hid',y>(window.__ly||0)+2);if(Math.abs(y-(window.__ly||0))>2)window.__ly=y;}}\n document.getElementById('prog').style.transform=",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 18:55 design telefono: capitoli che si scuriscono, velature, meno vuoti ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (max-width:899px){
:root{--pad:60px}
.head{gap:18px!important}
.eyb{color:#c9c9c9;font-size:11px;margin-bottom:16px}
.ch .fr,.ch .tx{transform-origin:50% 0;transform:scale(calc(1 - var(--k,0)*.07))!important;filter:brightness(calc(1 - var(--k,0)*.7));will-change:transform,filter}
.ch{box-shadow:0 -24px 48px rgba(0,0,0,.75)!important}
.ch[data-v=a] .fr::after{background:linear-gradient(0deg,rgba(0,0,0,.96) 0,rgba(0,0,0,.82) 28%,rgba(0,0,0,.4) 50%,transparent 66%),linear-gradient(180deg,rgba(0,0,0,.35) 0,transparent 18%)!important}
.ch .fr{box-shadow:inset 0 0 0 1px rgba(255,255,255,.06)}
.ch[data-v=b] .fr::after,.ch[data-v=c] .fr::after{display:block!important;content:'';position:absolute;inset:auto 0 0 0;height:30%;background:linear-gradient(0deg,rgba(0,0,0,.45),transparent)}
}
/* domande */""",1)
s=s.replace("document.getElementById('prog').style.transform=","""{{const cs=document.querySelectorAll('.ch');cs.forEach((c,i)=>{{const n=c.nextElementSibling;let k=0;if(n&&n.classList.contains('ch')){{const t=n.getBoundingClientRect().top;k=Math.min(1,Math.max(0,1-t/innerHeight));}}c.style.setProperty('--k',k.toFixed(3));}});}}
 document.getElementById('prog').style.transform=""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:00 scorrimento fluido su iPhone: niente filtri per fotogramma, un solo calcolo per fotogramma ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("addEventListener('scroll',onScroll,{{passive:true}});","let __rq=0;addEventListener('scroll',()=>{{if(!__rq){{__rq=1;requestAnimationFrame(()=>{{__rq=0;onScroll()}})}}}},{{passive:true}});",1)
s=s.replace("fix.classList.toggle('hid',y>(window.__ly||0)+2);if(Math.abs(y-(window.__ly||0))>2)window.__ly=y;","const d=y-(window.__ly||0);if(d>40){{fix.classList.add('hid');window.__ly=y}}else if(d<-40){{fix.classList.remove('hid');window.__ly=y}}",1)
s=s.replace("/* domande */","""@media (max-width:899px){
.ch .fr,.ch .tx{filter:none!important;opacity:calc(1 - var(--k,0)*.7);will-change:transform,opacity}
.pin b,.vc .play,#prenota .wiz{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
.pin b,.vc .play{background:rgba(10,10,10,.82)!important}
#prenota .wiz{background:rgba(14,14,14,.9)!important}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:05 il capitolo che arriva ha un bordo visibile, il testo sotto sparisce prima di essere tagliato ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (max-width:899px){
.ch .tx{opacity:calc(1 - var(--k,0)*4)}
.ch .fr{opacity:calc(1 - var(--k,0)*.8)}
.ch+.ch{border-top:1px solid rgba(255,255,255,.14);border-radius:28px 28px 0 0;box-shadow:0 -30px 60px rgba(0,0,0,.9)!important}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:15 collaudo: lo strato sotto si scurisce anche se arriva una sezione normale, e sparisce quando e coperto ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("if(n&&n.classList.contains('ch')){{","if(n){{",1)
s=s.replace("c.style.setProperty('--k',k.toFixed(3));","c.style.setProperty('--k',k.toFixed(3));",1)
s=s.replace("document.getElementById('prog').style.transform=","""{{document.querySelectorAll('.ch,.stk').forEach(c=>{{const n=c.nextElementSibling;const hide=!!n&&n.getBoundingClientRect().top<=0&&c.getBoundingClientRect().bottom<=innerHeight+2;const v=hide?'hidden':'';if(c.style.visibility!==v)c.style.visibility=v;}});}}
 document.getElementById('prog').style.transform=""",1)
s=s.replace("/* domande */","""@media (max-width:899px){
.ch+:not(.ch){border-top:1px solid rgba(255,255,255,.14);border-radius:28px 28px 0 0;box-shadow:0 -30px 60px rgba(0,0,0,.9);position:relative;z-index:2}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:30 secondo collaudo: sezione dopo i capitoli non spostata, etichette leggibili, schermi bassi ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (max-width:899px){
.ch+:not(.ch){top:0!important}
.pin b{font-size:11.5px!important}
}
@media (max-width:899px) and (max-height:700px) and (orientation:portrait){
.hero .card2{height:36svh!important;min-height:0!important;max-height:none!important}
.hero h1{font-size:30px!important}
.hero .lead{font-size:14px!important}
.hero .wrap{padding-top:14px!important}
.hero .go{margin-top:14px!important}
}
@media (max-height:500px) and (orientation:landscape){
.ch{position:relative!important;height:auto!important;min-height:100svh!important}
.ch .tx{opacity:1!important}.ch .fr{opacity:1!important}
}
@media (min-width:900px){
.nav a:not(.btn){padding:10px 6px}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:35 rete lenta: se il video non parte in tempo resta la foto e il video non parte più (niente doppia faccia) ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("setTimeout(()=>{{if(!hv.classList.contains('on'))document.querySelector('.hero').classList.add('nov')}},2500)","setTimeout(()=>{{if(!hv.classList.contains('on')){{document.querySelector('.hero').classList.add('nov');hv.pause();hv.removeAttribute('src');hv.load();hv.style.display='none'}}}},2500)",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:38 icona per la schermata Home del telefono ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('<meta name="theme-color" content="#070707">','<link rel="apple-touch-icon" href="img/icona.png">',1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:40 design da serie: titoli che si accendono, bande da cinema, vetrina stile Netflix, barrato che si disegna ----
s=open('/tmp/w3/build7.py').read()
JS=r"""
{{const hs=[...document.querySelectorAll('section h2')];
 hs.forEach(h=>{{const walk=n=>{{[...n.childNodes].forEach(c=>{{if(c.nodeType===3){{const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{{if(!t)return;if(/^\s+$/.test(t))f.appendChild(document.createTextNode(t));else{{const sp=document.createElement('span');sp.className='w';sp.textContent=t;f.appendChild(sp)}}}});c.replaceWith(f)}}else if(c.nodeType===1)walk(c)}})}};walk(h);h.__w=[...h.querySelectorAll('.w')];h.classList.add('lit')}});
 const lit=()=>{{const vh=innerHeight;hs.forEach(h=>{{const r=h.getBoundingClientRect();if(r.bottom<-50||r.top>vh+50)return;const p=Math.min(1,Math.max(0,(vh*.9-r.top)/(vh*.4)));const k=Math.ceil(p*h.__w.length);h.__w.forEach((w,i)=>w.classList.toggle('on',i<k))}})}};
 let q=0;addEventListener('scroll',()=>{{if(!q){{q=1;requestAnimationFrame(()=>{{q=0;lit()}})}}}},{{passive:true}});lit();}}
{{const c2=document.querySelector('.hero .card2');if(c2){{['t','b'].forEach(x=>{{const d=document.createElement('i');d.className='cbar cbar-'+x;c2.appendChild(d)}})}}}}
{{const rows=document.querySelectorAll('.cmp .r');const io2=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('on');io2.unobserve(e.target)}}}}),{{threshold:.7}});rows.forEach(r=>io2.observe(r));}}
{{const reel=document.getElementById('reel');if(reel){{const fs=[...reel.querySelectorAll('.vf')];const dk=matchMedia('(min-width:900px)').matches;
 vo.disconnect();
 const setCur=f=>{{fs.forEach(x=>{{const v=x.querySelector('video');const on=x===f;x.classList.toggle('cur',on);if(on){{v.preload='auto';v.play().catch(()=>{{}})}}else{{v.pause()}}}})}};
 if(dk){{fs.forEach(f=>f.addEventListener('mouseenter',()=>{{reel.classList.add('hov');setCur(f)}}));reel.addEventListener('mouseleave',()=>{{reel.classList.remove('hov');setCur(null)}});}}
 else{{reel.classList.add('mob');const pick=()=>{{const r=reel.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight){{setCur(null);return}}const cx=r.left+r.width*.4;let b=null,bd=1e9;fs.forEach(f=>{{const fr=f.getBoundingClientRect();const d=Math.abs(fr.left+fr.width/2-cx);if(d<bd){{bd=d;b=f}}}});if(!b.classList.contains('cur'))setCur(b)}};
  reel.addEventListener('scroll',()=>requestAnimationFrame(pick),{{passive:true}});addEventListener('scroll',()=>requestAnimationFrame(pick),{{passive:true}});pick();}}
}}}}
"""
s=s.replace("{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}","{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"+JS,1)
s=s.replace("/* domande */","""h2.lit .w{transition:color .35s ease}
h2.lit .w:not(.on){color:#3a3a3a!important}
h2.lit em .w:not(.on){color:#4d1013!important}
.hero .card2{position:relative;overflow:hidden}
.cbar{position:absolute;left:0;right:0;height:14%;background:#000;z-index:3;pointer-events:none;animation:cbo 1.8s cubic-bezier(.7,0,.2,1) .5s both}
.cbar-t{top:0;transform-origin:50% 0}.cbar-b{bottom:0;transform-origin:50% 100%}
@keyframes cbo{from{transform:scaleY(1)}to{transform:scaleY(0)}}
.cmp .r h3 s{text-decoration:none;position:relative;display:inline-block}
.cmp .r h3 s::after{content:'';position:absolute;left:-2px;right:-2px;top:52%;height:3px;border-radius:2px;background:var(--red);transform:scaleX(0);transform-origin:0 50%;transition:transform .8s cubic-bezier(.6,0,.2,1) .25s}
.cmp .r.on h3 s::after{transform:scaleX(1)}
.cmp .r:not(.us) p{transition:opacity .6s ease .9s}
.cmp .r.on:not(.us) p{opacity:.55}
.reel .vf{transition:opacity .45s ease,transform .45s ease}
.reel .vc video{transition:opacity .3s}
@media (min-width:900px){
.reel{overflow:visible}
.reel.hov .vf:not(.cur){opacity:.4;transform:scale(.97)}
.reel .vf.cur{transform:scale(1.07);z-index:2}
.reel .vf.cur .vc{box-shadow:0 30px 60px rgba(0,0,0,.7);border-color:rgba(255,255,255,.25)}
}
@media (max-width:899px){
.reel.mob .vf:not(.cur){opacity:.45;transform:scale(.94)}
.reel.mob .vf.cur .vc{border-color:rgba(255,255,255,.25)}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 19:45 design da serie 2: grana, profondità nei capitoli, foto a cascata, finale a tutto schermo ----
s=open('/tmp/w3/build7.py').read()
JS2=r"""
{{const chs=[...document.querySelectorAll('.ch')];const pr=document.getElementById('prenota');chs.forEach(c=>{{if(c.nextElementSibling===pr)c.classList.add('fin')}});
 const par=()=>{{const vh=innerHeight;chs.forEach(c=>{{const t=c.getBoundingClientRect().top;if(t>vh||t<-vh)return;const e=Math.min(1,Math.max(0,t/vh));c.style.setProperty('--e',e.toFixed(3))}})}};
 let q2=0;addEventListener('scroll',()=>{{if(!q2){{q2=1;requestAnimationFrame(()=>{{q2=0;par()}})}}}},{{passive:true}});par();
 document.querySelectorAll('#tutto .tile2').forEach((t,i)=>t.style.setProperty('--i',i%4));}}
"""
s=s.replace("{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}","{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"+JS2,1)
GRAIN="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E"
s=s.replace("/* domande */","""body::after{content:'';position:fixed;inset:0;z-index:55;pointer-events:none;background-image:url("GRAIN");background-size:160px;opacity:.07}
.ch .fr img{height:112%!important;translate:0 calc(var(--e,0)*-7%)}
#tutto .tile2.rv{transition-delay:calc(var(--i,0)*110ms)}
#tutto .tile2.rv:not(.in){transform:translateY(40px) scale(.96)}
.ch.fin{justify-content:flex-end!important}
.ch.fin .amb{display:none!important}
.ch.fin .fr{position:absolute!important;inset:0!important;border-radius:0!important;width:auto!important;height:auto!important;margin:0!important;z-index:0;max-width:none!important;aspect-ratio:auto!important}
.ch.fin .fr img{height:100%!important;translate:none;object-position:50% 30%!important}
.ch.fin .fr::after{display:block!important;content:'';position:absolute!important;inset:0!important;height:auto!important;background:linear-gradient(0deg,#000 0,rgba(0,0,0,.88) 32%,rgba(0,0,0,.25) 62%,rgba(0,0,0,.55) 100%)!important}
.ch.fin .tx{position:relative!important;z-index:2;height:auto!important;margin-top:auto!important;inset:auto!important;transform:none!important;max-width:none!important;background:none!important}
.ch.fin .disp{font-size:clamp(48px,12.5vw,132px)!important;line-height:.95!important;letter-spacing:-.04em}
@media (min-width:900px){.ch.fin{padding:0 var(--side) 11vh!important;display:flex!important;flex-direction:column!important}.ch.fin .tx{width:min(980px,80%)!important}}
/* domande */""".replace("GRAIN",GRAIN),1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (min-width:900px){
.ch.fin .fr{inset:0 0 0 40%!important}
.ch.fin .fr::after{background:linear-gradient(90deg,#000 0,rgba(0,0,0,.6) 28%,rgba(0,0,0,0) 60%),linear-gradient(0deg,rgba(0,0,0,.7),rgba(0,0,0,0) 40%)!important}
.ch.fin .fr img{object-position:50% 22%!important}
.ch.fin .tx{width:min(760px,56%)!important}
.ch.fin .disp{font-size:clamp(56px,7.2vw,116px)!important}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (min-width:900px){.ch.fin{padding-left:max(40px,calc((100vw - 1150px)/2))!important}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 20:05 design 3: menu che segue, domande morbide, modulo che reagisce, pulsante in vetro ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("const go=n=>{{document.querySelectorAll('.st')","const go=n=>{{pren.dataset.step=n;document.querySelectorAll('.st')",1)
JS3=r"""
{{const ls=[...document.querySelectorAll('.nav .links a')];const cur=()=>{{const e=document.elementFromPoint(innerWidth/2,innerHeight*.4);const sec=e&&e.closest('section[id],header[id]');const id=sec?sec.id:'';ls.forEach(a=>a.classList.toggle('cur',a.getAttribute('href')==='#'+id))}};
 let q3=0;addEventListener('scroll',()=>{{if(!q3){{q3=1;requestAnimationFrame(()=>{{q3=0;cur()}})}}}},{{passive:true}});setTimeout(cur,300);}}
{{document.querySelectorAll('#domande details').forEach(d=>{{const sm=d.querySelector('summary'),bd=d.querySelector('p');sm.addEventListener('click',ev=>{{ev.preventDefault();if(d.__a)return;
 if(!d.open){{d.open=true;const h=bd.offsetHeight;d.__a=bd.animate([{{height:'0px',opacity:0}},{{height:h+'px',opacity:1}}],{{duration:380,easing:'cubic-bezier(.2,.7,.2,1)'}});d.__a.onfinish=()=>{{d.__a=null}}}}
 else{{d.classList.add('closing');const h=bd.offsetHeight;d.__a=bd.animate([{{height:h+'px',opacity:1}},{{height:'0px',opacity:0}}],{{duration:300,easing:'ease-in'}});d.__a.onfinish=()=>{{d.open=false;d.classList.remove('closing');d.__a=null}}}}}})}});}}
"""
s=s.replace("{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}","{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"+JS3,1)
s=s.replace("/* domande */","""@media (min-width:900px){
.nav .links a{position:relative}
.nav .links a::after{content:'';position:absolute;left:6px;right:6px;bottom:2px;height:2px;border-radius:2px;background:var(--red);transform:scaleX(0);transition:transform .4s cubic-bezier(.6,0,.2,1)}
.nav .links a.cur{color:#fff}
.nav .links a.cur::after{transform:scaleX(1)}
}
#domande details p{overflow:hidden}
#domande details[open] p{animation:none}
#domande summary::after{content:"+"!important;transition:transform .35s cubic-bezier(.6,0,.2,1);transform-origin:50% 50%;display:inline-block;width:20px;text-align:center}
#domande details[open]:not(.closing) summary::after{transform:rotate(45deg)}
#prenota .form>.ph img{transition:scale 1.4s cubic-bezier(.2,.7,.2,1);scale:1}
#prenota[data-step="2"] .form>.ph img{scale:1.07}
#prenota[data-step="3"] .form>.ph img{scale:1.14}
#ok{animation:okin .8s cubic-bezier(.2,.7,.2,1) both}
#ok strong{animation:okin .8s cubic-bezier(.2,.7,.2,1) .15s both}
#ok strong::before{content:'';display:block;width:44px;height:44px;margin-bottom:18px;border-radius:50%;background:var(--red) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='white' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/24px no-repeat;animation:okc .6s cubic-bezier(.3,1.6,.5,1) .35s both}
@keyframes okin{from{opacity:0;transform:translateY(18px) scale(.98)}to{opacity:1;transform:none}}
@keyframes okc{from{transform:scale(0)}to{transform:scale(1)}}
@media (max-width:899px){
#fix{background:rgba(12,12,12,.9)!important;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(215,20,30,.9)!important;color:#fff!important;box-shadow:0 10px 30px rgba(0,0,0,.6),inset 0 0 0 1px rgba(255,255,255,.04)!important}
#fix::before{content:'';width:8px;height:8px;border-radius:50%;background:var(--red);margin-right:10px;flex:none}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 20:10 pulsante fisso: i capitoli nascosti sotto le sezioni non lo bloccano più ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("const ic=[...document.querySelectorAll('.ch')].some(c=>{{const r=c.getBoundingClientRect();return r.top<=4&&r.bottom>=innerHeight-4}});","const __c=document.elementFromPoint(innerWidth/2,innerHeight/2);const ic=!!(__c&&__c.closest('.ch'));",1)
s=s.replace("const cb=[...document.querySelectorAll('.ch .btn')].some(b=>{{const r=b.getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}});","const cb=[...document.querySelectorAll('.ch .btn')].some(b=>{{const r=b.getBoundingClientRect();if(!(r.top<innerHeight&&r.bottom>0))return false;const e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!e&&b.contains(e)}});",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 20:50 vetrina: cartone animato (episodio 1) e 6 caroselli nuovi ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("""    ('telefonata', "La telefonata che vende", "Cortometraggio · 91 s", "Wairen al telefono in un ufficio anni Ottanta, i colleghi lo guardano"),
]""","""    ('telefonata', "La telefonata che vende", "Cortometraggio · 91 s", "Wairen al telefono in un ufficio anni Ottanta, i colleghi lo guardano"),
    ('cartone', "Il colloquio", "Serie a cartoni · episodio 1 · 46 s", "Wairen a cartone animato in un ufficio di vetro, il capo e i colleghi lo guardano stupiti"),
]""",1)
s=s.replace("""    ('c4', "Notizia: l'IA regalata a 400 persone", "Wairen in un'aula piena di pacchi regalo, titolo Hanno regalato l'IA a 400 persone"),
]""","""    ('c4', "Notizia: l'IA regalata a 400 persone", "Wairen in un'aula piena di pacchi regalo, titolo Hanno regalato l'IA a 400 persone"),
    ('c10', "Tutorial: prima le foto, poi il video", "Wairen seduto su una sedia da regista, titolo 13 foto uguale 1 clip"),
    ('c5', "Tutorial: da foto a cartone animato", "Wairen vero accanto alla sua versione a cartone animato"),
    ('c6', "Tutorial: cambiagli posto in una frase", "Wairen su un tetto mentre lo sfondo si strappa e appare un teatro"),
    ('c7', "Trucco: insegnalo una volta", "Wairen con un quaderno rosso in mano, titolo Insegnalo una volta"),
    ('c8', "Notizia: la tua IA ha un'email", "Wairen con una lettera rossa davanti alle cassette della posta"),
    ('c9', "Trucco: la logica inversa", "Wairen seduto con un microfono rosso, titolo Logica inversa"),
]""",1)
s=s.replace("5 video · scorri","6 video · scorri",1).replace("4 caroselli · scorri","10 caroselli · scorri",1)
s=s.replace("#lavori .cars{grid-template-columns:repeat(4,70%)","#lavori .cars{grid-template-columns:repeat(10,70%)",1)
s=s.replace(".reel{display:grid;grid-template-columns:repeat(5,1fr)",".reel{display:grid;grid-template-columns:repeat(6,1fr)",1)
s=s.replace(" .reel{grid-template-columns:repeat(5,64%)"," .reel{grid-template-columns:repeat(6,64%)",1)
s=s.replace(".cars{display:grid;grid-template-columns:repeat(4,1fr)",".cars{display:grid;grid-template-columns:repeat(5,1fr)",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 20:55 usabilità e conversione: menu telefono, barre di scorrimento, modulo che ricorda, pulsanti al modulo ----
s=open('/tmp/w3/build7.py').read()
JS4=r"""
{{const nw=document.querySelector('.nav .wrap');const mb=document.createElement('button');mb.className='mbtn';mb.type='button';mb.setAttribute('aria-label','Apri il menu');mb.setAttribute('aria-expanded','false');mb.innerHTML='<i></i><i></i>';nw.appendChild(mb);
 const mm=document.createElement('div');mm.id='mm';mm.setAttribute('aria-hidden','true');const ul=document.querySelector('.nav .links').cloneNode(true);ul.className='mml';mm.appendChild(ul);const mbk=document.querySelector('.nav .btn').cloneNode(true);mbk.classList.add('mmb');mm.appendChild(mbk);document.body.appendChild(mm);
 const tg=o=>{{document.body.classList.toggle('mopen',o);mb.setAttribute('aria-expanded',o);mm.setAttribute('aria-hidden',!o);document.body.style.overflow=o?'hidden':''}};
 mb.addEventListener('click',()=>tg(!document.body.classList.contains('mopen')));mm.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>tg(false)));addEventListener('keydown',e=>{{if(e.key==='Escape')tg(false)}});}}
{{document.querySelectorAll('#reel,#lavori .cars,#tutto .tiles,.vrow,.ptiles').forEach(r=>{{const b=document.createElement('div');b.className='sbar';b.innerHTML='<i></i>';r.after(b);const up=()=>{{const sw=r.scrollWidth,cw=r.clientWidth;if(sw<=cw+4){{b.style.display='none';return}}b.style.display='';const w=cw/sw;const x=r.scrollLeft/(sw-cw)*(1-w);b.firstChild.style.width=(w*100)+'%';b.firstChild.style.transform='translateX('+(x/w*100)+'%)'}};r.addEventListener('scroll',()=>requestAnimationFrame(up),{{passive:true}});addEventListener('resize',up);up();setTimeout(up,1500)}});}}
{{const K='wairen-modulo';const ids=['nome','tel','mail'];
 let done=false;const save=()=>{{if(done)return;try{{const d={{}};f.querySelectorAll('input[id]').forEach(i=>{{if(i.type==='checkbox')d[i.id]=i.checked;else d[i.id]=i.value}});d.__s=+(pren.dataset.step||1);localStorage.setItem(K,JSON.stringify(d))}}catch(e){{}}}};
 try{{const d=JSON.parse(localStorage.getItem(K)||'null');if(d){{f.querySelectorAll('input[id]').forEach(i=>{{if(!(i.id in d))return;if(i.type==='checkbox')i.checked=!!d[i.id];else i.value=d[i.id]}});
  f.querySelectorAll('.chips2').forEach(g=>{{const v=(document.getElementById(g.dataset.for)||{{}}).value;g.querySelectorAll('button').forEach(b=>b.classList.toggle('sel',!!v&&b.textContent===v))}});fh();if(d.__s>1&&d.__s<=3)go(d.__s);}}}}catch(e){{}}
 f.addEventListener('input',save);f.addEventListener('change',save);f.addEventListener('click',()=>setTimeout(save,300));
 f.addEventListener('submit',()=>setTimeout(()=>{{if(document.getElementById('ok').style.display==='block'){{done=true;try{{localStorage.removeItem(K)}}catch(e){{}}}}}},50));}}
{{const fq=document.querySelector('#domande .faq');if(fq){{const p=document.createElement('p');p.className='faqcta';const a=document.querySelector('.nav .btn').cloneNode(true);p.appendChild(a);fq.appendChild(p)}}}}
{{const toForm=e=>{{if(innerWidth>=900)return;const w=document.querySelector('#prenota .wiz')||document.getElementById('f');if(!w)return;e.preventDefault();document.body.classList.remove('mopen');document.body.style.overflow='';const y=w.getBoundingClientRect().top+scrollY-100;scrollTo({{top:y,behavior:'smooth'}})}};
 document.addEventListener('click',e=>{{const a=e.target.closest('a[href="#prenota"]');if(a)toForm(e)}});}}
"""
s=s.replace("{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}","{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}setTimeout(()=>{{"+JS4+"}},0);",1)
s=s.replace("/* domande */",""".mbtn{display:none}
#mm{display:none}
@media (max-width:899px){
.mbtn{display:flex;flex-direction:column;justify-content:center;gap:6px;width:44px;height:44px;margin-right:-6px;background:none;border:0;cursor:pointer;padding:0 10px}
.mbtn i{display:block;height:2px;border-radius:2px;background:#fff;transition:transform .35s cubic-bezier(.6,0,.2,1)}
.mbtn i:last-child{width:60%;margin-left:auto;background:var(--red)}
.mopen .mbtn i:first-child{transform:translateY(4px) rotate(45deg)}
.mopen .mbtn i:last-child{width:100%;background:#fff;transform:translateY(-4px) rotate(-45deg)}
#mm{display:flex;flex-direction:column;justify-content:center;position:fixed;inset:0;z-index:49;background:rgba(5,5,5,.97);padding:96px 28px 40px;opacity:0;pointer-events:none;transition:opacity .35s ease}
.mopen #mm{opacity:1;pointer-events:auto}
.mml{list-style:none;display:flex;flex-direction:column;gap:6px}
.mml a{display:block;padding:12px 0;font:600 34px/1.1 var(--disp);letter-spacing:-.03em;color:#fff;text-decoration:none;transform:translateY(16px);opacity:0;transition:transform .5s cubic-bezier(.2,.7,.2,1),opacity .5s ease}
.mopen .mml a{transform:none;opacity:1}
.mopen .mml li:nth-child(2) a{transition-delay:.05s}.mopen .mml li:nth-child(3) a{transition-delay:.1s}.mopen .mml li:nth-child(4) a{transition-delay:.15s}.mopen .mml li:nth-child(5) a{transition-delay:.2s}
.mml a::before{content:'';display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--red);margin:0 14px 6px 0;vertical-align:middle}
#mm .mmb{display:flex!important;margin-top:36px;justify-content:center}
.mopen #fix{opacity:0;pointer-events:none}
.sbar{height:2px;margin-top:18px;background:rgba(255,255,255,.1);border-radius:2px;overflow:hidden;margin-right:var(--side)}
.sbar i{display:block;height:100%;background:var(--red);border-radius:2px;transition:width .2s}
}
@media (min-width:900px){.sbar{display:none!important}}
.faqcta{margin-top:40px;display:flex}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# ---- 21:00 statistiche Cloudflare Web Analytics (senza cookie). Il token è pubblico per natura ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("</body>","""<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "d5ba9aa43d384c8c8c63fec3ffe3eafb"}}'></script>
</body>""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:05 bug telefono: 6° video andava a capo (5 colonne), primo video tagliato, testo sopra il menu ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('content="width=device-width, initial-scale=1"','content="width=device-width, initial-scale=1, viewport-fit=cover"',1)
s=s.replace(" .reel{grid-template-columns:repeat(5,72%)}"," .reel{grid-template-columns:repeat(6,72%)}",1)
s=s.replace("/* domande */","""@media (max-width:899px){
 .reel,#lavori .cars,.tiles,.vrow,.ptiles{margin-left:calc(var(--side)*-1);padding-left:var(--side);scroll-padding-left:var(--side)}
 .reel.mob .vf:not(.cur){transform:scale(.94);transform-origin:50% 50%}
 body::before{content:"";position:fixed;left:0;right:0;top:0;height:calc(env(safe-area-inset-top,0px) + 30px);background:linear-gradient(#0a0a0a 55%,rgba(10,10,10,0));z-index:49;pointer-events:none}
 #prog{z-index:51;top:env(safe-area-inset-top,0px)}
 .nav{top:calc(env(safe-area-inset-top,0px) + 10px)}
 .hero{margin-top:env(safe-area-inset-top,0px)}
 #mm{padding-top:calc(96px + env(safe-area-inset-top,0px))}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:08 scorrimento più leggero: prima tutte le letture, poi tutte le scritture (niente ricalcoli forzati) ----
s=open('/tmp/w3/build7.py').read()
L=s.split('\n')
def find(pre):
    for i,l in enumerate(L):
        if l.startswith(pre): return i
    raise SystemExit('manca '+pre)
i=find(" {{const cs=document.querySelectorAll('.ch');cs.forEach((c,i)=>")
j=find(" {{document.querySelectorAll('.ch,.stk').forEach(c=>")
L[i]=""" {{const W=window.__LY;if(W){{W.forEach(([c,r,nt])=>{{if(c.classList.contains('ch')){{const k=nt===null?0:Math.min(1,Math.max(0,1-nt/__vh));const ks=k.toFixed(3);if(c.__k!==ks){{c.__k=ks;c.style.setProperty('--k',ks)}}if(r.top<=__vh&&r.top>=-__vh){{const es=Math.min(1,Math.max(0,r.top/__vh)).toFixed(3);if(c.__e!==es){{c.__e=es;c.style.setProperty('--e',es)}}}}}}const v=(nt!==null&&nt<=0&&r.bottom<=__vh+2)?'hidden':'';if(c.style.visibility!==v)c.style.visibility=v;}})}}}}"""
L[j]=""
k=find("const onScroll=()=>{{")
L[k]=L[k].replace("const onScroll=()=>{{","const __LS=[...document.querySelectorAll('.ch,.stk')];let __vh=innerHeight;const onScroll=()=>{{__vh=innerHeight;window.__LY=__LS.map(c=>{{const n=c.nextElementSibling;return [c,c.getBoundingClientRect(),n?n.getBoundingClientRect().top:null]}});",1)
p=find(" const par=()=>{{")
L[p]=" const par=()=>{{}};"
q=find(" let q2=0;addEventListener('scroll'")
L[q]=L[q].replace("let q2=0;addEventListener('scroll',()=>{{if(!q2){{q2=1;requestAnimationFrame(()=>{{q2=0;par()}})}}}},{{passive:true}});par();","",1)
c=find("{{const ls=[...document.querySelectorAll('.nav .links a')];const cur=()=>{{")
L[c]=L[c].replace("const cur=()=>{{","const cur=()=>{{if(innerWidth<900)return;",1)
s='\n'.join(L)
# telefono: niente vetro sfocato (costa molto a ogni fotogramma) e niente grana fissa a tutto schermo
s=s.replace("/* domande */","""@media (max-width:899px){
 .nav,.nav.on,#fix,.pin b,.vc .play,#prenota .wiz,#mm{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
 .nav{background:#0e0e0e!important}
 #fix{background:rgba(12,12,12,.96)!important}
 body::after{display:none}

}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:10 immagini decodificate fuori dal disegno ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('loading="lazy"','loading="lazy" decoding="async"')
open('/tmp/w3/build7.py','w').write(s)

# ---- 21:40 pacchetto serie TV: caroselli sfogliabili, barra «Prossimo», titoli di coda, striscia, rosso scuro ----
s=open('/tmp/w3/build7.py').read()
L=s.split('\n')
def find(pre):
    for i,l in enumerate(L):
        if pre in l: return i
    raise SystemExit('manca '+pre)
k=find("const __LS=[...document.querySelectorAll('.ch,.stk')];")
L[k]=L[k].replace("const __LS=","const __NT=[...document.querySelectorAll('section[id]')].filter(x=>x.querySelector('.eyb'));const __LS=",1).replace("window.__LY=__LS.map(","window.__NXT=__NT.map(x=>x.getBoundingClientRect().top);window.__LY=__LS.map(",1)
w=find("const W=window.__LY;if(W)")
L[w]=L[w]+" if(window.__nxu)window.__nxu(window.__NXT);"
s='\n'.join(L)
# striscia che scorre
MQW=['Video','App','Gestionali','Siti','Caroselli','Pubblicità','Ricerche','Foto']
mq='<div class="mq" aria-hidden="true"><div class="mqi">'+''.join(f'<span>{w}</span><i></i>' for w in MQW*4)+'</div></div>'
s=s.replace('<section class="alt stk" id="tutto">','<section class="alt stk" id="tutto">\n '+mq,1)
s=s.replace('<section class="alt stk" id="metodo">','<section class="alt stk" id="metodo">\n '+mq,1)
# titoli di coda
coda=('<section id="coda" aria-label="Titoli di coda"><div class="cr">'
 '<p class="crt">wairen<span>.</span></p><dl>'
 +''.join(f'<div style="--d:{i*0.22+0.3:.2f}s"><dt>{a}</dt><dd>{b}</dd></div>' for i,(a,b) in enumerate([('Regia','Wairen'),('Voce','Wairen'),('Montaggio','Wairen'),('Foto e caroselli','Wairen'),('Questo sito','Wairen'),('Costruito con',"l'intelligenza artificiale")]))
 +'</dl><p class="crf" style="--d:1.8s">Il prossimo episodio <em>lo costruisci tu.</em></p>'
 '<p class="crb" style="--d:2.1s"><a class="btn" href="#prenota">Prenota la chiamata</a></p></div></section>\n')
s=s.replace('<footer',coda+'<footer',1)
s=s.replace("/* domande */","""/* serie TV */
.cars figure{cursor:pointer}
.cars figure .ph{position:relative}
.cars figure .ph::after{content:'Sfoglia';position:absolute;left:12px;bottom:12px;padding:7px 14px 7px 30px;border-radius:999px;background:rgba(8,8,8,.82);border:1px solid rgba(255,255,255,.18);color:#fff;font:600 12px/1 var(--body);letter-spacing:.04em}
.cars figure .ph::before{content:'';position:absolute;left:24px;bottom:22.5px;z-index:1;width:0;height:0;border-left:7px solid var(--red);border-top:4.5px solid transparent;border-bottom:4.5px solid transparent}
.cars figure .ph img{transition:transform .6s cubic-bezier(.2,.7,.2,1)}
@media (hover:hover){.cars figure:hover .ph img{transform:scale(1.04)}}
#cv{position:fixed;inset:0;z-index:90;background:#050505;display:flex;flex-direction:column;opacity:0;visibility:hidden;transition:opacity .35s ease,visibility 0s .35s}
#cv.on{opacity:1;visibility:visible;transition:opacity .35s ease}
#cv .cvh{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:calc(env(safe-area-inset-top,0px) + 18px) 24px 12px}
#cv .cvh small{display:block;color:var(--red);font:600 11px/1 var(--body);letter-spacing:.18em;text-transform:uppercase}
#cv .cvh b{display:block;color:#fff;font:600 clamp(18px,2.2vw,26px)/1.15 var(--disp);margin-top:6px;letter-spacing:-.01em}
#cv .cvx{flex:none;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:transparent;color:#fff;font-size:24px;line-height:1;cursor:pointer}
#cv .cvw{position:relative;flex:1;min-height:0;display:flex}
#cv .cvt{flex:1;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior:contain}
#cv .cvt::-webkit-scrollbar{display:none}
#cv .cvs{flex:0 0 100%;scroll-snap-align:center;scroll-snap-stop:always;display:flex;align-items:center;justify-content:center;padding:6px 16px;min-height:0}
#cv .cvs img,#cv .cvs video{display:block;max-width:100%;max-height:100%;width:auto;height:auto;aspect-ratio:4/5;object-fit:contain;border-radius:14px;background:#111;box-shadow:0 30px 80px rgba(0,0,0,.6)}
#cv .cvs video{height:100%}
#cv .cvp,#cv .cvn{position:absolute;top:50%;translate:0 -50%;width:52px;height:52px;border-radius:50%;border:1px solid rgba(255,255,255,.2);background:rgba(10,10,10,.85);color:#fff;font-size:26px;line-height:1;cursor:pointer;z-index:2}
#cv .cvp{left:24px}#cv .cvn{right:24px}
#cv .cvp[disabled],#cv .cvn[disabled]{opacity:.25;cursor:default}
#cv .cvf{display:flex;align-items:center;gap:18px;padding:12px 24px calc(env(safe-area-inset-bottom,0px) + 18px)}
#cv .cvc{flex:none;color:#fff;font:600 13px/1 var(--body);letter-spacing:.08em;min-width:48px}
#cv .cvr{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:3px}
#cv .cvr::-webkit-scrollbar{display:none}
#cv .cvr button{flex:none;width:52px;aspect-ratio:4/5;padding:0;border:0;border-radius:6px;overflow:hidden;background:#111;opacity:.45;cursor:pointer;outline:2px solid transparent;outline-offset:1px;transition:opacity .25s,outline-color .25s}
#cv .cvr button img{width:100%;height:100%;object-fit:cover;display:block}
#cv .cvr button.on{opacity:1;outline-color:var(--red)}
@media (max-width:899px){#cv .cvp,#cv .cvn{display:none}#cv .cvh{padding-left:18px;padding-right:14px}#cv .cvs{padding:4px 12px}#cv .cvf{padding-left:18px;padding-right:18px}#cv .cvr button{width:40px}}
#nx{position:fixed;left:24px;bottom:24px;z-index:52;display:flex;align-items:center;gap:12px;padding:12px 18px 14px 14px;border-radius:14px;background:rgba(10,10,10,.92);border:1px solid rgba(255,255,255,.12);color:#fff;text-decoration:none;overflow:hidden;opacity:0;transform:translateY(12px);pointer-events:none;transition:opacity .35s ease,transform .35s ease;min-width:220px}
#nx.on{opacity:1;transform:none;pointer-events:auto}
#nx::before{content:'';flex:none;width:30px;height:30px;border-radius:50%;background:var(--red) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M3 2l5 3-5 3z' fill='%23fff'/%3E%3C/svg%3E") 55% 50%/12px no-repeat}
#nx small{display:block;color:#9a9a9a;font:600 10.5px/1 var(--body);letter-spacing:.18em;text-transform:uppercase}
#nx b{display:block;font:600 16px/1.2 var(--disp);margin-top:5px}
#nx i{position:absolute;left:0;bottom:0;height:3px;width:100%;background:var(--red);transform-origin:0 50%;transform:scaleX(var(--p,0))}
@media (max-width:899px){
 #nx{left:50%;bottom:auto;top:calc(env(safe-area-inset-top,0px) + 70px);transform:translate(-50%,-8px);min-width:0;padding:8px 14px 9px 9px;gap:8px;border-radius:999px}
 #nx.on{transform:translate(-50%,0)}
 #nx::before{width:20px;height:20px;background-size:9px}
 #nx span{display:flex;align-items:baseline;gap:6px;white-space:nowrap}
 #nx small{font-size:9.5px}#nx b{font-size:13px;margin:0}
 body.mopen #nx,body.cvopen #nx{opacity:0;pointer-events:none}
}
.mq{overflow:hidden;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:20px 0;margin:0 0 clamp(56px,8vw,96px)}
.mqi{display:flex;align-items:center;gap:28px;width:max-content;animation:mqm 48s linear infinite!important}
.mq span{font:600 clamp(24px,3.4vw,46px)/1 var(--disp);letter-spacing:-.02em;text-transform:uppercase;color:#f4f4f4;white-space:nowrap}
.mq span:nth-of-type(even){color:transparent;-webkit-text-stroke:1px rgba(255,255,255,.4)}
.mq i{flex:none;width:10px;height:10px;border-radius:50%;background:var(--red)}
@keyframes mqm{to{transform:translateX(-50%)}}
#coda{position:relative;z-index:2;background:#050505;padding:20vh 24px 18vh;text-align:center;overflow:hidden;border-top:1px solid var(--line)}
#coda .cr{max-width:620px;margin:0 auto}
#coda .cr>*,#coda dl>div{opacity:0;transform:translateY(70px);transition:opacity 1.2s ease var(--d,0s),transform 1.8s cubic-bezier(.16,.8,.2,1) var(--d,0s)!important}
#coda.on .cr>*,#coda.on dl>div{opacity:1;transform:none}
#coda .crt{font:600 clamp(44px,7vw,88px)/1 var(--disp);letter-spacing:-.04em;color:#fff;margin:0 0 56px}
#coda .crt span{color:var(--red)}
#coda dl{margin:0 0 64px;opacity:1!important;transform:none!important}
#coda dl>div{display:grid;grid-template-columns:1fr 1fr;gap:28px;padding:11px 0}
#coda dt{text-align:right;color:#8c8c8c;font:600 11.5px/1.9 var(--body);letter-spacing:.2em;text-transform:uppercase}
#coda dd{text-align:left;margin:0;color:#fff;font:500 clamp(17px,1.8vw,22px)/1.3 var(--disp)}
#coda .crf{font:400 clamp(30px,4.6vw,56px)/1.05 var(--disp);letter-spacing:-.03em;color:#fff;margin:0 0 36px}
#coda .crf em{font-style:normal;color:var(--red)}
#percorso.alt,#prenota{background:linear-gradient(180deg,#070707 0,#1a0405 220px,#1a0405 calc(100% - 220px),#070707 100%)!important}
#percorso.alt::before,#prenota::before{content:'';position:absolute;inset:0;pointer-events:none;background:radial-gradient(60% 45% at 80% 30%,rgba(215,20,30,.16),transparent 70%)}
#percorso{position:relative}
#percorso>.wrap,#prenota>.wrap{position:relative;z-index:1}
#prenota{--bg:#1a0405}
#percorso .box,#prenota .wiz{border-color:rgba(215,20,30,.35)!important}
/* domande */""",1)
s=s.replace("{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}","""{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}
{{const CS=__JSON__;const K=['c1','c2','c3','c4','c10','c5','c6','c7','c8','c9'];
 const cv=document.createElement('div');cv.id='cv';cv.setAttribute('role','dialog');cv.setAttribute('aria-modal','true');cv.setAttribute('aria-label','Carosello');
 cv.innerHTML='<div class="cvh"><div><small>Carosello</small><b></b></div><button class="cvx" type="button" aria-label="Chiudi">\\u00d7</button></div><div class="cvw"><div class="cvt"></div><button class="cvp" type="button" aria-label="Slide precedente">\\u2039</button><button class="cvn" type="button" aria-label="Slide successiva">\\u203a</button></div><div class="cvf"><span class="cvc"></span><div class="cvr"></div></div>';
 document.body.appendChild(cv);
 const T=cv.querySelector('.cvt'),R=cv.querySelector('.cvr'),C=cv.querySelector('.cvc'),P=cv.querySelector('.cvp'),N=cv.querySelector('.cvn');let n=0,cur=-1,last=null;
 const go=i=>{{i=Math.max(0,Math.min(n-1,i));T.scrollTo({{left:i*T.clientWidth,behavior:'smooth'}})}};
 const mark=()=>{{const i=Math.round(T.scrollLeft/Math.max(1,T.clientWidth));if(i===cur)return;cur=i;C.textContent=(i+1)+' / '+n;P.disabled=i<=0;N.disabled=i>=n-1;
  [...R.children].forEach((b,j)=>{{b.classList.toggle('on',j===i);if(j===i)b.scrollIntoView({{block:'nearest',inline:'nearest'}})}});
  [...T.children].forEach((x,j)=>{{const v=x.querySelector('video');if(v){{if(j===i){{v.play().catch(()=>{{}})}}else v.pause()}}}})}};
 let q=0;T.addEventListener('scroll',()=>{{if(!q){{q=1;requestAnimationFrame(()=>{{q=0;mark()}})}}}},{{passive:true}});
 const open=(k,title,from)=>{{const L=CS[k];if(!L)return;last=from;n=L.length;cur=-1;cv.querySelector('.cvh b').textContent=title;
  T.innerHTML=L.map(([x,t])=>'<div class="cvs">'+(t==='v'?'<video muted loop playsinline preload="metadata" poster="car/'+k+'/'+x+'.webp" src="car/'+k+'/'+x+'.mp4"></video>':'<img src="car/'+k+'/'+x+'.webp" width="720" height="900" alt="Slide '+x+' di '+n+'"'+(x>2?' loading="lazy"':'')+'>')+'</div>').join('');
  R.innerHTML=L.map(([x],j)=>'<button type="button" aria-label="Vai alla slide '+(j+1)+'"><img src="car/'+k+'/'+x+'.webp" alt="" loading="lazy"></button>').join('');
  [...R.children].forEach((b,j)=>b.addEventListener('click',()=>go(j)));
  T.scrollLeft=0;cv.classList.add('on');document.body.classList.add('cvopen');document.body.style.overflow='hidden';requestAnimationFrame(mark);setTimeout(()=>cv.querySelector('.cvx').focus({{preventScroll:true}}),50)}};
 const close=()=>{{if(!cv.classList.contains('on'))return;cv.classList.remove('on');document.body.classList.remove('cvopen');document.body.style.overflow='';T.querySelectorAll('video').forEach(v=>v.pause());setTimeout(()=>{{if(!cv.classList.contains('on')){{T.innerHTML='';R.innerHTML=''}}}},400);if(last)last.focus({{preventScroll:true}})}};
 cv.querySelector('.cvx').addEventListener('click',close);P.addEventListener('click',()=>go(cur-1));N.addEventListener('click',()=>go(cur+1));
 addEventListener('keydown',e=>{{if(!cv.classList.contains('on'))return;if(e.key==='Escape')close();else if(e.key==='ArrowRight'){{e.preventDefault();go(cur+1)}}else if(e.key==='ArrowLeft'){{e.preventDefault();go(cur-1)}}}});
 addEventListener('resize',()=>{{if(cv.classList.contains('on'))T.scrollLeft=cur*T.clientWidth}});
 document.querySelectorAll('#lavori .cars figure').forEach((f,i)=>{{f.tabIndex=0;f.setAttribute('role','button');const t=(f.querySelector('figcaption')||{{}}).textContent||'Carosello';f.setAttribute('aria-label','Sfoglia il carosello: '+t);
  f.addEventListener('click',()=>open(K[i],t,f));f.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();open(K[i],t,f)}}}})}});}}
{{const nx=document.createElement('a');nx.id='nx';nx.innerHTML='<span><small>Prossimo</small><b></b></span><i></i>';document.body.appendChild(nx);
 const ts=[...document.querySelectorAll('section[id]')].filter(x=>x.querySelector('.eyb'));const lab=ts.map(x=>x.querySelector('.eyb').textContent.trim());let sh=-2,lp='';
 window.__nxu=T=>{{if(!T)return;const vh=innerHeight;let j=-1;if(scrollY>vh*.8){{for(let i=0;i<T.length;i++){{if(T[i]>vh*.35&&T[i]<=vh*1.15){{j=i;break}}}}}}
  if(j!==sh){{sh=j;if(j<0)nx.classList.remove('on');else{{nx.querySelector('b').textContent=lab[j];nx.href='#'+ts[j].id;nx.classList.add('on')}}}}
  if(j>=0){{const p=Math.min(1,Math.max(0,1-(T[j]-vh*.35)/(vh*.8))).toFixed(2);if(p!==lp){{lp=p;nx.style.setProperty('--p',p)}}}}}};
 if(window.__NXT)window.__nxu(window.__NXT);}}
{{const cd=document.getElementById('coda');if(cd){{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{cd.classList.add('on');io.disconnect()}}}}),{{threshold:.25}});io.observe(cd)}}}}""".replace('__JSON__','{{"c1":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]],"c2":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"]],"c3":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]],"c4":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]],"c10":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]],"c5":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"v"],[7,"i"]],"c6":[[1,"i"],[2,"v"],[3,"i"],[4,"i"],[5,"v"],[6,"v"],[7,"v"],[8,"i"]],"c7":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"]],"c8":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]],"c9":[[1,"i"],[2,"i"],[3,"i"],[4,"i"],[5,"i"],[6,"i"],[7,"i"],[8,"i"]]}}'),1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 21:50 ordine: stessa colonna a sinistra per tutto, titoli di sezione tutti uguali, testi introduttivi uguali ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""/* ordine */
:root{--G:max(24px,calc((100vw - 1200px)/2 + 24px))}
@media (min-width:900px){
 .ch .tx{left:var(--G)!important}
 .ch .fr{right:var(--G)!important}
 .ch[data-v=c] .fr{left:var(--G)!important;right:auto!important}
 .ch[data-v=c] .tx{right:var(--G)!important;left:auto!important}
 .ch.fin{padding-left:var(--G)!important}
 .head{display:block!important}
 .head h2{margin-top:0}
 .head>.mu,.head>p.mu{margin-top:24px}
 .head>.mu,section:not(.hero) .lead{font-size:18px!important;line-height:29px!important;max-width:620px!important}
}
@media (max-width:899px){
 .head>.mu,section:not(.hero) .lead{font-size:16px!important;line-height:25px!important;max-width:none!important}
 .head>.mu{margin-top:14px}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (min-width:900px){.ch .tx p:not(.disp):not(.sign){font-size:18px;line-height:29px}}
@media (max-width:899px){.ch .tx p:not(.disp):not(.sign){font-size:16px;line-height:25px}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 21:55 telefono: «Prossimo» dentro la barra del menu, così non copre mai titoli e pulsanti ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (max-width:899px){
 #nx{top:calc(env(safe-area-inset-top,0px) + 10px)!important;height:50px;left:50%!important;transform:translate(-50%,0)!important;background:none!important;border:0!important;border-radius:0!important;padding:0 4px!important;gap:7px!important;z-index:52;max-width:calc(100vw - 190px);opacity:0}
 #nx.on{opacity:1}
 #nx span{flex-direction:column;align-items:flex-start;gap:3px!important}
 #nx small{font-size:8.5px!important;letter-spacing:.16em}
 #nx b{font-size:12.5px!important;overflow:hidden;text-overflow:ellipsis;max-width:120px}
 #nx::before{width:18px!important;height:18px!important}
 #nx i{bottom:9px;height:2px;left:29px;width:calc(100% - 33px)}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:00 scritte più grandi (Apple: testo 17 pt, minimo 11; Lighthouse: almeno 12 px) ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""/* misure testo */
@media (max-width:899px){
 section p,section li,.faq p{font-size:17px;line-height:27px}
 .head>.mu,section:not(.hero) .lead,.ch .tx p:not(.disp):not(.sign){font-size:17px!important;line-height:27px!important}
 figcaption,.cap span,p.small,.pt p,.vt p,.tt p,.step p,.cmp .r p,.sicl p,.incl li,.pnote,.nums span,.chips2 button,#prenota label,#prenota input,#prenota textarea{font-size:15px!important;line-height:22px!important}
 .eyb,.tag,.pin b,#coda dt,.cvh small,.n2{font-size:12px!important}
 .btn,button.btn,a.btn{font-size:16px!important}
 .hero .lead{font-size:16px!important;line-height:24px!important}
 footer p,footer a,footer span{font-size:13px!important;line-height:20px!important}
}
@media (max-width:899px) and (max-height:700px) and (orientation:portrait){.hero .lead{font-size:15px!important;line-height:22px!important}}
@media (min-width:900px){
 section p,section li,.faq p{font-size:17px;line-height:28px}
 figcaption,.cap span,p.small,.pnote{font-size:15px!important;line-height:22px!important}
 .pt p,.vt p,.tt p,.step p,.cmp .r p,.sicl p{font-size:16px!important;line-height:25px!important}
 .btn{font-size:16px}
 .eyb,#coda dt,.n2{font-size:12px!important}
 footer p,footer a,footer span{font-size:13px!important}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:35 sfondo che si strappa: bordo di carta strappata tra i capitoli ----
import random as _r, urllib.parse as _u
def _torn(seed):
    r=_r.Random(seed); pts=[]; x=0
    while x<1000:
        pts.append((x, r.uniform(5,21) if r.random()<.75 else r.uniform(2,26))); x+=r.uniform(6,22)
    pts.append((1000,r.uniform(5,21)))
    top=' '.join(f'L{a:.0f},{b:.1f}' for a,b in pts)
    mask=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 30' preserveAspectRatio='none'><path d='M0,30 {top} L1000,30Z'/></svg>"
    low=' '.join(f'L{a:.0f},{b+r.uniform(2.5,7.5):.1f}' for a,b in reversed(pts))
    sh=' '.join(f'L{a:.0f},{b+r.uniform(7,12):.1f}' for a,b in reversed(pts))
    strip=(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 30' preserveAspectRatio='none'>"
           f"<path fill='rgba(0,0,0,.45)' d='M{pts[0][0]},{pts[0][1]} {top} {sh}Z'/>"
           f"<path fill='#ece5d9' d='M{pts[0][0]},{pts[0][1]} {top} {low}Z'/></svg>")
    q=lambda v:"url(\"data:image/svg+xml,"+_u.quote(v,safe=" =:/,'.()")+"\")"
    return q(mask),q(strip)
_css="/* strappo */\n"
for i in range(3):
    m,st=_torn(31+i)
    _css+=f".tr{i}{{--tm:{m};--ts:{st}}}\n"
_css+="""
.ch+.ch,.ch+:not(.ch){border-radius:0!important;border-top:0!important;
 -webkit-mask:var(--tm) left top/100% 30px no-repeat,linear-gradient(#000,#000) left 29px/100% calc(100% - 29px) no-repeat;
 mask:var(--tm) left top/100% 30px no-repeat,linear-gradient(#000,#000) left 29px/100% calc(100% - 29px) no-repeat}
.ch+.ch::before,.ch+:not(.ch)::before{content:'';position:absolute;left:0;right:0;top:0;height:30px;z-index:8;pointer-events:none;background:var(--ts) left top/100% 30px no-repeat}
@media (max-width:899px){.ch+.ch,.ch+:not(.ch){-webkit-mask-size:100% 22px,100% calc(100% - 21px);mask-size:100% 22px,100% calc(100% - 21px);-webkit-mask-position:left top,left 21px;mask-position:left top,left 21px}
 .ch+.ch::before,.ch+:not(.ch)::before{height:22px;background-size:100% 22px}}
/* domande */"""
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */",_css,1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
_a="{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"
assert _a in s
s=s.replace(_a,_a+"\ndocument.querySelectorAll('.ch+.ch,.ch+:not(.ch)').forEach((e,i)=>e.classList.add('tr'+(i%3)));",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */",""".tr0::before,.tr1::before,.tr2::before{transition:opacity .25s}
.tst::before{opacity:0}
/* domande */""",1)
s=s.replace("e.classList.add('tr'+(i%3)));","e.classList.add('tr'+(i%3)));\n{{const T=[...document.querySelectorAll('.tr0,.tr1,.tr2')];let q=0;addEventListener('scroll',()=>{{if(q)return;q=requestAnimationFrame(()=>{{q=0;const r=T.map(e=>e.getBoundingClientRect().top);T.forEach((e,i)=>e.classList.toggle('tst',r[i]<2))}})}},{{passive:true}})}}",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 22:50 stanza rossa: piano sequenza che va avanti scorrendo (fotogrammi su canvas) ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("</header>\n","</header>\n<section id=\"stanza\" aria-hidden=\"true\"><div class=\"sp\"><canvas></canvas><div class=\"sh\"></div></div></section>\n",1)
s=s.replace("/* domande */","""/* stanza */
#stanza{position:relative;z-index:2;height:260svh;background:#070707}
#stanza .sp{position:sticky;top:0;height:100svh;overflow:hidden;background:#070707}
#stanza canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
#stanza .sh{position:absolute;inset:0;pointer-events:none;background:linear-gradient(0deg,#070707 0,rgba(7,7,7,0) 22%),linear-gradient(180deg,rgba(7,7,7,.5) 0,rgba(7,7,7,0) 18%)}
#stanza+.ch{-webkit-mask:var(--tm) left top/100% 30px no-repeat,linear-gradient(#000,#000) left 29px/100% calc(100% - 29px) no-repeat;mask:var(--tm) left top/100% 30px no-repeat,linear-gradient(#000,#000) left 29px/100% calc(100% - 29px) no-repeat;border-radius:0!important;border-top:0!important}
#stanza+.ch::before{content:'';position:absolute;left:0;right:0;top:0;height:30px;z-index:8;pointer-events:none;background:var(--ts) left top/100% 30px no-repeat}
@media (max-width:899px){#stanza+.ch{-webkit-mask-size:100% 22px,100% calc(100% - 21px);mask-size:100% 22px,100% calc(100% - 21px);-webkit-mask-position:left top,left 21px;mask-position:left top,left 21px}#stanza+.ch::before{height:22px;background-size:100% 22px}}
/* domande */""",1)
s=s.replace("document.querySelectorAll('.ch+.ch,.ch+:not(.ch)')","document.querySelectorAll('.ch+.ch,.ch+:not(.ch),#stanza+.ch')",1)
s=s.replace("const T=[...document.querySelectorAll('.tr0,.tr1,.tr2')]","const T=[...document.querySelectorAll('.tr0,.tr1,.tr2')]",1)
_a="{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"
s=s.replace(_a,_a+"""
{{const S=document.getElementById('stanza');if(S){{const cv=S.querySelector('canvas'),cx=cv.getContext('2d'),dk=matchMedia('(min-width:900px)').matches,N=STN,dir=dk?'st/d/':'st/m/',im=[],ok=[];let cur=-1,want=0,q=0,st=0;
const sz=()=>{{const r=Math.min(devicePixelRatio||1,2);cv.width=cv.clientWidth*r;cv.height=cv.clientHeight*r;cur=-1;dr()}};
const near=i=>{{if(ok[i])return i;for(let d=1;d<N;d++){{if(ok[i-d])return i-d;if(ok[i+d])return i+d}}return -1}};
const dr=()=>{{const i=near(want);if(i<0||i===cur)return;cur=i;const g=im[i],W=cv.width,H=cv.height,k=Math.max(W/g.width,H/g.height),w=g.width*k,h=g.height*k;cx.drawImage(g,(W-w)*(dk?.7:.5),(H-h)*.3,w,h)}};
const ld=i=>{{if(im[i])return;const g=new Image();g.decoding='async';g.onload=()=>{{ok[i]=1;dr()}};g.src=dir+String(i).padStart(3,'0')+'.webp';im[i]=g}};
const go=()=>{{if(st)return;st=1;ld(0);ld(N-1);for(let s2=Math.ceil(N/2);s2>=1;s2=Math.floor(s2/2)){{for(let i=0;i<N;i+=s2)ld(i);if(s2===1)break}}}};
new IntersectionObserver(e=>{{if(e[0].isIntersecting)go()}},{{rootMargin:'150% 0px'}}).observe(S);
const up=()=>{{q=0;const r=S.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));want=Math.round(p*(N-1));dr()}};
addEventListener('scroll',()=>{{if(!q)q=requestAnimationFrame(up)}},{{passive:true}});addEventListener('resize',sz);sz();up()}}}}""",1)
import os as _o
_n=len([f for f in _o.listdir('/tmp/w3/site/st/d')]) if _o.path.isdir('/tmp/w3/site/st/d') else 1
s=s.replace("N=STN","N="+str(_n),1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 23:05 la stanza che scorre diventa l'apertura, con titolo sopra ----
import re as _re
s=open('/tmp/w3/build7.py').read()
_m=_re.search(r'<header class="hero stk" id="top">.*?</header>\n<section id="stanza" aria-hidden="true"><div class="sp"><canvas></canvas><div class="sh"></div></div></section>\n',s,_re.S)
assert _m
_w=_re.search(r'<div class="wrap">.*?</div>\n </div>',_m.group(0),_re.S).group(0)
_w=_w.replace('<div class="wrap">','<div class="wrap hw">',1)
s=s.replace(_m.group(0),'<section id="stanza" class="top"><span id="top"></span><div class="sp"><canvas aria-label="Wairen seduto a un tavolo nero con un MacBook, su fondo rosso: la telecamera si avvicina mentre scorri" role="img"></canvas><div class="sh"></div><div class="gl"></div>\n '+_w+'\n <div class="scr" aria-hidden="true"><i></i></div></div></section>\n',1)
s=s.replace("/* domande */","""/* apertura stanza */
#stanza{height:300svh}
#stanza>#top{position:absolute;top:0}
#stanza .gl{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(7,7,7,.9) 0,rgba(7,7,7,.55) 36%,rgba(7,7,7,0) 62%);opacity:calc(1 - var(--p,0)*3)}
#stanza .hw{position:absolute;left:0;right:0;bottom:12svh;z-index:3;opacity:calc(1 - var(--p,0)*4);transform:translateY(calc(var(--p,0)*-60px));will-change:opacity,transform}
#stanza .hw h1{max-width:9.5ch}
#stanza .hw .lead{max-width:520px}
#stanza .hw .go{display:flex;align-items:center;gap:24px;margin-top:40px;flex-wrap:wrap}
#stanza .scr{position:absolute;left:50%;bottom:22px;z-index:3;width:22px;height:36px;margin-left:-11px;border:1.5px solid rgba(255,255,255,.55);border-radius:12px;opacity:calc(1 - var(--p,0)*8)}
#stanza .scr i{position:absolute;left:50%;top:7px;width:3px;height:7px;margin-left:-1.5px;border-radius:2px;background:var(--red);animation:scrd 1.6s ease-in-out infinite}
@keyframes scrd{0%{transform:translateY(0);opacity:1}70%{transform:translateY(11px);opacity:0}100%{opacity:0}}
#stanza .hw{pointer-events:none}#stanza .hw a,#stanza .hw .chip{pointer-events:auto}
@media (max-width:899px){
 #stanza .sh{background:linear-gradient(0deg,#070707 0,rgba(7,7,7,.92) 30%,rgba(7,7,7,.35) 52%,rgba(7,7,7,0) 66%),linear-gradient(180deg,rgba(7,7,7,.6) 0,rgba(7,7,7,0) 20%)}
 #stanza .gl{display:none}
 #stanza .hw{bottom:calc(64px + env(safe-area-inset-bottom,0px))}
 #stanza .hw h1{font-size:38px;max-width:11ch}
 #stanza .hw .lead{margin-top:12px}
 #stanza .hw .go{margin-top:22px;gap:14px}
 #stanza .hw .btn{width:100%}
 #stanza .hw .chips{width:100%;justify-content:center;gap:10px}
}
@media (max-width:899px) and (max-height:700px){#stanza .hw h1{font-size:32px}#stanza .hw .go{margin-top:14px}#stanza .scr{display:none}#stanza .hw{bottom:24px}}
/* domande */""",1)
s=s.replace("new IntersectionObserver(e=>{{if(e[0].isIntersecting)go()}},{{rootMargin:'150% 0px'}}).observe(S);","go();",1)
s=s.replace("want=Math.round(p*(N-1));dr()}}","want=Math.round(p*(N-1));S.style.setProperty('--p',p.toFixed(3));dr()}}",1)
s=s.replace("<head>","<head>\n<link rel=\"preload\" as=\"image\" href=\"st/d/000.webp\" media=\"(min-width:900px)\"><link rel=\"preload\" as=\"image\" href=\"st/m/000.webp\" media=\"(max-width:899px)\">",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("cx.drawImage(g,(W-w)*(dk?.7:.5),(H-h)*.3,w,h)","cx.drawImage(g,(W-w)*(dk?.7:.5),(H-h)*.3-(dk?0:H*.15),w,h)",1)
s=s.replace(" #stanza .hw{bottom:calc(64px + env(safe-area-inset-bottom,0px))}"," #stanza .hw{bottom:calc(22px + env(safe-area-inset-bottom,0px))}\n #stanza .scr{display:none}",1)
s=s.replace(" #stanza .hw .go{margin-top:22px;gap:14px}"," #stanza .hw .go{margin-top:20px;gap:12px}",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("go();","go();{{const fx=()=>{{S.style.marginTop='0px';const t=S.getBoundingClientRect().top+scrollY;if(t>0)S.style.marginTop=(-t)+'px'}};fx();addEventListener('resize',fx)}}",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("#stanza{height:300svh}","#stanza{height:300svh;padding:0!important}\n@media (max-width:899px){#stanza .hw .lead{font-size:16px!important;line-height:24px!important}}\n@media (max-width:899px) and (max-height:700px){#stanza .hw .lead{font-size:15px!important;line-height:22px!important}}",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("cx.drawImage(g,(W-w)*(dk?.7:.5),(H-h)*.3-(dk?0:H*.15),w,h)","const nv=document.getElementById('nav'),nb=nv?nv.getBoundingClientRect().bottom:70,R=W/cv.clientWidth;cx.drawImage(g,(W-w)*(dk?.7:.5),dk?(H-h)*.3:Math.min(0,(nb+16)*R-h*.17),w,h)",1)
s=s.replace("const sz=()=>{{const r=Math.min(devicePixelRatio||1,2);","const sz=()=>{{const r=Math.min(devicePixelRatio||1,3);",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 23:40 apertura più fluida: inerzia + dissolvenza tra fotogrammi ----
s=open('/tmp/w3/build7.py').read()
_o="const dr=()=>{{const i=near(want);if(i<0||i===cur)return;cur=i;const g=im[i],W=cv.width,H=cv.height,k=Math.max(W/g.width,H/g.height),w=g.width*k,h=g.height*k;const nv=document.getElementById('nav'),nb=nv?nv.getBoundingClientRect().bottom:70,R=W/cv.clientWidth;cx.drawImage(g,(W-w)*(dk?.7:.5),dk?(H-h)*.3:Math.min(0,(nb+16)*R-h*.17),w,h)}};"
assert _o in s
_n="""let pos=-1,raf=0,last='';
const put=(g,a)=>{{const W=cv.width,H=cv.height,k=Math.max(W/g.width,H/g.height),w=g.width*k,h=g.height*k;const nv=document.getElementById('nav'),nb=nv?nv.getBoundingClientRect().bottom:70,R=W/cv.clientWidth;cx.globalAlpha=a;cx.drawImage(g,(W-w)*(dk?.7:.5),dk?(H-h)*.3:Math.min(0,(nb+16)*R-h*.17),w,h);cx.globalAlpha=1}};
const paint=()=>{{const a=Math.floor(pos),b=Math.min(N-1,a+1),f=pos-a;let i=near(a);if(i<0)return;const j=(ok[b]&&b!==i&&i===a)?b:-1;const key=i+':'+(j<0?0:Math.round(f*20));if(key===last)return;last=key;put(im[i],1);if(j>=0&&f>.05)put(im[j],f)}};
const tick=()=>{{raf=0;if(pos<0)pos=want;pos+=(want-pos)*.16;if(Math.abs(want-pos)<.02)pos=want;paint();if(pos!==want)raf=requestAnimationFrame(tick)}};
const dr=()=>{{if(cur===-1){{last='';cur=0}}if(!raf)raf=requestAnimationFrame(tick)}};"""
s=s.replace(_o,_n,1)
s=s.replace("want=Math.round(p*(N-1));","want=p*(N-1);",1)
s=s.replace("const near=i=>{{if(ok[i])return i;","const near=i=>{{i=Math.round(i);if(ok[i])return i;",1)
s=s.replace("g.onload=()=>{{ok[i]=1;dr()}}","g.onload=()=>{{ok[i]=1;last='';dr()}}",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 23:42 Davide: via le etichette .eyb (restano nel codice per la barra «Prossimo») ----
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */",".eyb{display:none!important}\n/* domande */",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 23:50 trailer di 15 s in cima a «I lavori» ----
s=open('/tmp/w3/build7.py').read()
_a='<p class="mu">Viso, voce, video, foto e caroselli: è tutto costruito con l\'intelligenza artificiale, con lo stesso metodo che impari tu.</p>\n  </div>\n'
assert _a in s
s=s.replace(_a,_a+'  <figure class="trl rv"><video muted playsinline loop preload="none" aria-label="Trailer di Wairen: video e caroselli fatti con l\'intelligenza artificiale"></video><span class="trb">Trailer</span></figure>\n',1)
s=s.replace("/* domande */","""/* trailer */
.trl{position:relative;margin:8px 0 56px;border-radius:24px;overflow:hidden;background:#000;aspect-ratio:16/9;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.trl video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.trl .trb{position:absolute;left:18px;top:16px;z-index:2;padding:7px 12px;border-radius:999px;background:var(--red);color:#fff;font:600 12px/1 var(--body);letter-spacing:.12em;text-transform:uppercase}
@media (max-width:899px){.trl{aspect-ratio:9/16;max-height:82svh;margin:4px auto 40px;border-radius:22px}}
/* domande */""",1)
_j="{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"
s=s.replace(_j,_j+"""
{{const t=document.querySelector('.trl video');if(t){{const dk=matchMedia('(min-width:900px)').matches;t.poster=dk?'img/trl-d.jpg':'img/trl-m.jpg';let set=0;new IntersectionObserver(e=>{{if(e[0].isIntersecting){{if(!set){{t.src=dk?'vid/trailer-d.mp4':'vid/trailer-m.mp4';set=1}}t.play().catch(()=>{{}})}}else t.pause()}},{{threshold:.35}}).observe(t)}}}}""",1)
open('/tmp/w3/build7.py','w').write(s)
# ---- 23:56 Davide: trailer bocciato, tolto ----
s=open('/tmp/w3/build7.py').read()
import re as _re2
s=_re2.sub(r'  <figure class="trl rv">.*?</figure>\n','',s,count=1,flags=_re2.S)
open('/tmp/w3/build7.py','w').write(s)
# ---- 00:05 sezione manuale «Tutto intero» con lista d'attesa (richiesta di Davide) ----
s=open('/tmp/w3/build7.py').read()
s=s.replace('<li><a href="#percorso">Il percorso</a></li>','<li><a href="#percorso">Il percorso</a></li><li><a href="#manuale">Il manuale</a></li>',1)
_sec='''<section class="stk" id="manuale">
 <div class="wrap">
  <div class="mg rv">
   <figure class="mhero"><img src="img/man/m1.webp" alt="Il kit del manuale Tutto intero: il dossier nero col sigillo di ceralacca rossa, il telefono con Wairen e le carte delle skill" width="1200" height="1494" loading="lazy" decoding="async"><span class="mtag" id="mcd">Esce il 7 gennaio</span></figure>
   <div class="mtx">
    <p class="eyb">Il manuale</p><h2>Tutto <em>intero.</em></h2><p class="msub">Il manuale anti-fuffa sull'IA</p>
    <p class="lead">Il 7 gennaio esce il manuale. Dentro c'è il ragionamento che usiamo ogni giorno e le skill vere, pronte da installare. Non un pezzo da ricomprare tra sei mesi.</p>
    <ul class="mil">
     <li><b>Il manuale, 120 pagine.</b><span>Come si pensa e si lavora con l'IA, spiegato con esempi veri.</span></li>
     <li><b>8 skill pronte da installare.</b><span>Reverse engineering, ruba ogni stile, analisi di mercato, copy, storie e caroselli, video con l'IA, montaggio, come ragionare con l'IA.</span></li>
     <li><b>La skill per crearne di tue.</b><span>La base e il metodo per trasformare ogni lavoro che rifai in una skill.</span></li>
     <li><b>9 video.</b><span>Come si installa e si usa ogni skill.</span></li>
     <li><b>12 mesi di aggiornamenti.</b><span>Quando l'IA cambia, le skill cambiano e tu le ricevi.</span></li>
    </ul>
   </div>
  </div>
  <div class="mrow rv">
   <img src="img/man/m2.webp" alt="Wairen con il dito sulle labbra tiene in mano il dossier" loading="lazy" decoding="async">
   <img src="img/man/m3.webp" alt="Il cofanetto nero chiuso con la ceralacca rossa" loading="lazy" decoding="async">
   <img src="img/man/m6.webp" alt="Le carte delle skill, ognuna col suo simbolo" loading="lazy" decoding="async">
   <img src="img/man/m4.webp" alt="Vista dall'alto: il dossier, le carte, una chiave e una penna" loading="lazy" decoding="async">
   <img src="img/man/m5.webp" alt="Il sigillo di ceralacca e il timbro Riservato da vicino" loading="lazy" decoding="async">
  </div>
  <div class="mbox rv">
   <div class="mpr"><p class="mp"><b>Esce il 7 gennaio.</b> Chi è in lista ha il prezzo di lancio per primo.</p><p class="small">Per usarlo servono gli abbonamenti agli strumenti: Claude, e Higgsfield per i video.</p></div>
   <form class="mfm" novalidate><label class="mfl"><span>La tua email</span><input type="email" name="email" autocomplete="email" required placeholder="nome@email.it"></label>
    <label class="mck"><input type="checkbox" name="ok" required><span>Voglio ricevere l'avviso dell'uscita del manuale. Niente altro, e mi cancello quando voglio.</span></label>
    <button class="btn" type="submit">Avvisami quando esce</button><p class="merr" aria-live="polite"></p></form>
   <div class="mok" hidden><strong>Sei in lista.</strong><p>Il 7 gennaio ti scriviamo per primo, con il prezzo di lancio.</p></div>
  </div>
 </div>
</section>
'''
_i=s.index('<section class="alt stk" id="percorso">');_j=s.index('</section>',_i)+len('</section>\n')
s=s[:_j]+'\n'+_sec+s[_j:]
s=s.replace("/* domande */","""/* manuale */
#manuale .mg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}
#manuale .mhero{position:relative;margin:0;border-radius:24px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.65)}
#manuale .mhero img{display:block;width:100%;height:auto}
#manuale .mtag{position:absolute;left:16px;top:16px;padding:8px 14px;border-radius:999px;background:var(--red);color:#fff;font:600 13px/1 var(--body);letter-spacing:.02em}
#manuale .mil{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:16px}
#manuale .mil li{padding-left:22px;position:relative}
#manuale .mil li::before{content:'';position:absolute;left:0;top:9px;width:8px;height:8px;border-radius:50%;background:var(--red)}
#manuale .mil b{display:block;color:#fff;font-weight:600}
#manuale .mil span{display:block;color:#a9a9a9;font-size:15px;line-height:22px;margin-top:2px}
#manuale .mrow{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin:48px 0}
#manuale .mrow img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:16px;display:block}
#manuale .mbox{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:40px;align-items:center;padding:32px;border-radius:28px;background:linear-gradient(180deg,#151515,#0d0d0d);border:1px solid #232323}
#manuale .mp{font-size:20px;line-height:28px;color:#e8e8e8;margin:0 0 10px}
#manuale .mp b{font:600 44px/1 var(--disp);color:#fff;margin-right:8px;letter-spacing:-.02em}
#manuale .mfm{display:grid;gap:14px}
#manuale .mfl{display:grid;gap:8px}
#manuale .mfl span{font-size:13px;color:#9a9a9a}
#manuale .mfl input{height:54px;border-radius:14px;border:1px solid #333;background:#0b0b0b;color:#fff;padding:0 16px;font:400 16px var(--body)}
#manuale .mfl input:focus{outline:none;border-color:var(--red)}
#manuale .mck{display:flex;gap:10px;align-items:flex-start;font-size:13px;line-height:19px;color:#a0a0a0}
#manuale .mck input{margin-top:2px;accent-color:#d7141e;width:18px;height:18px;flex:none}
#manuale .merr{margin:0;min-height:18px;color:#ff6b6b;font-size:13px}
#manuale .mok strong{display:block;font-size:22px;color:#fff;margin-bottom:6px}
@media (max-width:899px){
 #manuale .mg{grid-template-columns:1fr;gap:28px}
 #manuale .mrow{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:32px calc(var(--side)*-1);padding:0 var(--side);gap:10px;scrollbar-width:none}
 #manuale .mrow::-webkit-scrollbar{display:none}
 #manuale .mrow img{flex:0 0 62%;scroll-snap-align:start}
 #manuale .mbox{grid-template-columns:1fr;gap:22px;padding:22px;border-radius:22px}
 #manuale .mp b{font-size:38px}
 #manuale .btn{width:100%}
}
/* domande */""",1)
_j2="{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"
s=s.replace(_j2,_j2+"""
{{const M=document.getElementById('manuale');if(M){{const cd=document.getElementById('mcd');const g=Math.ceil((new Date('2027-01-07T00:00:00+01:00')-Date.now())/864e5);if(cd&&g>1)cd.textContent='Esce il 7 gennaio · tra '+g+' giorni';else if(cd&&g===1)cd.textContent='Esce domani, 7 gennaio';else if(cd&&g<=0)cd.textContent='È uscito';
const fm=M.querySelector('.mfm'),er=M.querySelector('.merr'),ok=M.querySelector('.mok');fm.addEventListener('submit',e=>{{e.preventDefault();const em=fm.email.value.trim();if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em)){{er.textContent='Scrivi un indirizzo email valido.';return}}if(!fm.ok.checked){{er.textContent='Serve il consenso per avvisarti.';return}}er.textContent='';try{{localStorage.setItem('wairen-manuale',JSON.stringify({{email:em,quando:new Date().toISOString()}}))}}catch(x){{}}fm.hidden=true;ok.hidden=false}})}}}}""",1)
open('/tmp/w3/build7.py','w').write(s)

s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","#manuale .msub{font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:#d7141e;margin:-6px 0 18px;font-weight:600}\n/* domande */",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:10 carte delle 9 skill in HTML, stile del libro
s=open('/tmp/w3/build7.py').read()
_R='#d7141e'
_ic={
1:'<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5 20 20"/><circle cx="10" cy="10" r="1.7" fill="R" stroke="none"/>',
2:'<path d="M5 19 7 13 16 4l4 4-9 9z"/><path d="M14 6l4 4"/><circle cx="5" cy="19" r="1.7" fill="R" stroke="none"/>',
3:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 1v5M12 18v5M1 12h5M18 12h5"/><circle cx="12" cy="12" r="1.7" fill="R" stroke="none"/>',
4:'<path d="M12 3l6 9-6 8-6-8z"/><path d="M12 11v9M5 22h14"/><circle cx="12" cy="11" r="1.7" fill="R" stroke="none"/>',
5:'<rect x="9" y="2.5" width="11" height="14" rx="1.5"/><rect x="4" y="7" width="11" height="14" rx="1.5" stroke="R"/><path d="M7 12h5M7 15h3"/>',
6:'<rect x="3" y="9" width="18" height="12" rx="1.5"/><path d="M3 9l16-4.5.8 3"/><path d="M10 12.5v6l5-3z" fill="R" stroke="none"/>',
7:'<circle cx="6" cy="6.5" r="3"/><circle cx="6" cy="16.5" r="3"/><path d="M8.6 8 21 15M8.6 15 21 8M4 22h16M8 20.5v3M12 20.5v3M16 20.5v3"/><circle cx="12" cy="11.5" r="1.2" fill="R" stroke="none"/>',
8:'<circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="12" cy="20" r="2"/><circle cx="4" cy="13" r="1.6"/><circle cx="20" cy="13" r="1.6"/><path d="M6.4 6.4 10.5 10M17.6 6.4 13.5 10M12 14.5V18M5.5 13.5l4.6-1M18.5 13.5l-4.6-1"/><circle cx="12" cy="12" r="2.6" fill="#fff" stroke="none"/>',
9:'<circle cx="7" cy="12" r="4"/><path d="M11 12h10M18 12v3.5M21 12v3"/><circle cx="7" cy="12" r="1.7" fill="R" stroke="none"/>'}
_sk=[("Reverse engineering","Smonta un risultato e capisci come è fatto.","reverse-engineering"),
("Ruba ogni stile","Prendi uno stile e rifallo sul tuo materiale.","ruba-ogni-stile"),
("Analisi di mercato","Concorrenti, prezzi e dove c'è spazio.","analisi-di-mercato"),
("Copy","Testi in italiano che suonano umani.","copy"),
("Storie e caroselli","Gancio, slide e parola da commentare.","storie-e-caroselli"),
("Video con l'IA","Personaggi coerenti e scene da film.","video-con-ia"),
("Montaggio","Tagli, ritmo, sottotitoli e suono.","montaggio"),
("Come ragionare con l'IA","La regista che guida tutte le altre.","ragionare-con-ia"),
("Crea le tue","La chiave per costruire le tue skill.","crea-le-tue")]
_h='<div class="skw"><p class="skt">Le 9 skill del kit<span>Una carta per ognuna. Si installano e lavorano con te.</span></p><div class="skc rv">'
for i,(t,d,f) in enumerate(_sk,1):
    ic=_ic[i].replace('"R"','"'+(('#fff') if i==8 else _R)+'"')
    _h+=('<article class="sk%s" style="--i:%d"><p class="skh"><span>SKILL %02d</span><span>RISERVATO</span></p>'
         '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
         '<h3>%s</h3><p class="skd">%s</p><p class="skf"><span>%s/SKILL.md</span><i></i></p></article>')%(' sr' if i==8 else '',i-1,i,ic,t,d,f)
_h+='</div></div>\n  <div class="mrow rv">'
s=s.replace('<div class="mrow rv">',_h,1)
s=s.replace('<img src="img/man/m6.webp" alt="Le carte delle skill, ognuna col suo simbolo" loading="lazy" decoding="async">\n','',1)
s=s.replace("/* domande */","""#manuale .mrow{grid-template-columns:repeat(4,1fr)}
#manuale .mp{font-size:22px;line-height:31px}
#manuale .mp b{font:600 22px/31px var(--body);letter-spacing:0;margin-right:4px}
#manuale .skw{margin:72px 0 8px}
#manuale .skt{font:700 30px/1.05 var(--disp);color:#fff;margin:0 0 22px;letter-spacing:-.01em}
#manuale .skt span{display:block;font:400 16px/24px var(--body);color:#9a9a9a;margin-top:8px;letter-spacing:0}
#manuale .skc{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;perspective:1200px;max-width:900px}
#manuale .sk{position:relative;aspect-ratio:5/7;border-radius:16px;padding:22px 22px 20px;display:flex;flex-direction:column;
 background:linear-gradient(160deg,#262626 0%,#161616 55%,#101010 100%);border:1px solid #2d2d2d;
 box-shadow:0 18px 40px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.06);
 opacity:0;transform:translateY(30px) rotateX(8deg);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1),box-shadow .4s,border-color .4s;transition-delay:calc(var(--i)*80ms)}
#manuale .sk::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:.35;mix-blend-mode:overlay;
 background:repeating-linear-gradient(115deg,rgba(255,255,255,.04) 0 2px,transparent 2px 5px)}
#manuale .skc.in .sk{opacity:1;transform:none}
#manuale .skc.in .sk:hover{transform:translateY(-8px) rotate(-1deg);border-color:#4a1013;box-shadow:0 28px 60px rgba(0,0,0,.7),0 0 0 1px rgba(215,20,30,.35);transition-delay:0s}
#manuale .sk.sr{background:linear-gradient(160deg,#e0262f 0%,#b5121a 55%,#8e0c12 100%);border-color:#e0262f}
#manuale .skh{display:flex;justify-content:space-between;margin:0;font:500 11.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.14em;color:#bdbdbd}
#manuale .skh span:first-child{color:#d7141e}
#manuale .sk.sr .skh span{color:#fff}
#manuale .sk svg{width:62px;height:62px;margin:30px 0 auto}
#manuale .sk h3{font:700 28px/1 var(--disp);letter-spacing:-.035em;color:#fff;margin:22px 0 10px}
#manuale .skd{font-size:14px;line-height:20px;color:#c9c9c9;margin:0}
#manuale .sk.sr .skd{color:#ffe3e4}
#manuale .skf span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
#manuale .skf{gap:10px;display:flex;justify-content:space-between;align-items:center;margin:26px 0 0;font:400 11.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;color:#7d7d7d}
#manuale .sk.sr .skf{color:#ffd0d2}
#manuale .skf i{flex:none;width:22px;height:22px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff4a52,#a50d14 70%);box-shadow:0 2px 6px rgba(0,0,0,.5)}
#manuale .sk.sr .skf i{background:radial-gradient(circle at 35% 30%,#3a3a3a,#0c0c0c 70%)}
@media (max-width:899px){
 #manuale .skw{margin:48px 0 0}
 #manuale .skt{font-size:24px}
 #manuale .skc{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 calc(var(--side)*-1);padding:6px var(--side) 26px;gap:12px;scrollbar-width:none}
 #manuale .skc::-webkit-scrollbar{display:none}
 #manuale .sk{flex:0 0 68%;scroll-snap-align:center;padding:20px}
 #manuale .sk svg{width:54px;height:54px;margin-top:24px}
 #manuale .sk h3{font-size:26px}
 #manuale .skf{font-size:10.5px}
 #manuale .mrow img{flex-basis:62%}
 #manuale .mp b{font-size:22px}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:20 via le etichette dalle foto + spazi uguali tra le sezioni
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */",""".pin{display:none!important}
section:not(.ch):not(#stanza){padding-top:var(--sp)!important;padding-bottom:var(--sp)!important}
:root{--sp:80px}
section:not(.ch):not(#stanza)>.wrap>:last-child,section:not(.ch):not(#stanza)>:last-child{margin-bottom:0!important}
section:not(.ch):not(#stanza)>.mq:first-child{margin-top:calc(var(--sp)*-1)!important;margin-bottom:var(--sp)!important}
@media (max-width:899px){:root{--sp:48px}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""#vicino .vrow{margin-bottom:0!important}
section#coda{padding-top:12px!important}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (min-width:900px){#vicino .sbar{margin:0!important}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:25 manuale 3D (dall'altra chat) al posto della foto principale
s=open('/tmp/w3/build7.py').read()
s=s.replace('<figure class="mhero"><img src="img/man/m1.webp" alt="Il kit del manuale Tutto intero: il dossier nero col sigillo di ceralacca rossa, il telefono con Wairen e le carte delle skill" width="1200" height="1494" loading="lazy" decoding="async">',
 '<figure class="mhero m3d"><iframe src="manuale3d/?sfondo=trasparente&amp;vista=libro" loading="lazy" title="Il manuale Tutto intero in 3D: trascinalo per girarlo"></iframe>',1)
s=s.replace("/* domande */","""#manuale .m3d{aspect-ratio:4/5;background:radial-gradient(80% 60% at 50% 45%,#2a0507 0%,#120203 55%,#0a0a0a 100%)}
#manuale .m3d iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:transparent}
#manuale .m3d .mtag{z-index:2;pointer-events:none}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:27 Davide: non dire quando esce il libro
s=open('/tmp/w3/build7.py').read()
s=s.replace('<span class="mtag" id="mcd">Esce il 7 gennaio</span>','<span class="mtag">In arrivo</span>',1)
s=s.replace('Il 7 gennaio esce il manuale. Dentro','Sta per uscire il manuale. Dentro',1)
s=s.replace('<b>Esce il 7 gennaio.</b> Chi è in lista','<b>Sta per uscire.</b> Chi è in lista',1)
s=s.replace('<p>Il 7 gennaio ti scriviamo per primo, con il prezzo di lancio.</p>','<p>Quando esce ti scriviamo per primo, con il prezzo di lancio.</p>',1)
open('/tmp/w3/build7.py','w').write(s)

# 00:32 prezzo manuale senza date + chiamata «ti mostriamo, non vendiamo»
s=open('/tmp/w3/build7.py').read()
s=s.replace('<b>Sta per uscire.</b> Chi è in lista ha il prezzo di lancio per primo.','<b>97 € al lancio,</b> poi 147 €. Chi è in lista lo sa per primo.',1)
s=s.replace('<p class="lead">Ci racconti la tua lista, ti spieghiamo come funziona e quanto costa nel tuo caso. Se il percorso non fa per te, te lo diciamo subito.</p>',
 '<p class="lead">In chiamata non ti vendiamo niente: ti facciamo vedere. Prendi la prima voce della tua lista e la guardiamo insieme, dal vivo, finché ti accorgi di quanto è diventata semplice.</p>'
 '<ul class="cpl"><li><b>Ci racconti la tua lista.</b>Anche se è solo un\'idea scritta male.</li><li><b>Ti mostriamo come si costruisce.</b>Sullo schermo, con la tua voce della lista, non con un esempio preparato.</li><li><b>Del percorso parliamo solo se lo chiedi tu.</b>E se non fa per te, te lo diciamo subito.</li></ul>',1)
s=s.replace('<details><summary>Quanto costa?</summary>','<details><summary>In chiamata mi vendete qualcosa?</summary><p>No. La chiamata serve a farti vedere come si costruisce la prima voce della tua lista. Del percorso parliamo solo se sei tu a chiederlo.</p></details><details><summary>Quanto costa?</summary>',1)
s=s.replace("/* domande */","""#prenota .cpl{list-style:none;padding:0;margin:22px 0 28px;display:grid;gap:14px;max-width:620px}
#prenota .cpl li{position:relative;padding-left:22px;color:#a8a8a8;font-size:16px;line-height:24px}
#prenota .cpl li::before{content:"";position:absolute;left:0;top:9px;width:8px;height:8px;border-radius:50%;background:var(--red)}
#prenota .cpl b{display:block;color:#fff;font-weight:600}
@media (max-width:899px){#prenota .cpl li{font-size:15px;line-height:22px}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace('    ("Quanto costa?",','    ("In chiamata mi vendete qualcosa?", "No. La chiamata serve a farti vedere come si costruisce la prima voce della tua lista. Del percorso parliamo solo se sei tu a chiederlo."),\n    ("Quanto costa?",',1)
open('/tmp/w3/build7.py','w').write(s)

# 00:40 proposte 2-5 dell'analisi (sì di Davide)
import re as _re
s=open('/tmp/w3/build7.py').read()
# 2 manuale dopo la chiamata
_a=s.find('<section class="stk" id="manuale">');_b=s.find('</section>',_a)+len('</section>')
_man=s[_a:_b];s=s[:_a]+s[_b:].lstrip('\n')
_man=_man.replace('<p class="eyb">Il manuale</p><h2>','<p class="eyb">Il manuale</p><p class="mpre">Non sei pronto per la chiamata? Inizia da qui.</p><h2>',1)
_d=_re.search(r'<section[^>]*id="domande"',s).start()
s=s[:_d]+_man+'\n\n'+s[_d:]
# 3 frase sotto il primo pulsante
s=s.replace('<div class="go"><a class="btn" href="#prenota">Prenota la chiamata</a><div class="chips">','<div class="go"><a class="btn" href="#prenota">Prenota la chiamata</a><p class="hsafe">Ti facciamo vedere come. Non ti vendiamo niente.</p><div class="chips">',1)
# 4 via le 8 schede di «Puoi costruire tutto»
_t=s.find('<div class="tiles">');_te=s.find('\n',_t)
s=s[:_t]+s[_te+1:]
s=s.replace("Con lo stesso metodo abbiamo costruito gestionali, app per aziende che oggi se le gestiscono da sole, ricerche e pubblicità automatizzate. Ecco cosa puoi mettere nella tua lista.","Con lo stesso metodo abbiamo costruito gestionali, app che le aziende oggi gestiscono da sole, ricerche e pubblicità automatizzate. Qui sotto le vedi da vicino.",1)
# 5 frasi
s=s.replace('Sta per uscire il manuale. Dentro','Sta per uscire «Tutto intero». Dentro',1)
s=s.replace('Chi è in lista lo sa per primo.','Chi è in lista lo riceve per primo, al prezzo di lancio.',1)
s=s.replace('Claude, e Higgsfield per i video.','Claude, più Higgsfield per i video.',1)
s=s.replace("con lo stesso metodo che impari tu.</p>","con lo stesso metodo che impari tu. Io sono la faccia: accanto a te ci sono persone vere.</p>",1)
s=s.replace("/* domande */","""#stanza .hsafe{flex-basis:100%;order:2;margin:2px 0 0;font-size:14px;line-height:20px;color:rgba(255,255,255,.72)}
#stanza .go .chips{order:3}
#manuale .mpre{font-size:17px;line-height:26px;color:#bdbdbd;margin:0 0 12px}
#tutto .head{margin-bottom:0}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:45 sezione «alla Cosentino»: tutti ti vendono un pezzo alla volta, sei nel posto giusto
s=open('/tmp/w3/build7.py').read()
_sec='''<section class="stk" id="posto">
 <div class="wrap mf">
  <p class="m1">Tutti ti vendono <em>un pezzo alla volta.</em></p>
  <p class="m2">Il corso per i video. Quello per i siti. Quello per la pubblicità. Dopo sei mesi esce lo strumento nuovo, e si ricomincia da capo.</p>
  <p class="m2">Ma tu vuoi fare video che fermano chi scorre. Siti in 3D. Un gioco. Un'app per la tua azienda. Qualsiasi cosa ti passi per la testa.</p>
  <p class="m2">E vuoi sapere come si fa davvero. Tutto intero, non a pezzi.</p>
  <p class="m1">Allora sei nel <em>posto giusto.</em></p>
  <a class="btn" href="#prenota">Prenota la chiamata</a>
 </div>
</section>

'''
s=s.replace('<section class="stk" id="lavori">',_sec+'<section class="stk" id="lavori">',1)
s=s.replace("{{const hs=[...document.querySelectorAll('section h2')];","{{const hs=[...document.querySelectorAll('section h2,#posto .mf p')];",1)
s=s.replace("/* domande */","""#posto{background:#070707}
#posto .mf{display:grid;gap:clamp(22px,3vw,40px);max-width:1100px}
#posto .mf p{margin:0;font-family:var(--disp);letter-spacing:-.04em;color:#fff}
#posto .m1{max-width:none!important;font-weight:700;font-size:clamp(40px,6.4vw,96px);line-height:.98}
#posto .m2{font-weight:600;font-size:clamp(26px,3.4vw,50px);line-height:1.08;max-width:24ch!important}
#posto .mf p em{font-style:normal;color:var(--red)}
#posto .mf p .w{color:#3a3a3a}
#posto .mf p .w.on{color:#fff}
#posto .mf p em .w.on{color:var(--red)}
#posto .btn{justify-self:start;margin-top:8px}
@media (max-width:899px){#posto .m1{font-size:42px}#posto .m2{font-size:27px;max-width:none}#posto .btn{width:100%;text-align:center}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 00:56 titolo sicurezza (Davide)
s=open('/tmp/w3/build7.py').read()
s=s.replace('<h2>Ti hanno venduto paura. <em>Noi ti insegniamo a costruire.</em></h2>','<h2>Ti hanno venduto paura. <em>Noi ti insegniamo a costruirla senza.</em></h2>',1)
open('/tmp/w3/build7.py','w').write(s)

# 01:05 modulo della chiamata rifatto (Davide: poco intuitivo)
s=open('/tmp/w3/build7.py').read()
_a=s.find('<form id="f" class="wiz" novalidate>');_b=s.find('</form>',_a)+len('</form>')
_opt=lambda xs:''.join('<button type="button" role="radio" aria-checked="false"><span>%s</span><small>%s</small></button>'%x for x in xs)
_new='''<form id="f" class="wiz" novalidate>
    <div class="whd"><button class="wtop" type="button" aria-label="Torna indietro">&larr; Indietro</button><span id="wn">Passo 1 di 3</span></div>
    <div class="wseg" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
    <fieldset class="st on" data-s="1">
     <legend>Cosa vuoi costruire per primo?</legend>
     <p class="whelp">Scegli una voce. Se è un'altra cosa, tocca «Altro» e scrivila.</p>
     <div class="chips2 rows" data-for="cosa" role="radiogroup">'''+_opt([("Un sito","Anche in 3D, o una pagina che vende"),("Un'app o un gestionale","Per la tua azienda o un'idea tua"),("Video e social","Video da film, caroselli, contenuti"),("Pubblicità automatiche","Annunci che partono e si correggono da soli"),("Ricerche con l'IA","Concorrenti, prezzi, mercato"),("Altro","Scrivila tu")])+'''</div>
     <label class="fl wother"><input id="cosa" name="cosa" placeholder=" "><span>Scrivi la tua voce</span></label>
     <div class="wnav wgo1"><button class="btn wgo" type="button" data-to="2">Continua</button></div>
    </fieldset>
    <fieldset class="st" data-s="2">
     <legend>Quando vorresti iniziare?</legend>
     <p class="whelp">Serve solo a capire se ci sono ancora posti per te.</p>
     <div class="chips2 rows one" data-for="quando" role="radiogroup">'''+_opt([("A gennaio","Ci sono 4 posti"),("Entro tre mesi","Ti teniamo un posto nel prossimo gruppo"),("Più avanti","Intanto vuoi solo capire come funziona")])+'''</div>
     <input type="hidden" id="quando" name="quando">
    </fieldset>
    <fieldset class="st" data-s="3">
     <legend>Dove ti chiamiamo?</legend>
     <p class="wsum" id="wsum"></p>
     <label class="fl"><input id="nome" name="nome" autocomplete="given-name" placeholder=" " required><span>Nome</span></label>
     <label class="fl"><input id="tel" name="tel" type="tel" autocomplete="tel" inputmode="tel" placeholder=" " required><span>Telefono</span></label>
     <label class="fl"><input id="mail" name="mail" type="email" autocomplete="email" inputmode="email" placeholder=" " required><span>Email</span></label>
     <p class="wlab">Quando preferisci che ti chiamiamo? <em>Facoltativo</em></p>
     <div class="chips2 seg one" data-for="ora"><button type="button">Mattina</button><button type="button">Pomeriggio</button><button type="button">Sera</button></div>
     <input type="hidden" id="ora" name="ora">
     <label class="ck" for="priv"><input type="checkbox" id="priv" required><span>Ho letto l'informativa privacy e voglio essere richiamato per questa richiesta.</span></label>
     <label class="ck" for="mkt"><input type="checkbox" id="mkt"><span>Voglio ricevere anche le novità di Wairen. Facoltativo.</span></label>
     <p id="err" role="alert"></p>
     <button class="btn wsend" type="submit">Prenota la chiamata</button>
     <p class="wsafe">Ti richiamiamo entro un giorno lavorativo. Ti facciamo vedere, non ti vendiamo niente.</p>
    </fieldset>
   </form>'''
s=s[:_a]+_new+s[_b:]
# codice
_j1=s.find("const go=n=>{{pren.dataset.step=n;");_j2=s.find("err.textContent='';f.style.display='none';document.getElementById('ok').style.display='block';}});",_j1)
_j2=s.find('\n',_j2)
_js='''const wseg=[...f.querySelectorAll('.wseg i')],wtop=f.querySelector('.wtop'),wsum=document.getElementById('wsum');
const go=n=>{{pren.dataset.step=n;document.querySelectorAll('.st').forEach(x=>x.classList.toggle('on',x.dataset.s==n));wn.textContent='Passo '+n+' di 3';wseg.forEach((x,i)=>x.classList.toggle('on',i<n));wtop.style.visibility=n>1?'visible':'hidden';err.textContent='';
 if(n==3){{const c=document.getElementById('cosa').value,q=document.getElementById('quando').value;wsum.innerHTML=(c?'<b></b>':'')+(q?'<b></b>':'')+'<button type="button" data-to="1">Cambia</button>';const bs=wsum.querySelectorAll('b');if(c)bs[0].textContent=c;if(q)bs[c?1:0].textContent=q;wsum.querySelector('button').addEventListener('click',()=>go(1));}}
 const t=f.getBoundingClientRect().top;if(t<0||t>innerHeight*.5)f.scrollIntoView({{behavior:'smooth',block:'start'}});
 if(n==3&&innerWidth>=900)setTimeout(()=>{{const i=document.getElementById('nome');if(!i.value)i.focus({{preventScroll:true}})}},350);}};
const fh=()=>f.querySelectorAll('.fl').forEach(l=>l.classList.toggle('has',!!l.querySelector('input').value));f.addEventListener('input',fh);
wtop.addEventListener('click',()=>go(Math.max(1,+(pren.dataset.step||1)-1)));wtop.style.visibility='hidden';
f.querySelectorAll('[data-to]').forEach(b=>b.addEventListener('click',()=>{{const n=+b.dataset.to;if(n==2&&!document.getElementById('cosa').value.trim()){{err.textContent='';const o=f.querySelector('.wother input');o.focus();f.querySelector('.st[data-s="1"]').classList.add('need');return}}go(n)}}));
const showOther=on=>{{f.classList.toggle('other',on)}};
f.querySelectorAll('.chips2').forEach(g=>g.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{{
 const inp=document.getElementById(g.dataset.for);const lab=(b.querySelector('span')||b).textContent;
 g.querySelectorAll('button').forEach(x=>{{x.classList.toggle('sel',x===b);x.setAttribute('aria-checked',x===b)}});
 if(g.dataset.for==='cosa'){{if(lab==='Altro'){{inp.value='';showOther(true);fh();setTimeout(()=>inp.focus(),60);return}}showOther(false);inp.value=lab;fh();f.querySelector('.st[data-s="1"]').classList.remove('need');setTimeout(()=>go(2),320);return}}
 inp.value=lab;if(g.dataset.for==='quando')setTimeout(()=>go(3),320);}})));
document.getElementById('cosa').addEventListener('input',e=>{{if(e.target.value.trim())f.querySelector('.st[data-s="1"]').classList.remove('need')}});
f.querySelectorAll('#nome,#tel,#mail').forEach(i=>i.addEventListener('blur',()=>i.closest('.fl').classList.toggle('bad',!!i.value&&!i.checkValidity())));
f.addEventListener('submit',e=>{{e.preventDefault();
 const miss=[['nome','il nome'],['tel','il telefono'],['mail',"l'email"]].filter(([id])=>!document.getElementById(id).value.trim());
 f.querySelectorAll('.fl').forEach(l=>l.classList.remove('bad'));miss.forEach(([id])=>document.getElementById(id).closest('.fl').classList.add('bad'));
 if(miss.length){{go(3);err.textContent='Manca '+miss.map(x=>x[1]).join(', ')+'.';document.getElementById(miss[0][0]).focus();return}}
 const tel=document.getElementById('tel').value.replace(/[^0-9+]/g,'');if(tel.replace(/[^0-9]/g,'').length<8){{document.getElementById('tel').closest('.fl').classList.add('bad');err.textContent='Il numero di telefono sembra incompleto.';return}}
 if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(document.getElementById('mail').value.trim())){{document.getElementById('mail').closest('.fl').classList.add('bad');err.textContent="Controlla l'email.";return}}
 if(!document.getElementById('priv').checked){{err.textContent='Spunta il consenso per farti richiamare.';return}}
 err.textContent='';f.style.display='none';document.getElementById('ok').style.display='block';}});'''
s=s[:_j1]+_js+s[_j2:]
s=s.replace("wn.textContent=n+' di 3';wb.style.width=(n*33.34)+'%';","",1)
s=s.replace("const wn=document.getElementById('wn'),wb=document.getElementById('wb');","const wn=document.getElementById('wn');",1)
s=s.replace("/* domande */","""#f .whd{display:flex;justify-content:space-between;align-items:center;min-height:24px}
#f .wtop{background:none;border:0;padding:0;color:#bdbdbd;font:500 14px/1 var(--body);cursor:pointer}
#f .wtop:hover{color:#fff}
#f #wn{font:600 12px/1 var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--mu)}
#f .wseg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:12px}
#f .wseg i{height:4px;border-radius:4px;background:#2a2a2a;transition:background .3s}
#f .wseg i.on{background:var(--red)}
#f .st{margin-top:22px;gap:12px}
#f .st legend{margin-bottom:4px}
#f .whelp{margin:0 0 6px;font-size:15px;line-height:22px;color:var(--mu)}
#f .chips2.rows{display:grid;gap:10px}
#f .chips2.rows button{position:relative;display:grid;gap:3px;text-align:left;min-height:64px;padding:12px 52px 12px 18px;border-radius:16px;border:1px solid #333;background:#151515;cursor:pointer;transition:border-color .2s,background .2s,transform .15s}
#f .chips2.rows button span{font:600 17px/1.2 var(--body);color:#fff}
#f .chips2.rows button small{font:400 14px/1.3 var(--body);color:#9a9a9a}
#f .chips2.rows button::after{content:"";position:absolute;right:18px;top:50%;width:20px;height:20px;margin-top:-10px;border-radius:50%;border:2px solid #555;transition:all .2s}
#f .chips2.rows button:hover{border-color:#666;background:#1a1a1a}
#f .chips2.rows button:active{transform:scale(.99)}
#f .chips2.rows button.sel{border-color:var(--red);background:#1e0a0b}
#f .chips2.rows button.sel::after{border-color:var(--red);background:var(--red);box-shadow:inset 0 0 0 4px #1e0a0b}
#f .wother,#f .wgo1{display:none}
#f.other .wother,#f.other .wgo1{display:block}
#f .st.need .wother input{border-color:var(--red)}
#f .wsum{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 4px}
#f .wsum b{padding:7px 12px;border-radius:999px;background:#1e0a0b;border:1px solid rgba(215,20,30,.45);font:500 14px/1 var(--body);color:#fff}
#f .wsum button{background:none;border:0;color:#bdbdbd;text-decoration:underline;text-underline-offset:3px;font:500 14px/1 var(--body);cursor:pointer;padding:6px 2px}
#f .wlab{margin:6px 0 0;font-size:15px;line-height:22px;color:#ddd}
#f .wlab em{font-style:normal;color:var(--mu);font-size:13px;margin-left:4px}
#f .chips2.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid #333;border-radius:14px;overflow:hidden}
#f .chips2.seg button{border:0;border-radius:0;min-height:48px;padding:0 6px;background:#151515;border-right:1px solid #333;justify-content:center}
#f .chips2.seg button:last-child{border-right:0}
#f .chips2.seg button.sel{background:var(--red)}
#f .fl.bad input{border-color:#ff5a5f}
#f #err{margin:0;min-height:0;color:#ff7a7e;font-size:14px}
#f #err:empty{display:none}
#f .wsend{width:100%;margin-top:4px;min-height:56px}
#f .wsafe{margin:0;text-align:center;font-size:13px;line-height:19px}
@media (max-width:899px){#f .chips2.rows button{min-height:60px}#f .chips2.rows button span{font-size:16px}#f .chips2.rows button small{font-size:13px}}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("g.querySelectorAll('button').forEach(b=>b.classList.toggle('sel',!!v&&b.textContent===v))","g.querySelectorAll('button').forEach(b=>b.classList.toggle('sel',!!v&&(b.querySelector('span')||b).textContent===v));if(g.dataset.for==='cosa'&&v&&!g.querySelector('.sel')){{f.classList.add('other');const a=[...g.querySelectorAll('button')].pop();a.classList.add('sel')}}",1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","#prenota,#prenota *{visibility:visible!important}\n#prenota .wtop[style*=hidden]{visibility:hidden!important}\n/* domande */",1)
open('/tmp/w3/build7.py','w').write(s)

# 09:00 carte delle skill che si girano (idea 2, sì di Davide)
import re as _re2
s=open('/tmp/w3/build7.py').read()
_ex=["Gli dai un reel che è andato fortissimo: ti smonta gancio, ritmo e montaggio, e ti dice come rifarlo.",
"Una foto di un marchio che ami diventa lo stile di tutte le tue foto, con i tuoi prodotti dentro.",
"Scrivi la tua idea: ti torna chi la vende già, a che prezzo e dove c'è ancora spazio.",
"Da un tuo appunto scritto male a un testo pronto, con la tua voce e senza frasi da robot.",
"Un argomento diventa un carosello completo: gancio, slide e parola da commentare.",
"Lo stesso personaggio, uguale in ogni scena, dalla prima foto al video finito.",
"Carichi le clip: tagli, sottotitoli e suono arrivano già a ritmo.",
"Prima di ogni lavoro ti fa le domande giuste e sceglie quali altre skill usare.",
"Un lavoro che rifai ogni settimana diventa una skill che lo fa con te."]
_k=[0]
def _flip(m):
    i=_k[0];_k[0]+=1
    a=m.group(0)
    head=_re2.match(r'<article class="(sk[^"]*)" style="([^"]*)">',a)
    inner=a[head.end():-len('</article>')]
    skh=_re2.search(r'<p class="skh">.*?</p>',inner).group(0)
    h3=_re2.search(r'<h3>(.*?)</h3>',inner).group(1)
    back='<div class="bk" aria-hidden="true">'+skh+'<p class="bkl">Cosa fa per te</p><p class="bkt">'+_ex[i]+'</p><p class="bkf">Tocca per girarla</p></div>'
    return '<article class="%s" style="%s" tabindex="0" role="button" aria-label="%s: tocca per vedere cosa fa"><div class="fi"><div class="fc">%s<p class="hint">↻</p></div>%s</div></article>'%(head.group(1),head.group(2),h3.replace("'","’"),inner,back)
_a=s.find('<div class="skc rv">');_b=s.find('</div></div>',_a)
_blk=s[_a:_b]
_blk=_re2.sub(r'<article class="sk[^"]*" style="[^"]*">.*?</article>',_flip,_blk)
s=s[:_a]+_blk+s[_b:]
s=s.replace('<p class="skt">Le 9 skill del kit<span>Una carta per ognuna. Si installano e lavorano con te.</span></p>','<p class="skt">Le 9 skill del kit<span>Tocca una carta per vedere cosa fa per te.</span></p>',1)
s=s.replace("/* domande */","""#manuale .sk{padding:0!important;background:none!important;border:0!important;box-shadow:none!important;cursor:pointer;outline:none}
#manuale .sk::after{display:none}
#manuale .sk .fi{position:absolute;inset:0;transform-style:preserve-3d;transition:transform .75s cubic-bezier(.3,.7,.2,1)}
#manuale .sk.fl .fi{transform:rotateY(180deg)}
#manuale .sk .fc,#manuale .sk .bk{position:absolute;inset:0;border-radius:16px;padding:22px 22px 20px;display:flex;flex-direction:column;-webkit-backface-visibility:hidden;backface-visibility:hidden;
 background:linear-gradient(160deg,#262626 0%,#161616 55%,#101010 100%);border:1px solid #2d2d2d;box-shadow:0 18px 40px rgba(0,0,0,.55),inset 0 1px 0 rgba(255,255,255,.06)}
#manuale .sk.sr .fc{background:linear-gradient(160deg,#e0262f 0%,#b5121a 55%,#8e0c12 100%);border-color:#e0262f}
#manuale .sk .bk{transform:rotateY(180deg);background:linear-gradient(160deg,#2a0b0d 0%,#170607 60%,#0e0405 100%);border-color:rgba(215,20,30,.55)}
#manuale .sk:focus-visible .fc,#manuale .sk:focus-visible .bk{outline:2px solid #fff;outline-offset:3px}
#manuale .skc.in .sk:hover{border:0!important;box-shadow:none!important}
#manuale .skc.in .sk:hover .fc{border-color:#4a1013}
#manuale .sk .hint{position:absolute;top:44px;right:22px;margin:0;width:28px;height:28px;border-radius:50%;border:1px solid rgba(255,255,255,.25);display:grid;place-items:center;font-size:15px;color:#ddd}
#manuale .bk .skh span{color:#ff5a61!important}
#manuale .bk .skh span:last-child{display:none}
#manuale .bk .skh{display:block!important;width:100%}
#manuale .bkl{margin:auto 0 10px;font:600 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.14em;text-transform:uppercase;color:#ff5a61}
#manuale .bkt{margin:0;font:600 21px/1.25 var(--disp);letter-spacing:-.02em;color:#fff}
#manuale .bkf{margin:auto 0 0;font-size:12.5px;color:#9a9a9a}
@media (max-width:899px){#manuale .sk .fc,#manuale .sk .bk{padding:20px}#manuale .bkt{font-size:20px}#manuale .sk .hint{top:42px;right:20px}}
/* domande */""",1)
_jj="{{const d0=document.querySelector('#domande details');if(d0)d0.open=true;}}"
s=s.replace(_jj,_jj+"""
{{document.querySelectorAll('#manuale .sk').forEach(c=>{{const t=()=>{{c.classList.toggle('fl');c.querySelector('.bk').setAttribute('aria-hidden',!c.classList.contains('fl'))}};c.addEventListener('click',t);c.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();t()}}}})}});}}""",1)
open('/tmp/w3/build7.py','w').write(s)

# 09:28 Davide: ricaricando la pagina deve ripartire dall'inizio
s=open('/tmp/w3/build7.py').read()
s=s.replace('<head>','<head>\n<script>try{{history.scrollRestoration="manual";var _n=performance.getEntriesByType("navigation")[0];if(!location.hash||(_n&&_n.type==="reload")){{if(location.hash)history.replaceState(null,"",location.pathname+location.search);window.scrollTo(0,0);addEventListener("load",function(){{window.scrollTo(0,0)}})}}}}catch(e){{}}</script>',1)
open('/tmp/w3/build7.py','w').write(s)

# 09:30 telefono: capitoli con scritte più alte, foto tagliata in alto
s=open('/tmp/w3/build7.py').read()
s=s.replace("/* domande */","""@media (max-width:899px){
 .ch[data-v=a] .fr img{object-position:50% 78%!important}
 .ch[data-v=a] .tx{bottom:calc(13svh + env(safe-area-inset-bottom,0px))!important}
 .ch[data-v=a] .fr::after{background:linear-gradient(0deg,rgba(0,0,0,.97) 0,rgba(0,0,0,.9) 14%,rgba(0,0,0,.72) 36%,rgba(0,0,0,.3) 56%,transparent 70%),linear-gradient(180deg,rgba(0,0,0,.35) 0,transparent 18%)!important}
}
/* domande */""",1)
open('/tmp/w3/build7.py','w').write(s)

# 16/12 09:30 via m2 (viso gonfio, «wairon») e via riga abbonamenti
s=open('/tmp/w3/build7.py').read()
s=s.replace('   <img src="img/man/m2.webp" alt="Wairen con il dito sulle labbra tiene in mano il dossier" loading="lazy" decoding="async">\n','')
s=s.replace('<p class="small">Per usarlo servono gli abbonamenti agli strumenti: Claude, più Higgsfield per i video.</p>','')
s=s.replace('#manuale .mrow{grid-template-columns:repeat(4,1fr)}','#manuale .mrow{grid-template-columns:repeat(3,1fr)}')
open('/tmp/w3/build7.py','w').write(s)

# 16/12 09:33 pulsanti centrati anche su Safari
s=open('/tmp/w3/build7.py').read()
s=s.replace('/* domande */','.btn,button.btn,a.btn{-webkit-appearance:none;appearance:none;display:inline-flex;align-items:center;justify-content:center;text-align:center;line-height:1!important;padding-top:0;padding-bottom:0;box-sizing:border-box}\n.btn{text-box:trim-both cap alphabetic}\n/* domande */',1)
open('/tmp/w3/build7.py','w').write(s)

# 16/12 09:36 nuovo gancio scelto da Davide, via «Ti facciamo vedere come.»
s=open('/tmp/w3/build7.py').read()
s=s.replace('<h1>La lista che rimandi, <em>costruiscila.</em></h1>','<h1>Smetti di pagare agenzie e abbonamenti <em>per cose che puoi costruire da solo.</em></h1>')
s=s.replace('<title>Wairen · La lista che rimandi, costruiscila</title>','<title>Wairen · Smetti di pagare per cose che puoi costruire da solo</title>')
s=s.replace('content="La lista che rimandi, costruiscila"','content="Smetti di pagare agenzie e abbonamenti per cose che puoi costruire da solo"')
s=s.replace("impari a costruirli con l'intelligenza artificiale, e poi li gestisci da solo.","impari a costruirli con l'intelligenza artificiale, e poi li gestisci tu.")
s=s.replace('<p class="hsafe">Ti facciamo vedere come. Non ti vendiamo niente.</p>','<p class="hsafe">Non ti vendiamo niente.</p>')
open('/tmp/w3/build7.py','w').write(s)

# 16/12 titolo più lungo: misure apertura
s=open('/tmp/w3/build7.py').read()
s=s.replace('/* domande */','#stanza .hw h1{font-size:clamp(44px,4.6vw,76px)!important;max-width:14ch!important;line-height:.98}\n@media(max-width:700px){#stanza .hw h1{font-size:33px!important;max-width:13ch!important}}\n@media(max-width:380px){#stanza .hw h1{font-size:27px!important}}\n/* domande */',1)
open('/tmp/w3/build7.py','w').write(s)

# 16/12 09:45 seconda analisi del testo, «Sì, tutte»
s=open('/tmp/w3/build7.py').read()
R=[("Ce l'hai anche tu, <em>una lista così.","Intanto la lista <em>delle cose da fare si allunga."),
("Per costruire la tua lista hai quattro strade","Per spuntare la tua lista hai quattro strade"),
("«compra questo pezzo e sei a posto»","«compra questo e sei a posto»"),
("Esce un pezzo alla volta, dopo le prove.","Va online solo dopo le prove."),
("Non ti diamo un altro pezzo: impari a costruire partendo da una cosa che ti serve davvero.","Si parte da una cosa che ti serve davvero, e la finisci."),
("Costruiti pezzo per pezzo con l'IA, come questa pagina","Fatti con l'IA, come questa pagina"),
("è tutto costruito con l'intelligenza artificiale","è tutto fatto con l'intelligenza artificiale"),
("sono stati costruiti con l'intelligenza artificiale","li abbiamo fatti con l'intelligenza artificiale"),
("Con lo stesso metodo abbiamo costruito gestionali","Con lo stesso metodo abbiamo fatto gestionali"),
("Ti richiamiamo entro un giorno lavorativo. Ti facciamo vedere, non ti vendiamo niente.","Ti richiamiamo entro un giorno lavorativo."),
("Io non esisto. <em>Guarda cosa ho fatto.","Non sono una persona vera. <em>Guarda cosa ho fatto."),
("Impari usando l'IA sulla tua cosa vera:","Impari usando l'IA sul tuo progetto vero:"),
("Costruisci la tua cosa vera finché è finita","Costruisci il tuo progetto vero finché è finito"),
("Ma tu vuoi fare video che fermano chi scorre. Siti in 3D. Un gioco. Un'app per la tua azienda. Qualsiasi cosa ti passi per la testa.","Ma tu vuoi fare video che fermano chi scorre, un sito in 3D, un gioco, l'app per la tua azienda, qualsiasi cosa ti passi per la testa."),
("Non solo video. <em>Puoi costruire tutto.","Non solo video. <em>Il metodo è lo stesso per tutto."),
("Gli strumenti ci sono. <em>Nessuno li collega.","Gli strumenti ci sono, <em>ma nessuno ti insegna a collegarli."),
("Dentro c'è il ragionamento che usiamo","Dentro ci sono il ragionamento che usiamo"),
("Le domande <em>di adesso.","Le domande <em>che ci fanno tutti."),
("Non lezioni da guardare: ti affianchiamo mentre costruisci, finché non è finita e la sai rifare da solo.","Niente lezioni da guardare: ti affianchiamo mentre lavori, finché la cosa è finita e la sai rifare."),
]
for a,b in R:
    if a not in s: print('MANCA',a[:50])
    s=s.replace(a,b)
open('/tmp/w3/build7.py','w').write(s)

# 16/12 09:52 riquadro iscrizione manuale più compatto
s=open('/tmp/w3/build7.py').read()
s=s.replace('/* domande */','#manuale .mp{margin:0!important}\n#manuale .merr:empty{display:none}\n@media(max-width:899px){#manuale .mbox{display:flex!important;flex-direction:column;align-items:stretch;gap:18px!important}#manuale .mbox>*{margin:0!important}}\n/* domande */',1)
s=s.replace('<b>97 € al lancio,</b> poi 147 €','<b>97 € al lancio,</b>poi 147 €')
open('/tmp/w3/build7.py','w').write(s)

# 16/12 10:27 pulizia: via codice morto del trailer e del conto alla rovescia (data nel sorgente)
s=open('/tmp/w3/build7.py').read()
a=s.find("\n{{const t=document.querySelector('.trl video');");b=s.find("\n",a+1)
if a>0:s=s[:a]+s[b:]
a=s.find("const cd=document.getElementById('mcd');");b=s.find("\nconst fm=M.querySelector('.mfm')")
if a>0 and b>a:s=s[:a]+s[b+1:]
open('/tmp/w3/build7.py','w').write(s)

# 16/12 10:30 regola «niente numeri grandi» (5·4·1): riga 4/8/1 del percorso diventa etichette
s=open('/tmp/w3/build7.py').read()
s=s.replace('<div class="nums"><div><b>4</b><span>posti a gennaio</span></div><div><b>8</b><span>persone al massimo per posto</span></div><div><b>1</b><span>traguardo scritto insieme</span></div></div>','<div class="chips pchips"><span class="chip">4 posti a gennaio</span><span class="chip">Traguardo scritto insieme</span></div>')
s=s.replace('/* domande */','#percorso .pchips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;justify-content:flex-start}\n/* domande */',1)
open('/tmp/w3/build7.py','w').write(s)
s=open('/tmp/w3/build7.py').read()
s=s.replace('<div class="chips pchips"><span class="chip">4 posti a gennaio</span><span class="chip">Traguardo scritto insieme</span></div>','')
s=s.replace('<li>Fino a 8 persone nello stesso posto, che si dividono la spesa</li>','<li>4 posti a gennaio, ognuno fino a 8 persone che si dividono la spesa</li>')
open('/tmp/w3/build7.py','w').write(s)
