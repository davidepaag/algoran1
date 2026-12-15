import re
s=open('/tmp/w3/build5.py').read()
def R(x,y,cnt=1):
    global s
    assert x in s, x[:70]; s=s.replace(x,y,cnt)
a=s.index('@font-face');b=s.index('/* 70%')
ff="@font-face{font-family:'Instrument Serif';src:url(font/instrument-serif-latin-400-normal.woff2) format('woff2');font-weight:400;font-style:normal;font-display:swap}\n"
ff+="@font-face{font-family:'Instrument Serif';src:url(font/instrument-serif-latin-400-italic.woff2) format('woff2');font-weight:400;font-style:italic;font-display:swap}\n"
ff+=''.join(f"@font-face{{font-family:Geist;src:url(font/geist-sans-latin-{w}-normal.woff2) format('woff2');font-weight:{w};font-display:swap}}\n" for w in (400,500,600))
s=s[:a]+ff+s[b:]
R("--disp:Poppins,system-ui,sans-serif;--body:Poppins,system-ui","--disp:'Instrument Serif',Georgia,'Times New Roman',serif;--body:Geist,system-ui")
# regole tipografiche: titoli grandi = peso normale, interlinea 1, spaziatura -1,5%
R("h1,h2,.disp{font-family:var(--disp);font-weight:700;letter-spacing:-.04em;line-height:1}","h1,h2,.disp{font-family:var(--disp);font-weight:400;letter-spacing:-.015em;line-height:1}")
R("h1{font-size:clamp(44px,6.2vw,92px)}","h1{font-size:clamp(60px,8.6vw,136px);line-height:.95}")
R("h2{font-size:clamp(36px,4.4vw,64px);line-height:1.02;max-width:16ch}","h2{font-size:clamp(46px,5.8vw,92px);line-height:.98;max-width:13ch}")
s=re.sub(r"\.sig,h1 em,h2 em,\.disp em\{[^}]*\}",".sig,h1 em,h2 em,.disp em,.tx em{font-family:var(--disp);font-style:italic;font-weight:400;color:var(--red);letter-spacing:-.01em}",s)
s=re.sub(r"\.in em,\.in \.sig,\.rv\.in em\{[^}]*\}\n","",s)
s=re.sub(r"\.hero em\{animation[^}]*\}\n","",s)
s=s.replace("@media (min-width:900px){h1 em,h2 em{white-space:nowrap;max-width:none}}\n","")
s=s.replace(" h2 em,.disp em{font-size:1.32em}\n","")
R(".logo{font:800 24px/1 var(--disp);letter-spacing:.02em;",".logo{font:600 15px/1 var(--body);letter-spacing:.34em;")
R(".sign{margin-top:32px;font:700 44px/1.1 Caveat,cursive;color:var(--red)}",".sign{margin-top:32px;font:italic 400 40px/1.1 var(--disp);color:var(--red)}")
s=re.sub(r"font:700 (\d+px/[\d.]+) var\(--disp\);letter-spacing:-\.0[234]em",r"font:400 \1 var(--disp);letter-spacing:-.01em",s)
R("font:700 18px/24px var(--disp);letter-spacing:-.02em","font:400 26px/28px var(--disp);letter-spacing:-.01em")
R("h3{font:600 20px/28px var(--body);letter-spacing:-.01em}","h3{font:500 19px/28px var(--body);letter-spacing:-.01em}")
R("body{background:var(--bg);color:var(--tx);font:400 18px/28px var(--body);","body{background:var(--bg);color:var(--tx);font:400 17px/28px var(--body);")
R(".btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 28px;border-radius:999px;",".btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 30px;border-radius:999px;letter-spacing:.01em;")
R("font:600 16px/24px var(--body);text-decoration:none;border:0;","font:500 15px/24px var(--body);text-decoration:none;border:0;")
# capitoli a tutto schermo che si impilano (come prima)
R("/* scorrimento a strati",""".ch{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;background:#000;padding:0;box-shadow:0 -32px 64px rgba(0,0,0,.6)}
.amb{position:absolute;inset:-8%;background:center/cover no-repeat;filter:blur(40px) brightness(.32) saturate(1.1);transform:scale(1.1)}
.fr{position:absolute;inset:0;overflow:hidden;background:#111}
.fr img{width:100%;height:100%;object-fit:cover;transform:scale(1.1);transition:transform 8s cubic-bezier(.2,.6,.2,1)}
.ch.in .fr img{transform:scale(1)}
.fr::after{content:"";position:absolute;inset:0}
.ch[data-p=t] .fr::after{background:linear-gradient(180deg,rgba(0,0,0,.82) 0,rgba(0,0,0,.4) 32%,transparent 52%)}
.ch[data-p=b] .fr::after{background:linear-gradient(0deg,rgba(0,0,0,.88) 0,rgba(0,0,0,.4) 34%,transparent 56%)}
.ch[data-p=c] .fr::after{background:rgba(0,0,0,.55)}
.tx{position:absolute;z-index:3;left:var(--side);right:var(--side)}
.ch[data-p=t] .tx{top:calc(72px + 4svh)}
.ch[data-p=b] .tx{bottom:9svh}
.ch[data-p=c] .tx{top:50%;transform:translateY(-50%)}
.tx .disp{font-size:clamp(40px,5.2vw,80px);line-height:1;max-width:13ch}
.tx p:not(.disp){margin-top:20px;font-size:18px;line-height:28px;color:#e4e4e4;max-width:34ch}
.tx .sign{margin-top:24px}
@media (min-width:900px){
 .fr{inset:auto;top:6svh;right:max(6vw,calc((100vw - 1200px)/2));height:88svh;aspect-ratio:9/16;border-radius:6px;box-shadow:0 40px 120px rgba(0,0,0,.7)}
 .fr::after{display:none}
 .tx{left:max(6vw,calc((100vw - 1200px)/2));right:auto;width:min(48vw,620px);top:50%!important;bottom:auto!important;transform:translateY(-50%)}
 .ch[data-p=c] .tx{width:min(80vw,960px)}
 .ch[data-p=c] .tx .disp{font-size:clamp(56px,7vw,112px);max-width:16ch}
}
/* scorrimento a strati""")
R(".alt{background:var(--g1);",".ch.card{background:var(--bg)}\n.alt{background:var(--g1);")

def ch(img,p,title,txt,extra='',alt=''):
    fr=f'<div class="amb" style="background-image:url(img/{img}.webp)"></div><div class="fr"><img src="img/{img}.webp" alt="{alt}" loading="lazy"></div>' if img else ''
    ps=''.join(f'<p>{t}</p>' for t in txt)
    return f'<section class="ch{" card" if not img else ""}" data-p="{p}">{fr}<div class="tx rv"><p class="disp">{title}</p>{ps}{extra}</div></section>\n'

chap1 = (ch('w15','t',"Le regole <em>sono cambiate.</em>",["Fino a ieri, per un sito, un video o un'app servivano un'agenzia, un budget e mesi di attesa. Oggi gli strumenti per costruirli esistono e costano poco."],'<p class="sign">Tu da che parte stai?</p>',"A sinistra una fila di persone che compra scatole grigie, a destra Wairen al banco di lavoro")
 + ch('w03','t',"Ce l'hai anche tu, <em>una lista così.</em>",["Il sito da rifare, l'app per le prenotazioni, i video che vedi fare agli altri."],'',"Wairen tiene una lista scritta a mano lunghissima che si srotola lungo un corridoio")
 + ch('w04','b',"Ogni anno <em>un pezzo nuovo.</em>",["Il corso, il programma del momento, il preventivo dell'agenzia. E la lista resta uguale."],'',"Wairen in poltrona mentre centinaia di scontrini gli piovono addosso")
 + ch(None,'c',"Non è colpa tua. <em>È il sistema dei pezzi.</em>",["Chi ti vende un pezzo alla volta guadagna proprio quando torni a ricomprarne un altro."])
 + ch('w05','t',"Gli strumenti ci sono. <em>Nessuno li collega.</em>",["Quello che manca è sapere come si ragiona con l'IA e come si mettono in fila gli strumenti, fino al lavoro finito."],'',"Wairen in un capannone buio tra computer e telecamere scollegati, con due cavi rossi in mano"))
a=s.index('<section class="stk" id="regole">');b=s.index('<section class="stk" id="lavori">')
s=s[:a]+chap1+s[b:]
chap2 = (ch('w12','b',"Il 31 gennaio <em>la riapri.</em>",["E la prima voce è spuntata, fatta con le tue mani. Sai già come fare la seconda."],'',"Wairen all'alba su un tetto con la lista tutta spuntata in rosso")
 + ch('w13','t',"La lista non si accorcia <em>da sola.</em>",["Oppure la rimetti nel cassetto e tra un anno la riapri uguale."],'<p><a class="btn" href="#prenota">Prenota la chiamata</a></p>',"Wairen seduto a terra accanto a un cassettone impolverato, fogli del calendario sparsi"))
a=s.index('<section class="wide stk" id="rimandare">');b=s.index('<section class="stk" id="prenota">')
s=s[:a]+chap2+s[b:]
R("document.querySelectorAll('.rv').forEach(s=>io.observe(s));","document.querySelectorAll('.rv,.ch').forEach(s=>io.observe(s));")
R('<link rel="preload" href="font/poppins-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="font/caveat-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>',
 '<link rel="preload" href="font/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="font/geist-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>')
open('/tmp/w3/build6.py','w').write(s)
