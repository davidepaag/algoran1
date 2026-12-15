import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'index.html'

css = r"""
@font-face{font-family:'Bricolage Grotesque';src:url(font/bricolage-grotesque-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'Bricolage Grotesque';src:url(font/bricolage-grotesque-latin-600-normal.woff2) format('woff2');font-weight:600;font-display:swap}
@font-face{font-family:'Bricolage Grotesque';src:url(font/bricolage-grotesque-latin-700-normal.woff2) format('woff2');font-weight:700;font-display:swap}
@font-face{font-family:'Inter Tight';src:url(font/inter-tight-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'Inter Tight';src:url(font/inter-tight-latin-500-normal.woff2) format('woff2');font-weight:500;font-display:swap}
@font-face{font-family:'Inter Tight';src:url(font/inter-tight-latin-600-normal.woff2) format('woff2');font-weight:600;font-display:swap}
/* 70% nero, 20% grafite, 10% rosso Wairen */
:root{--bg:#070707;--g1:#121212;--g2:#1a1a1a;--line:#262626;--tx:#f4f4f4;--mu:#a6a6a6;--red:#d7141e;--red2:#b30f18;
--disp:'Bricolage Grotesque',system-ui,sans-serif;--body:'Inter Tight',system-ui,-apple-system,'Segoe UI',sans-serif;
--pad:128px;--side:24px;--max:1200px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--tx);font:400 17px/28px var(--body);-webkit-font-smoothing:antialiased}
img,video{display:block;max-width:100%}
a{color:inherit}
:focus-visible{outline:2px solid #fff;outline-offset:3px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--side)}
section{padding:var(--pad) 0}
.ch{position:sticky;top:0;z-index:1;height:100vh;height:100svh;overflow:hidden;background:#000;padding:0;box-shadow:0 -32px 64px rgba(0,0,0,.6)}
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
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:64px}
.tile2{background:var(--g2);border:1px solid var(--line);border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.tile2 .ph{aspect-ratio:4/5;border:0;border-radius:0}
.tile2 .ph img{transition:transform .8s ease}.tile2:hover .ph img{transform:scale(1.04)}
.tile2 .tt{padding:20px 22px 24px}
.tile2 .n2{font:600 13px/1 var(--body);color:var(--red);letter-spacing:.04em}
.tile2 h3{margin-top:12px;font:600 21px/1.15 var(--disp);letter-spacing:-.03em}
.tile2 p{margin-top:8px;font-size:15px;line-height:22px;color:var(--mu)}
@media (max-width:1100px){.tiles{grid-template-columns:repeat(8,46%);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-right:calc(var(--side)*-1);padding-right:var(--side)}.tiles::-webkit-scrollbar{display:none}.tile2{scroll-snap-align:start}}
@media (max-width:899px){.tiles{grid-template-columns:repeat(8,78%);gap:12px;margin-top:40px}.tile2 h3{font-size:19px}.tile2 p{font-size:14px;line-height:20px}}
/* scorrimento a strati: ogni sezione si ferma e la successiva ci scivola sopra */
.stk{position:sticky;z-index:1;background:var(--bg);box-shadow:0 -32px 64px rgba(0,0,0,.55)}
.ch.card{background:var(--bg)}
.alt{background:var(--g1);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
/* scala dei titoli: display 104/96, h2 72/72, h3 20/28 */
h1,h2,.disp{font-family:var(--disp);font-weight:700;letter-spacing:-.045em;line-height:.95}
h1{font-size:clamp(52px,7.4vw,120px);line-height:.95}
h2{font-size:clamp(40px,5vw,80px);max-width:14ch}
/* firma: grassetto bianco + corsivo rosso scritto a mano sotto, come nei video */
.sig,h1 em,h2 em,.disp em,.tx em{font-style:normal;color:var(--red)}
@keyframes write{from{clip-path:inset(-20% 100% -20% 0)}to{clip-path:inset(-20% -10% -20% 0)}}
h3{font:500 19px/28px var(--body);letter-spacing:-.01em}
.lead{font-size:20px;line-height:30px;color:#cfcfcf;max-width:600px;margin-top:24px}
p{max-width:640px}
.mu{color:var(--mu)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 30px;border-radius:999px;letter-spacing:.01em;
background:var(--red);color:#fff;font:500 15px/24px var(--body);text-decoration:none;border:0;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--red2)}
.btn.line{background:transparent;border:1px solid #4a4a4a}
.btn.line:hover{border-color:#fff}
.small{font-size:13px;line-height:20px;color:var(--mu);letter-spacing:.02em}
/* navigazione */
.nav{position:fixed;inset:0 0 auto;z-index:50;transition:background .3s,border-color .3s;border-bottom:1px solid transparent}
.nav.on{background:rgba(7,7,7,.86);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-color:var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:72px}
.logo{font:700 22px/1 var(--disp);letter-spacing:-.03em;text-decoration:none}
.logo b{color:var(--red)}
.links{display:flex;gap:32px;list-style:none}
.links a{font:500 15px/24px var(--body);color:#cfcfcf;text-decoration:none}
.links a:hover{color:#fff}
.nav .btn{min-height:44px;padding:0 20px;font-size:15px}
/* apertura */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;padding:0 0 96px;overflow:hidden}
.hero picture,.hero picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero picture img{object-position:70% 30%}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,7,7,.92) 0%,rgba(7,7,7,.6) 38%,rgba(7,7,7,0) 64%),linear-gradient(0deg,#070707 0%,rgba(7,7,7,0) 30%)}
.hero .wrap{position:relative;z-index:2;width:100%}
.hero h1{max-width:9.5ch}
.hero .lead{max-width:520px}
.hero .go{display:flex;align-items:center;gap:24px;margin-top:40px;flex-wrap:wrap}
/* due colonne */
.split{display:grid;grid-template-columns:1.05fr 1fr;gap:80px;align-items:center}
.split.rev>:first-child{order:2}
.ph{position:relative;border-radius:4px;overflow:hidden;border:1px solid var(--line);background:var(--g2)}
.ph img{width:100%;height:100%;object-fit:cover}
.ph.p45{aspect-ratio:4/5}
.copy p+p{margin-top:16px}
.copy .lead+p{margin-top:24px}
.copy p{color:#cfcfcf}
.sign{margin-top:32px;font:700 30px/1.1 var(--disp);letter-spacing:-.03em;color:var(--red)}
/* tre quadri del problema */
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:64px}
.tri figure .ph{aspect-ratio:4/5}
.tri figcaption{margin-top:20px}
.tri figcaption p{margin-top:8px;font-size:16px;line-height:24px;color:var(--mu)}
.verdict{margin-top:96px;padding-top:48px;border-top:1px solid var(--line);display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:end}
.verdict .disp{font-size:clamp(32px,3.6vw,52px);line-height:1.05}
.verdict p{color:#cfcfcf}
/* vetrina dei lavori */
.head{display:flex;justify-content:space-between;align-items:flex-end;gap:48px;flex-wrap:wrap}
.reel{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:64px}
.vc{position:relative;aspect-ratio:9/16;border-radius:4px;overflow:hidden;border:1px solid var(--line);background:#000}
.vc video,.vc img{width:100%;height:100%;object-fit:cover}
.cap{margin-top:16px}
.cap b{display:block;font:700 20px/24px var(--disp);letter-spacing:-.03em}
.cap span{font-size:13px;line-height:20px;color:var(--mu)}
.vc .tag{position:absolute;top:12px;left:12px;font:600 11px/16px var(--body);letter-spacing:.08em;text-transform:uppercase;background:var(--red);color:#fff;padding:4px 8px;border-radius:2px}
.cars{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.cars .ph{aspect-ratio:4/5}
.cars figcaption{margin-top:12px;font-size:13px;line-height:20px;color:var(--mu)}
.extra{display:grid;grid-template-columns:1fr 2fr;gap:16px;margin-top:16px}
.extra .ph{aspect-ratio:1/1}
.note{border:1px solid var(--line);border-radius:4px;background:var(--g2);padding:48px;display:flex;flex-direction:column;justify-content:space-between;gap:32px}
.note .disp{font-size:clamp(28px,3vw,44px);line-height:1.05}
.note p{color:#cfcfcf}
.stats{display:flex;gap:48px;flex-wrap:wrap}
.stats b{display:block;font:700 48px/1 var(--disp);letter-spacing:-.03em;color:var(--red)}
.stats span{font-size:13px;line-height:20px;color:var(--mu)}
/* metodo */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:64px;counter-reset:s}
.step .ph{aspect-ratio:3/4}
.step .n{display:block;margin:24px 0 8px;font:700 40px/1 var(--disp);letter-spacing:-.03em;color:var(--red)}
.step p{margin-top:8px;font-size:16px;line-height:24px;color:var(--mu)}
/* confronto */
.cmp{margin-top:64px;border-top:1px solid var(--line)}
.cmp .r{display:grid;grid-template-columns:280px 1fr;gap:48px;padding:32px 0;border-bottom:1px solid var(--line);align-items:baseline}
.cmp .r h3 s{text-decoration-color:var(--red);text-decoration-thickness:2px;color:var(--mu)}
.cmp .r p{color:var(--mu);font-size:16px;line-height:24px}
.cmp .r.us{background:linear-gradient(90deg,rgba(215,20,30,.12),rgba(215,20,30,0));border-left:3px solid var(--red);padding-left:24px}
.cmp .r.us h3{color:#fff}
.cmp .r.us p{color:#e6e6e6}
/* offerta */
.offer{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:start}
.incl{list-style:none;margin-top:40px;border-top:1px solid var(--line)}
.incl li{padding:20px 0 20px 32px;border-bottom:1px solid var(--line);position:relative;font-size:16px;line-height:24px;color:#dcdcdc}
.incl li::before{content:"";position:absolute;left:0;top:30px;width:16px;height:2px;background:var(--red)}
.box{background:var(--g2);border:1px solid var(--line);border-radius:4px;padding:48px}
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.nums b{display:block;font:700 64px/1 var(--disp);letter-spacing:-.03em;color:#fff}
.nums span{display:block;margin-top:8px;font-size:13px;line-height:20px;color:var(--mu)}
.promise{margin-top:40px;padding-top:32px;border-top:1px solid var(--line)}
.promise strong{display:block;font:700 28px/1.15 var(--disp);letter-spacing:-.03em;color:#fff}
.promise p{margin-top:12px;font-size:16px;line-height:24px;color:#cfcfcf}
.box .small{margin-top:24px}
.box .btn{margin-top:32px;width:100%}
/* il costo del rimandare */
.wide{position:relative;min-height:80svh;display:flex;align-items:center;overflow:hidden;padding:0}
.wide img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%}
.wide::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,7,7,.9) 0%,rgba(7,7,7,.5) 45%,rgba(7,7,7,.1) 75%)}
.wide .wrap{position:relative;z-index:2;width:100%}
.wide .disp{font-size:clamp(40px,5.2vw,76px);max-width:11ch}
.wide p{margin-top:24px;color:#d6d6d6;max-width:460px}
/* modulo */
.form{display:grid;grid-template-columns:1.1fr .9fr;gap:80px;align-items:start}
form{margin-top:40px;display:grid;gap:20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
label{display:grid;gap:8px;font:500 14px/20px var(--body);color:#d6d6d6}
input,select{width:100%;min-height:52px;padding:0 16px;background:var(--g2);border:1px solid #333;border-radius:4px;color:#fff;font:400 16px/24px var(--body)}
input:focus,select:focus{border-color:#fff;outline:none}
.ck{display:flex;gap:12px;align-items:flex-start;font-weight:400;font-size:14px;line-height:20px;color:var(--mu)}
.ck input{width:20px;min-height:20px;height:20px;margin-top:0;accent-color:var(--red);flex:none}
#err{color:#ff6b6b;font-size:14px;min-height:20px}
#ok{display:none;margin-top:40px;padding:32px;border:1px solid var(--line);border-left:3px solid var(--red);background:var(--g2);border-radius:4px}
#ok strong{display:block;font:700 28px/1.1 var(--disp);letter-spacing:-.03em;margin-bottom:12px}
.form .ph{aspect-ratio:4/5}
/* domande */
.faq{display:grid;grid-template-columns:1fr 1.4fr;gap:80px}
details{border-bottom:1px solid var(--line)}
details:first-child{border-top:1px solid var(--line)}
summary{list-style:none;cursor:pointer;padding:24px 40px 24px 0;font:600 18px/28px var(--body);position:relative}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:0;top:20px;font:400 28px/1 var(--body);color:var(--red)}
details[open] summary::after{content:"−"}
details p{padding:0 0 24px;color:var(--mu);font-size:16px;line-height:24px}
footer{padding:64px 0 112px;border-top:1px solid var(--line)}
footer .wrap{display:flex;justify-content:space-between;gap:48px;flex-wrap:wrap}
footer p{font-size:13px;line-height:20px;color:#8c8c8c;max-width:560px}
footer a{color:#bdbdbd}
#fix{position:fixed;left:16px;right:16px;bottom:16px;z-index:40;display:none;box-shadow:0 8px 24px rgba(0,0,0,.5)}
.rv{opacity:0;transform:translateY(24px);transition:opacity .8s ease,transform .8s ease}
.rv.in{opacity:1;transform:none}
@media (max-width:1100px){
 .reel{grid-template-columns:repeat(5,64%);overflow-x:auto;scroll-snap-type:x mandatory;margin-right:calc(var(--side)*-1);padding-right:var(--side);scrollbar-width:none}
 .reel::-webkit-scrollbar{display:none}
 .reel .vf{scroll-snap-align:start}
 .steps{grid-template-columns:1fr 1fr;row-gap:48px}
 .cars{grid-template-columns:1fr 1fr}
}
@media (max-width:899px){
 :root{--pad:80px;--side:16px}
 body{font-size:16px;line-height:24px}
 .lead{font-size:18px;line-height:28px}
 .links,.nav .btn{display:none}
 .nav .wrap{height:64px}
 .hero{display:block;min-height:0;padding:0 0 56px}
 .hero picture{position:relative;display:block;height:64svh;min-height:420px}
 .hero picture img{object-position:50% 28%}
 .hero::after{bottom:auto;height:64svh;min-height:420px;background:linear-gradient(0deg,#070707 0%,rgba(7,7,7,0) 28%),linear-gradient(180deg,rgba(7,7,7,.55) 0%,rgba(7,7,7,0) 18%)}
 .hero .wrap{margin-top:-24px}
 .hero .go{margin-top:32px}
 .hero .btn{width:100%}
 .split,.offer,.form,.faq,.verdict{grid-template-columns:1fr;gap:48px}
 .split.rev>:first-child{order:0}
 .tri{grid-template-columns:1fr;gap:40px}
 .tri figure .ph{aspect-ratio:4/3}
 .verdict{margin-top:64px}
 .reel{grid-template-columns:repeat(5,72%)}
 .extra{grid-template-columns:1fr}
 .note{padding:32px}
 .cmp .r{grid-template-columns:1fr;gap:8px;padding:24px 0}
 .cmp .r.us{padding-left:16px}
 .box{padding:32px 24px}
 .nums b{font-size:56px}
 .two{grid-template-columns:1fr}
 .wide{min-height:88svh;align-items:flex-end;padding-bottom:64px}
 .wide img{object-position:60% 30%}
 .wide::after{background:linear-gradient(0deg,rgba(7,7,7,.95) 0%,rgba(7,7,7,.4) 50%,rgba(7,7,7,.1) 100%)}
 .form .ph{display:none}
 #fix.on{display:flex}
}

/* forme morbide */
.ph,.vc{border-radius:22px}
.box,.note,#ok{border-radius:28px}
.cmp .r.us{border-radius:20px;border-left:0;padding-left:24px;padding-right:24px}
input,select{border-radius:14px}
.stk:not(.hero),.ch{border-radius:32px 32px 0 0}
.nav{top:12px;left:12px;right:12px;border-radius:999px;border:1px solid rgba(255,255,255,.08);background:rgba(16,16,16,.55);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px)}
.nav.on{background:rgba(16,16,16,.82);border-color:rgba(255,255,255,.1)}
.nav .wrap{height:64px;max-width:none;padding:0 8px 0 24px}
.btn::after{content:"→";display:grid;place-items:center;width:40px;height:40px;margin-right:-22px;border-radius:50%;background:#fff;color:var(--red);font-size:17px;line-height:1}
.btn{padding:0 28px 0 26px}
.nav .btn::after{width:34px;height:34px;margin-right:-14px}
.chips{display:flex;gap:8px;flex-wrap:wrap}
.chip{padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.04);font:500 13px/20px var(--body);color:#d4d4d4}
.hero{padding:12px}
.hero .card2{position:absolute;inset:12px;border-radius:32px;overflow:hidden}
.hero::after{inset:12px;border-radius:32px}
@media (min-width:900px){.ch .fr{border-radius:28px}}
@media (max-width:899px){
 .nav{top:10px;left:10px;right:10px} .nav .wrap{height:48px;padding:0 6px 0 16px} .logo{font-size:19px}
 .hero{padding:0 0 40px}
 .hero .card2{position:relative;inset:auto;margin:70px 10px 0;border-radius:28px;height:56svh;min-height:400px}
 .hero picture{position:absolute;inset:0;height:100%;min-height:0} .hero picture img{object-position:55% 12%}
 .hero .shade{display:none}
 .hero::after{display:none}
 .hero .wrap{margin-top:28px;position:relative;z-index:2}
 h1{font-size:44px} h2{font-size:38px}
 .lead{font-size:17px;line-height:26px}
 .go{gap:16px}
 .btn{min-height:54px}
 .stk{position:relative!important;top:auto!important}
 .ch{display:flex;flex-direction:column;padding:72px 10px 86px}
 .ch .tx{position:static!important;transform:none!important;padding:0 6px;left:auto;right:auto}
 .ch .fr{position:relative;inset:auto;flex:1;min-height:0;margin-top:20px;border-radius:24px}
 .ch .fr img{object-position:50% 35%}
 .ch .fr::after{display:none} .ch .amb{display:none}
 .ch[data-p=c]{justify-content:center}
 .tx .disp{font-size:34px} .tx p:not(.disp){margin-top:12px;font-size:16px;line-height:24px} .tx .sign{font-size:22px!important;margin-top:14px}
 .ch[data-p=c] .tx .disp{font-size:40px}
}
"""

VIDS = [
    ('io-non-esisto', "Io non esisto", "Pubblicità parlata · 35 s", "Wairen in felpa nera parla in camera, sopra la scritta Questo uomo non esiste"),
    ('strumento', "Sono solo uno strumento", "Cambi scena con lo schiocco · 64 s", "Wairen cammina nell'atrio di un palazzo di vetro"),
    ('ragiona', "Ragiona", "Monologo da teatro · 47 s", "Wairen parla su un palco vuoto, con le poltrone rosse dietro"),
    ('non-e-il-prezzo', "Non è il prezzo", "Spot da film · 50 s", "Un imprenditore seduto di spalle, Wairen in piedi in fondo a un capannone"),
    ('telefonata', "La telefonata che vende", "Cortometraggio · 91 s", "Wairen al telefono in un ufficio anni Ottanta, i colleghi lo guardano"),
]
CARS = [
    ('c1', "Notizia: l'IA che ti scrive per prima", "Wairen di sera davanti alla finestra, titolo Questa IA ti scrive prima lei"),
    ('c2', "Tutorial: la tua città in 3D", "Wairen in piedi accanto al plastico di una città, titolo La tua città in 3D"),
    ('c3', "Tutorial: i video scritti in chat", "Wairen alla scrivania con lo studio di montaggio, titolo Fai i video scrivendo in chat"),
    ('c4', "Notizia: l'IA regalata a 400 persone", "Wairen in un'aula piena di pacchi regalo, titolo Hanno regalato l'IA a 400 persone"),
]
STEPS = [
    ('w06', "Scegliamo la prima voce", "Fissiamo insieme cosa saprai costruire alla fine, e lo mettiamo per iscritto.", "Wairen cerchia di rosso una riga della lista appesa al muro"),
    ('w07', "La costruisci tu", "Impari usando l'IA sulla tua cosa vera: provi, correggi e ogni volta capisci perché.", "Wairen seduto accanto a una persona al portatile, indica lo schermo"),
    ('w08', "Colleghiamo gli strumenti", "Li mettiamo in fila, così lavorano uno dopo l'altro fino al lavoro finito.", "Wairen collega con un cavo rosso portatile, fotocamera, telefono e una casetta"),
    ('w09', "Poi la rifai da solo", "Quando hai finito sai rifarla, e passi alla voce dopo senza dipendere da nessuno.", "Wairen si allontana da un grande plastico bianco finito, all'alba"),
]
FAQ = [
    ("Quanto costa?", "Dipende da quante persone siete e da cosa vuoi costruire: in un posto entrano fino a 8 persone, che si dividono la spesa. Te lo diciamo in chiamata, con i numeri davanti."),
    ("Devo saper programmare?", "No. Devi saper spiegare cosa vuoi, come lo spiegheresti a un collega bravo. Il resto lo impari facendo, sulla tua cosa."),
    ("Ho già fatto un corso e non mi è servito", "Un corso ti spiega gli strumenti uno alla volta e poi ti lascia solo. Qui costruisci una cosa tua dall'inizio alla fine, con qualcuno accanto, finché non la sai rifare."),
    ("Quanto tempo mi serve?", "Dipende dalla voce che scegli. Lo stabiliamo insieme in chiamata, con un calendario che sta dentro la tua settimana vera."),
    ("E se non ci arrivo?", "All'inizio fissiamo insieme il traguardo e lo scriviamo. Se non ci arrivi, continuiamo con te finché non ci arrivi."),
    ("Online o in sede?", "Online, affiancato sul tuo progetto, se sei da solo. In sede, nella tua azienda, se siete una squadra."),
    ("Chi è Wairen?", "Un personaggio creato con l'intelligenza artificiale: viso, voce, video e foto. In chiamata e durante il percorso ti affiancano persone vere."),
]

def vid(k, t, s, a, i):
    tag = '<span class="tag">Video</span>' if i == 0 else ''
    return (f'<figure class="vf rv"><div class="vc">{tag}<video muted loop playsinline preload="none" poster="vid/{k}.webp" aria-label="{a}">'
            f'<source src="vid/{k}.mp4" type="video/mp4"></video></div><figcaption class="cap"><b>{t}</b><span>{s}</span></figcaption></figure>')

reel = ''.join(vid(*v, i) for i, v in enumerate(VIDS))
cars = ''.join(f'<figure class="rv"><div class="ph"><img src="img/{k}.webp" alt="{a}" loading="lazy" width="720" height="900"></div><figcaption>{t}</figcaption></figure>' for k, t, a in CARS)
steps = ''.join(f'<article class="step rv"><div class="ph"><img src="img/{i}.webp" alt="{a}" loading="lazy" width="1080" height="1920"></div><span class="n">0{n+1}</span><h3>{h}</h3><p>{p}</p></article>' for n, (i, h, p, a) in enumerate(STEPS))
faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

html = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wairen · La lista che rimandi, costruiscila</title>
<meta name="description" content="Il sito, l'app, i video che rimandi da anni: impari a costruirli con l'intelligenza artificiale, sul tuo progetto vero, con qualcuno accanto. 4 posti a gennaio. Prenota la chiamata.">
<meta property="og:title" content="La lista che rimandi, costruiscila">
<meta property="og:description" content="Impari a costruire con l'intelligenza artificiale sul tuo progetto vero. 4 posti a gennaio.">
<meta property="og:image" content="img/og.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#070707">
<link rel="preload" href="font/bricolage-grotesque-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="font/inter-tight-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23d7141e'/%3E%3Ctext x='16' y='24' font-family='Impact,Arial' font-size='22' fill='white' text-anchor='middle'%3EW%3C/text%3E%3C/svg%3E">
<style>{css}</style>
</head>
<body>
<nav class="nav" id="nav"><div class="wrap">
 <a class="logo" href="#top">wairen<b>.</b></a>
 <ul class="links"><li><a href="#lavori">I lavori</a></li><li><a href="#tutto">Cosa costruisci</a></li><li><a href="#metodo">Il metodo</a></li><li><a href="#percorso">Il percorso</a></li><li><a href="#domande">Domande</a></li></ul>
 <a class="btn" href="#prenota">Prenota la chiamata</a>
</div></nav>

<header class="hero stk" id="top">
 <div class="card2"><picture><source media="(min-width:900px)" srcset="img/w02.webp"><img src="img/w01.webp" alt="Wairen alla scrivania di notte, sotto una lampada, con una lista scritta a mano" fetchpriority="high"></picture><div class="shade"></div></div>
 <div class="wrap">
  <h1>La lista che rimandi, <em>costruiscila.</em></h1>
  <p class="lead">Gestionali, app, ricerche, pubblicità, video: impari a costruirli con l'intelligenza artificiale, e poi li gestisci da solo.</p>
  <div class="go"><a class="btn" href="#prenota">Prenota la chiamata</a><div class="chips"><span class="chip">4 posti a gennaio</span><span class="chip">Online o in sede</span></div></div>
 </div>
</header>

<section class="ch" data-p="t"><div class="amb" style="background-image:url(img/w15.webp)"></div><div class="fr"><img src="img/w15.webp" alt="A sinistra una fila di persone che compra scatole grigie, a destra Wairen al banco di lavoro" loading="lazy"></div><div class="tx rv"><p class="disp">Le regole <em>sono cambiate.</em></p><p>Fino a ieri, per un sito, un video o un'app servivano un'agenzia, un budget e mesi di attesa. Oggi gli strumenti per costruirli esistono e costano poco.</p><p class="sign">Tu da che parte stai?</p></div></section>
<section class="ch" data-p="t"><div class="amb" style="background-image:url(img/w03.webp)"></div><div class="fr"><img src="img/w03.webp" alt="Wairen tiene una lista scritta a mano lunghissima che si srotola lungo un corridoio" loading="lazy"></div><div class="tx rv"><p class="disp">Ce l'hai anche tu, <em>una lista così.</em></p><p>Il sito da rifare, l'app per le prenotazioni, i video che vedi fare agli altri.</p></div></section>
<section class="ch" data-p="b"><div class="amb" style="background-image:url(img/w04.webp)"></div><div class="fr"><img src="img/w04.webp" alt="Wairen in poltrona mentre centinaia di scontrini gli piovono addosso" loading="lazy"></div><div class="tx rv"><p class="disp">Ogni anno <em>un pezzo nuovo.</em></p><p>Il corso, il programma del momento, il preventivo dell'agenzia. E la lista resta uguale.</p></div></section>
<section class="ch card" data-p="c"><div class="tx rv"><p class="disp">Non è colpa tua. <em>È il sistema dei pezzi.</em></p><p>Chi ti vende un pezzo alla volta guadagna proprio quando torni a ricomprarne un altro.</p></div></section>
<section class="ch" data-p="t"><div class="amb" style="background-image:url(img/w05.webp)"></div><div class="fr"><img src="img/w05.webp" alt="Wairen in un capannone buio tra computer e telecamere scollegati, con due cavi rossi in mano" loading="lazy"></div><div class="tx rv"><p class="disp">Gli strumenti ci sono. <em>Nessuno li collega.</em></p><p>Quello che manca è sapere come si ragiona con l'IA e come si mettono in fila gli strumenti, fino al lavoro finito.</p></div></section>
<section class="stk" id="lavori">
 <div class="wrap">
  <div class="head rv">
   <h2>Io non esisto. <em>Guarda cosa ho fatto.</em></h2>
   <p class="mu">Viso, voce, video, foto e caroselli: è tutto costruito con l'intelligenza artificiale, con lo stesso metodo che impari tu.</p>
  </div>
  <div class="reel" id="reel">{reel}</div>
  <div class="cars">{cars}</div>
  <div class="extra">
   <figure class="ph rv"><img src="img/profilo.webp" alt="Wairen su fondo rosso con il dito sulle labbra, la foto del suo profilo" loading="lazy" width="800" height="800"></figure>
   <div class="note rv">
    <p class="disp">Anche questa pagina <em>è fatta con l'IA.</em></p>
    <p>Le foto, i testi e il codice di questo sito sono stati costruiti con l'intelligenza artificiale. Se ci siamo riusciti con un personaggio che non esiste, pensa a cosa puoi costruire tu con la tua lista.</p>
    <div class="stats"><div><b>5</b><span>video da film</span></div><div><b>4</b><span>caroselli</span></div><div><b>1</b><span>sito intero</span></div></div>
   </div>
  </div>
 </div>
</section>

<section class="alt stk" id="tutto">
 <div class="wrap">
  <div class="head rv">
   <h2>Non solo video. <em>Puoi costruire tutto.</em></h2>
   <p class="mu">Con lo stesso metodo abbiamo costruito gestionali, app per aziende che oggi se le gestiscono da sole, ricerche e pubblicità automatizzate. Ecco cosa puoi mettere nella tua lista.</p>
  </div>
  <div class="tiles"><article class="tile2 rv"><div class="ph"><img src="img/t1.webp" alt="Wairen: Gestionali su misura" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">01</span><h3>Gestionali su misura</h3><p>Clienti, ordini, magazzino, turni: il programma fatto sulla tua azienda, non il contrario.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t2.webp" alt="Wairen: App per l'azienda" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">02</span><h3>App per l'azienda</h3><p>Le abbiamo costruite per aziende che oggi le gestiscono e le modificano da sole.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t3.webp" alt="Wairen: Ricerche fatte dall'IA" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">03</span><h3>Ricerche fatte dall'IA</h3><p>Concorrenti, mercato, prezzi: le fai fare all'IA e ti torna un rapporto pronto da leggere.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t4.webp" alt="Wairen: Pubblicità che lavorano da sole" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">04</span><h3>Pubblicità che lavorano da sole</h3><p>Testi, immagini e controllo delle campagne, collegati e automatizzati.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t5.webp" alt="Wairen: Siti e pagine che vendono" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">05</span><h3>Siti e pagine che vendono</h3><p>Come questa: scritta, disegnata e messa online con l'IA.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t6.webp" alt="Wairen: Video e foto" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">06</span><h3>Video e foto</h3><p>Spot, contenuti e un personaggio come me, con la sua voce.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t7.webp" alt="Wairen: Contenuti per i social" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">07</span><h3>Contenuti per i social</h3><p>Caroselli, storie e piani del mese, preparati in automatico.</p></div></article><article class="tile2 rv"><div class="ph"><img src="img/t8.webp" alt="Wairen: Tutto collegato" loading="lazy" width="900" height="1125"></div><div class="tt"><span class="n2">08</span><h3>Tutto collegato</h3><p>Gli strumenti che si passano il lavoro uno con l'altro, senza che tu debba copiare e incollare.</p></div></article></div>
  <div class="go rv" style="margin-top:48px"><a class="btn" href="#prenota">Dimmi cosa vuoi costruire</a></div>
 </div>
</section>
<section class="alt stk" id="metodo">
 <div class="wrap">
  <div class="head rv">
   <h2>Dalla lista al <em>lavoro finito.</em></h2>
   <p class="mu">Non ti diamo un altro pezzo: impari a costruire partendo da una cosa che ti serve davvero.</p>
  </div>
  <div class="steps">{steps}</div>
 </div>
</section>

<section class="stk" id="confronto">
 <div class="wrap">
  <h2 class="rv">Perché non è <em>un altro corso.</em></h2>
  <p class="lead rv">Per costruire la tua lista hai quattro strade. Tre le conosci già.</p>
  <div class="cmp rv">
   <div class="r"><h3><s>Il corso a ore</s></h3><p>Ti spiega gli strumenti uno alla volta. Finite le ore, resti da solo davanti alla tua cosa.</p></div>
   <div class="r"><h3><s>L'agenzia</s></h3><p>Lo fa al posto tuo. Comodo, ma per ogni modifica dipendi da qualcun altro.</p></div>
   <div class="r"><h3><s>I video gratis</s></h3><p>Tanti trucchi salvati, nessun lavoro finito.</p></div>
   <div class="r us"><h3>Costruirla con qualcuno accanto</h3><p>Costruisci la tua cosa vera finché è finita e la sai rifare. Poi è tua, e lo è anche il metodo.</p></div>
  </div>
 </div>
</section>

<section class="alt stk" id="percorso">
 <div class="wrap offer">
  <div class="rv">
   <h2>Il percorso di <em>gennaio.</em></h2>
   <p class="lead">Non lezioni da guardare: ti affianchiamo mentre costruisci, finché non è finita e la sai rifare da solo.</p>
   <ul class="incl">
    <li>Affiancamento sul tuo progetto vero, una voce alla volta</li>
    <li>Gli strumenti scelti e collegati insieme a te, fino al lavoro finito</li>
    <li>Online se sei da solo, in sede se siete una squadra</li>
    <li>Fino a 8 persone nello stesso posto, che si dividono la spesa</li>
   </ul>
  </div>
  <div class="box rv">
   <div class="nums"><div><b>4</b><span>posti a gennaio</span></div><div><b>8</b><span>persone al massimo per posto</span></div><div><b>1</b><span>traguardo scritto insieme</span></div></div>
   <div class="promise"><strong>Se non ci arrivi, continuiamo.</strong><p>All'inizio fissiamo insieme cosa saprai costruire. Se non ci arrivi, andiamo avanti con te finché non ci arrivi.</p></div>
   <p class="small">Il prezzo dipende da quante persone siete e da cosa vuoi costruire: te lo diciamo in chiamata.</p>
   <a class="btn" href="#prenota">Prenota la chiamata</a>
  </div>
 </div>
</section>

<section class="ch" data-p="b"><div class="amb" style="background-image:url(img/w12.webp)"></div><div class="fr"><img src="img/w12.webp" alt="Wairen all'alba su un tetto con la lista tutta spuntata in rosso" loading="lazy"></div><div class="tx rv"><p class="disp">Il 31 gennaio <em>la riapri.</em></p><p>E la prima voce è spuntata, fatta con le tue mani. Sai già come fare la seconda.</p></div></section>
<section class="ch" data-p="t"><div class="amb" style="background-image:url(img/w13.webp)"></div><div class="fr"><img src="img/w13.webp" alt="Wairen seduto a terra accanto a un cassettone impolverato, fogli del calendario sparsi" loading="lazy"></div><div class="tx rv"><p class="disp">La lista non si accorcia <em>da sola.</em></p><p>Oppure la rimetti nel cassetto e tra un anno la riapri uguale.</p><p><a class="btn" href="#prenota">Prenota la chiamata</a></p></div></section>
<section class="stk" id="prenota">
 <div class="wrap form">
  <div class="rv">
   <h2>Prenota la <em>chiamata.</em></h2>
   <p class="lead">Ci racconti la tua lista, ti spieghiamo come funziona e quanto costa nel tuo caso. Se il percorso non fa per te, te lo diciamo subito.</p>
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
    <label class="ck" for="mkt"><input type="checkbox" id="mkt"> Voglio ricevere anche le novità di Wairen (facoltativo).</label>
    <div><button class="btn" type="submit">Prenota la chiamata</button></div>
    <p id="err" role="alert"></p>
   </form>
   <div id="ok" role="status"><strong>Fatto. Ti chiamiamo noi.</strong>Intanto tieni a portata di mano la tua lista: partiamo da lì.</div>
  </div>
  <figure class="ph rv"><img src="img/w14.webp" alt="Wairen porge la cornetta di un telefono rosso" loading="lazy" width="1080" height="1920"></figure>
 </div>
</section>

<section class="alt stk" id="domande">
 <div class="wrap faq">
  <h2 class="rv">Le domande <em>di adesso.</em></h2>
  <div class="rv">{faq}</div>
 </div>
</section>

<footer>
 <div class="wrap">
  <a class="logo" href="#top">WAIREN<b>.</b></a>
  <div>
   <p>Wairen è un personaggio generato con l'intelligenza artificiale. Le foto e i video di questa pagina sono creati con l'IA. I risultati dipendono dal progetto scelto e dal tuo impegno.</p>
   <p style="margin-top:12px"><a href="#prenota">Prenota la chiamata</a> · <a href="#domande">Domande</a> · Informativa privacy · Cookie · © 2026 Wairen</p>
  </div>
 </div>
</footer>
<a class="btn" id="fix" href="#prenota">Prenota la chiamata</a>
<script>
{{
const nav=document.getElementById('nav'),fix=document.getElementById('fix'),pren=document.getElementById('prenota');
const onScroll=()=>{{nav.classList.toggle('on',scrollY>40);const pr=pren.getBoundingClientRect();
 fix.classList.toggle('on',scrollY>innerHeight*.9&&!(pr.top<innerHeight&&pr.bottom>0));}};
addEventListener('scroll',onScroll,{{passive:true}});onScroll();
const stk=[...document.querySelectorAll('.stk')];
const pin=()=>stk.forEach(el=>{{el.style.top=Math.min(0,innerHeight-el.offsetHeight)+'px'}});
pin();addEventListener('resize',pin);addEventListener('load',pin);new ResizeObserver(pin).observe(document.body);
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.15}});
document.querySelectorAll('.rv,.ch').forEach(s=>io.observe(s));
const vo=new IntersectionObserver(es=>es.forEach(e=>{{const v=e.target;if(e.isIntersecting){{v.play().catch(()=>{{}})}}else v.pause()}}),{{threshold:.4}});
document.querySelectorAll('video').forEach(v=>vo.observe(v));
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
open(OUT, 'w').write(html)
print(len(html))
