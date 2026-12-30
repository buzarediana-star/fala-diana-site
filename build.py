#!/usr/bin/env python3
"""Génère le site statique Fala Diana (FR + PT-BR)."""
import os, json

SITE = "https://www.fala-diana.com"
APPSTORE = "https://apps.apple.com/fr/app/faladiana/id6762306241"
APPSTORE_BR = "https://apps.apple.com/br/app/faladiana/id6762306241"
PLAY = "https://play.google.com/store/apps/details?id=fala.diana.off&referrer=utm_source%3Dfala-diana.com%26utm_medium%3Dsite"
_CF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "contact.txt")
CONTACT = os.environ.get("FD_CONTACT") or (open(_CF).read().strip() if os.path.exists(_CF) else "contact@fala-diana.com")  # adresse de contact : data/contact.txt (confirmée par Diana le 27/12/2026)
QFR = [{"q": "Que veut dire « esquisito » ?", "o": ["Exquis", "Bizarre", "Délicieux"], "a": 1, "e": "« Esquisito » = bizarre. Pour un plat exquis, dis « delicioso » !"}, {"q": "Sur une porte, « PUXE » veut dire…", "o": ["Poussez", "Tirez", "Entrée"], "a": 1, "e": "« Puxar » = tirer. Pour pousser : « empurrar »."}, {"q": "« Que chato ! », ça veut dire…", "o": ["Quel joli chat !", "Que c'est pénible !", "Quel château !"], "a": 1, "e": "« Chato » = pénible, ennuyeux. Le chat, c'est « o gato »."}, {"q": "Au Brésil, « o presunto », c'est…", "o": ["Le suspect", "Le jambon", "Le président"], "a": 1, "e": "« O presunto » = le jambon. Le suspect, c'est « o suspeito »."}]
QPT = [{"q": "O que quer dizer « attendre »?", "o": ["Atender", "Esperar", "Entender"], "a": 1, "e": "« Attendre » = esperar. Atender o telefone: « répondre »."}, {"q": "Em francês, « embrasser » é…", "o": ["Abraçar", "Beijar", "Embrulhar"], "a": 1, "e": "« Embrasser » = beijar! Abraçar: « serrer dans ses bras »."}, {"q": "« Le sol », em francês, é…", "o": ["O sol", "O chão", "O sal"], "a": 1, "e": "« Le sol » = o chão. O sol é « le soleil »."}, {"q": "« Un pote » é…", "o": ["Um pote", "Um amigo", "Um copo"], "a": 1, "e": "« Un pote » = um amigo, um parceiro. Um pote: « un pot »."}]
MARQ_FR = ''.join(f'{a} <b>≠</b> {b} &nbsp;★&nbsp; ' for a,b in [('esquisito','exquis'),('puxe','poussez'),('chato','un chat'),('a propina','la propine'),('o presunto','le présumé'),('a oficina','l\'officine'),('casar','casser'),('a cola','le cola'),('acordar','accorder')])
MARQ_PT = ''.join(f'{a} <b>≠</b> {b} &nbsp;★&nbsp; ' for a,b in [('attendre','atender'),('embrasser','abraçar'),('le collège','o colégio'),('la tombe','o tombo'),('le sol','o sol'),('un pote','um pote'),('le magazine','a loja'),('la carte','a carta'),('le raisin','a passa')])
OUT = os.path.dirname(os.path.abspath(__file__))

T = {
  'fr': dict(lang='fr', nav=[('Apprendre le portugais', 'apprendre-portugais-bresil.html'), ('Faux amis', 'faux-amis-portugais-francais.html'), ('CELPE-Bras', 'celpe-bras.html'), ('Blog', 'blog/')],
             other=('🇧🇷 Português', 'pt/'), dl='Télécharger', ios="Télécharger sur l'App Store", android='Disponible sur Google Play',
             footer_tag="Fala Diana, l'appli créée en Guyane pour passer du français au portugais du Brésil… et inversement.",
             legal='Mentions légales', privacy='Confidentialité', social='Suis-nous', faux_k='LE FAUX-AMI DU JOUR'),
  'pt': dict(lang='pt-BR', nav=[('Aprender francês', 'aprender-frances.html'), ('Falsos amigos', 'falsos-amigos-frances-portugues.html'), ('Blog', 'blog/')],
             other=('🇫🇷 Français', '../'), dl='Baixar', ios='Baixar na App Store', android='Disponível no Google Play',
             footer_tag='Fala Diana, o app criado na Guiana Francesa para passar do português ao francês… e vice-versa.',
             legal='Aviso legal', privacy='Privacidade', social='Siga a gente', faux_k='O FALSO AMIGO DO DIA'),
}

def page(path, lang, title, desc, body, faux=None, jsonld=None, alt=None):
    t = T[lang]
    depth = path.count('/')
    root = '../' * depth
    nav = ''.join(f'<a href="{root}{h}" class="hide-m">{n}</a>' if i < 3 else f'<a href="{root}{h}">{n}</a>' for i, (n, h) in enumerate(t['nav']))
    if lang == 'pt':
        nav = ''.join(f'<a href="{root}pt/{h}" class="hide-m">{n}</a>' for n, h in t['nav'])
        other = f'<div class="seg" role="group" aria-label="Choisir la langue / Escolher o idioma"><a href="{root}" lang="fr" title="Je parle français, j\'apprends le portugais">🇫🇷→🇧🇷</a><span aria-current="true" title="Falo português, quero aprender francês">🇧🇷→🇫🇷</span></div>'
        home = f'{root}pt/'
        ios = APPSTORE_BR
    else:
        other = f'<div class="seg" role="group" aria-label="Choisir la langue / Escolher o idioma"><span aria-current="true" title="Je parle français, j\'apprends le portugais">🇫🇷→🇧🇷</span><a href="{root}pt/" lang="pt-BR" title="Falo português, quero aprender francês">🇧🇷→🇫🇷</a></div>'
        home = f'{root}' if root else './'
        ios = APPSTORE
    PTBAR = '' if lang == 'pt' else f'<div class="ptbar" hidden style="background:#1F7A4D;color:#fff;font-weight:600;font-size:.95rem"><div class="wrap" style="display:flex;align-items:center;gap:12px;padding-top:10px;padding-bottom:10px"><a href="{root}pt/" lang="pt-BR" style="color:#fff;flex:1;min-height:44px;display:flex;align-items:center">🇧🇷 Você é brasileiro? Veja o site em português →</a><button type="button" class="ptbar-x" aria-label="Fechar" style="background:none;border:0;color:#fff;font-size:1.4rem;min-width:44px;min-height:44px;cursor:pointer">×</button></div></div>\n'
    if body.lstrip().startswith('<section class="page-hero"><div class="wrap article">'):
        i = body.find('class="lead"')
        cut = body.find('</p>', i) + 4 if i != -1 else body.find('</h1>') + 5
        body = body[:cut] + '</div></section>\n<section><div class="wrap article">' + body[cut:]
    faux_html = ''
    if faux:
        k, w, a, b = faux
        faux_html = f'''<section><div class="wrap"><div class="faux reveal"><div class="k">{t['faux_k']}</div>
<div class="w">{w}</div><p>{a}</p><p class="pt">{b}</p></div></div></section>'''
    canonical = f'{SITE}/{path}'.replace('index.html', '')
    alt_links = ''
    if alt:
        for hl, href in alt:
            alt_links += f'<link rel="alternate" hreflang="{hl}" href="{SITE}/{href}">\n'
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ''
    html = f'''<!DOCTYPE html>
<html lang="{t['lang']}" class="nojs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{alt_links}<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4EDE1">
<meta http-equiv="Content-Security-Policy" content="__CSP__">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" href="{root}assets/favicon.png">
<link rel="preload" href="{root}fonts/lora.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/style.css?v=8">
{ld}
</head>
<body class="{'br' if lang=='fr' else 'fr'}">
<div class="progress" aria-hidden="true"></div>
<header class="top"><div class="wrap">
<a href="{home}" aria-label="Fala Diana, accueil"><img src="{root}assets/logo.png" alt="Logo Fala Diana" width="48" height="48"></a>
<nav>{nav}{other}<a class="btn acc" href="#telecharger">{t['dl']}</a></nav>
</div></header>
{PTBAR}<main>
{body}
{faux_html}
<section id="telecharger" class="cta"><div class="wrap">
<h2>{"Prêt(e) à te lancer ?" if lang=='fr' else 'Bora começar?'}</h2>
<p class="lead">{"Les premières leçons sont gratuites. Tu essaies, tu vois si ça te plaît." if lang=='fr' else 'As primeiras aulas são gratuitas. Experimente e veja se gosta.'}</p>
<div class="btns" style="justify-content:center">
<a class="btn light" href="{ios}" rel="noopener"> {t['ios']}</a>
<a class="btn light" href="{PLAY}" rel="noopener">▶ {t['android']}</a>
</div></div></section>
</main>
<a class="mbar" href="#telecharger">📲 {"Télécharger l'appli gratuitement" if lang=='fr' else 'Baixar o app grátis'}</a>
<footer><div class="wrap">
<div style="max-width:420px"><img src="{root}assets/logo.png" alt="" width="64" height="64" style="margin-bottom:8px;background:#fff;border-radius:50%"><p>{t['footer_tag']}</p></div>
<div><strong>{t['social']}</strong><br>
<a href="https://www.instagram.com/fala.diana/" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/1442708308919218" rel="noopener">Facebook</a> · <a href="https://www.tiktok.com/@fala.diana" rel="noopener">TikTok</a></div>
<div><a href="{root}{'pt/aviso-legal.html' if lang=='pt' else 'mentions-legales.html'}">{t['legal']}</a><br><a href="{root}{'pt/privacidade.html' if lang=='pt' else 'confidentialite.html'}">{t['privacy']}</a><br><a href="{root}{'pt/condicoes-gerais.html' if lang=='pt' else 'cgv-cours.html'}">{'Condições gerais das aulas' if lang=='pt' else 'CGV des cours'}</a><br>© 2026 Fala Diana</div>
</div></footer>
<script>
document.documentElement.classList.remove('nojs');
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.12}});
document.querySelectorAll('.reveal').forEach((el,k)=>{{const sib=[...el.parentElement.children].filter(x=>x.classList.contains('reveal'));el.style.setProperty('--d',(sib.indexOf(el)*70)+'ms');io.observe(el)}});
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pg=document.querySelector('.progress'),mb=document.querySelector('.mbar'),rt=document.querySelector('.route .map'),hero=document.querySelector('.hero,.page-hero'),cta=document.getElementById('telecharger');
let vis={{h:true,c:false}};const io2=new IntersectionObserver(es=>{{es.forEach(e=>{{if(e.target===hero)vis.h=e.isIntersecting;else vis.c=e.isIntersecting}});mb&&mb.classList.toggle('on',!vis.h&&!vis.c)}});hero&&io2.observe(hero);cta&&io2.observe(cta);
const tick=()=>{{const d=document.documentElement,p=d.scrollTop/((d.scrollHeight-d.clientHeight)||1);pg&&(pg.style.transform='scaleX('+p+')');if(rt){{const r=rt.getBoundingClientRect(),v=Math.min(1,Math.max(0,(innerHeight-r.top)/(innerHeight*0.8)));rt.style.setProperty('--p',v)}}}};addEventListener('scroll',()=>requestAnimationFrame(tick),{{passive:true}});tick();
if(rt){{const path=rt.querySelector('path'),pl=rt.querySelector('.plane'),L=path.getTotalLength();path.style.strokeDasharray=L;const mv=()=>{{const v=+getComputedStyle(rt).getPropertyValue('--p')||0;path.style.strokeDashoffset=L*(1-v);const pt=path.getPointAtLength(L*v),bb=rt.getBoundingClientRect();pl.style.transform='translate('+(pt.x/1000*bb.width)+'px,'+(pt.y/160*bb.height)+'px) translate(-50%,-60%)'}};addEventListener('scroll',()=>requestAnimationFrame(mv),{{passive:true}});addEventListener('resize',mv);mv()}}
document.querySelectorAll('.tw').forEach(el=>{{const W=JSON.parse(el.dataset.w);if(RM){{el.textContent=W[0];return}}let i=0,j=0,del=false;const step=()=>{{const w=W[i];el.textContent=w.slice(0,j);if(!del&&j<w.length){{j++;setTimeout(step,70)}}else if(!del){{del=true;setTimeout(step,1600)}}else if(j>0){{j--;setTimeout(step,35)}}else{{del=false;i=(i+1)%W.length;setTimeout(step,300)}}}};step()}});
{{const Y=document.querySelector('.yts');if(Y){{const fr=Y.dataset.lang==='fr',R=Y.dataset.root;const card=(v,f)=>{{const b=document.createElement('button');b.type='button';b.className='yt'+(f?' feat':'');b.dataset.id=v.id;b.setAttribute('aria-label',(fr?'Lire la vidéo : ':'Assistir ao vídeo: ')+v.title);const i=document.createElement('img');i.src=v.thumb.startsWith('http')?v.thumb:R+v.thumb;i.alt='';i.loading='lazy';i.width=360;i.height=640;b.append(i);if(f){{const n=document.createElement('span');n.className='yt-new';n.textContent='🆕 '+(fr?'Nouvelle vidéo':'Vídeo nova');b.append(n)}}const p=document.createElement('span');p.className='play';b.append(p);const t=document.createElement('span');t.className='yt-t';t.textContent=v.title;b.append(t);return b}};fetch(R+'data/videos.json',{{cache:'no-store'}}).then(r=>r.json()).then(A=>{{const now=new Date().toISOString(),M=A.filter(v=>(v.lang===Y.dataset.lang||v.lang==='both')&&v.published<=now);if(!M.length)return;const a=document.createElement('div');a.className='yt-main';a.append(card(M[0],true));const m=document.createElement('div');m.className='yt-more';M.slice(1,7).forEach(v=>m.append(card(v)));Y.replaceChildren(a,m)}}).catch(()=>{{}});Y.addEventListener('click',e=>{{const b=e.target.closest('.yt');if(!b)return;const f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1&playsinline=1&rel=0';f.title=b.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.className='yt-frame'+(b.classList.contains('feat')?' feat':'');b.replaceWith(f)}})}}}}
{{const z=document.querySelector('.quiz');if(z){{const Q=JSON.parse(z.dataset.q);let i=0;const q=z.querySelector('.q'),o=z.querySelector('.opts'),f=z.querySelector('.fb'),n=z.querySelector('.next');
const show=()=>{{const c=Q[i];q.textContent=c.q;f.textContent='';n.hidden=true;o.innerHTML='';c.o.forEach((t,k)=>{{const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{{o.querySelectorAll('button').forEach((x,j)=>{{x.disabled=true;if(j===c.a)x.classList.add('ok')}});if(k!==c.a)b.classList.add('ko');f.textContent=(k===c.a?z.dataset.ok:z.dataset.ko)+' '+c.e;n.hidden=false}};o.appendChild(b)}})}};
n.onclick=()=>{{i=(i+1)%Q.length;show()}};show()}}}}
{{const P=document.querySelector('.ptbar');if(P){{let no=false;try{{no=localStorage.getItem('fd_ptbar')==='0'}}catch(e){{}}const langs=(navigator.languages||[navigator.language||'']).join(',').toLowerCase();if(!no&&/(^|,)pt/.test(langs))P.hidden=false;P.querySelector('.ptbar-x').onclick=()=>{{P.hidden=true;try{{localStorage.setItem('fd_ptbar','0')}}catch(e){{}}}}}}}}
{{const A='https://api.faladiana.app/api/site/events',N=navigator,L=document.documentElement.lang.startsWith('pt')?'pt':'fr';
let off=false;try{{off=localStorage.getItem('fd_noaudience')==='1'}}catch(e){{}}
if(N.doNotTrack==='1'||N.globalPrivacyControl)off=true;
const send=(e,name,src)=>{{if(off)return;try{{fetch(A,{{method:'POST',keepalive:true,headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{e,lang:L,page:location.pathname,name,src}})}}).catch(()=>{{}})}}catch(x){{}}}};
const src=(()=>{{const q=new URLSearchParams(location.search).get('utm_source');const r=(q||document.referrer||'').toLowerCase();if(!r)return'direct';
if(!q){{try{{if(new URL(r).host===location.host)return'site'}}catch(e){{}}}}
for(const k of['instagram','facebook','tiktok','youtube','google','bing','whatsapp','linkedin','threads'])if(r.includes(k)||(k==='facebook'&&(r.includes('fb.')||r.includes('fb.me')))||(k==='whatsapp'&&r.includes('wa.me')))return k;return'other'}})();
send('view',null,src);
const SEC={{hero:'hero',news:'news',route:'route',vids:'vids',faq:'faq',cta:'telecharger'}};const seen=new Set();
const io3=new IntersectionObserver(es=>es.forEach(en=>{{if(!en.isIntersecting)return;const n=en.target.dataset.sec;if(n&&!seen.has(n)){{seen.add(n);send('section',n)}}io3.unobserve(en.target)}}),{{threshold:.35}});
document.querySelectorAll('main section').forEach(sc=>{{let n=sc.id==='cours'?'cours':null;if(!n)for(const c in SEC)if(sc.classList.contains(c)){{n=SEC[c];break}}if(n){{sc.dataset.sec=n;io3.observe(sc)}}}});
document.addEventListener('click',ev=>{{const a=ev.target.closest('a,button');if(!a)return;const h=(a.getAttribute('href')||'').toLowerCase();let n=null;
if(h.includes('apps.apple.com'))n='appstore';else if(h.includes('play.google.com'))n='googleplay';else if(a.classList.contains('yt')||h.includes('youtube.com'))n='youtube';
else if(h.startsWith('mailto:'))n=/devis|orçamento|orcamento/i.test(a.textContent)?'devis':'contact';else if(h.includes('cgv')||h.includes('condicoes'))n='cgv';
else if(h.includes('wa.me')||h.includes('whatsapp'))n='whatsapp';else if(a.closest('.ptbar'))n='pt-banner';else if(a.closest('.seg,.pick'))n='lang-switch';
if(n)send('click',n)}},{{capture:true}});
document.querySelectorAll('[data-optout]').forEach(b=>{{const upd=()=>{{b.textContent=off?b.dataset.on:b.dataset.off}};upd();b.onclick=()=>{{off=!off;try{{off?localStorage.setItem('fd_noaudience','1'):localStorage.removeItem('fd_noaudience')}}catch(e){{}}upd()}}}})}}
</script>
</body></html>'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    import hashlib, base64, re as _re
    hs = ["'sha256-" + base64.b64encode(hashlib.sha256(m.encode()).digest()).decode() + "'" for m in _re.findall(r'<script>(.*?)</script>', html, _re.S)]
    csp = ("default-src 'self'; script-src 'self' " + ' '.join(hs) + "; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://i.ytimg.com; "
           "font-src 'self'; connect-src 'self' https://api.faladiana.app; frame-src https://www.youtube-nocookie.com; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests")
    html = html.replace('__CSP__', csp)
    open(full, 'w').write(html)
    return canonical

APP_LD = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "Fala Diana",
          "operatingSystem": "iOS, Android", "applicationCategory": "EducationalApplication",
          "inLanguage": ["fr", "pt-BR"],
          "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "EUR", "description": "Leçons gratuites"},
                     {"@type": "Offer", "price": "9.99", "priceCurrency": "EUR", "description": "Premium mensuel"}],
          "downloadUrl": [APPSTORE, PLAY]}

def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}


YT_CHANNEL = "https://www.youtube.com/@FalaDiana"
VIDS = {
 'fr': [("HtDJeL8yoEk","Qui est Diana ?"),("XR-BG7uwC34","« O caramelo » 🐶"),("YSdjXG_3wH0","« Comida a quilo » 🍛"),("TFzxgrBHLO0","Ton 1er « churrasco » 🔥")],
 'pt': [("Cn0FqAXWiFg","Quem é a Diana?"),("SwInYwRTNsM","No hotel na França 🏨")],
}
def _vcard(v, root, fr, feat=False):
    th = v["thumb"] if v["thumb"].startswith("http") else root + v["thumb"]
    lab = ('Lire la vidéo' if fr else 'Assistir ao vídeo') + ' : ' + v["title"]
    badge = (f'<span class="yt-new">🆕 {"Nouvelle vidéo" if fr else "Vídeo nova"}</span>' if feat else '')
    return (f'<button class="yt{" feat" if feat else ""}" type="button" data-id="{v["id"]}" aria-label="{lab}">'
            f'<img src="{th}" alt="" width="360" height="640" loading="lazy">{badge}<span class="play" aria-hidden="true"></span>'
            f'<span class="yt-t">{v["title"]}</span></button>')

def videos_html(lang, root):
    fr = lang == 'fr'
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    allv = json.load(open(os.path.join(OUT, 'data', 'videos.json')))
    mine = [v for v in allv if v['lang'] in (lang, 'both') and v['published'] <= now]
    cards = '<p class="yt-empty">' + ("Les premières vidéos arrivent très vite. Abonne-toi pour ne rien rater !" if fr else "Os primeiros vídeos chegam em breve. Inscreva-se para não perder nada!") + '</p>'
    if mine:
        cards = '<div class="yt-main">' + _vcard(mine[0], root, fr, True) + '</div><div class="yt-more">' + ''.join(_vcard(v, root, fr) for v in mine[1:7]) + '</div>'
    h2 = 'Les vidéos de <span class="hl">Diana</span> 🎬' if fr else 'Os vídeos da <span class="hl">Diana</span> 🎬'
    lead = ("Une minute, un mot, et tu ne l'oublies plus. Les Shorts de la chaîne YouTube Fala Diana." if fr
            else "Um minuto, uma palavra, e você não esquece mais. Os Shorts do canal Fala Diana no YouTube.")
    sub = "S'abonner sur YouTube" if fr else "Inscreva-se no YouTube"
    note = (f"La vidéo se charge depuis YouTube (Google) seulement quand tu cliques dessus : YouTube reçoit alors ton adresse IP et peut enregistrer des données de navigation. <a href=\"{root}confidentialite.html#youtube\">En savoir plus</a>" if fr
            else f"O vídeo só carrega do YouTube (Google) quando você clica nele: o YouTube recebe então o seu endereço IP e pode registrar dados de navegação. <a href=\"{root}pt/privacidade.html#youtube\">Saiba mais</a>")
    return f"""<section class="vids"><div class="wrap">
<h2 class="reveal">{h2}</h2><p class="lead reveal">{lead}</p>
<div class="yts" data-lang="{lang}" data-root="{root}">{cards}</div>
<div class="btns" style="justify-content:center"><a class="btn yt-btn" href="{YT_CHANNEL}" rel="noopener">▶ {sub} <span class="arr">→</span></a></div>
<p class="credit" style="text-align:center">{note}</p>
</div></section>"""


MOIS = {'fr': ['janv.','févr.','mars','avr.','mai','juin','juil.','août','sept.','oct.','nov.','déc.'],
        'pt': ['jan.','fev.','mar.','abr.','mai.','jun.','jul.','ago.','set.','out.','nov.','dez.']}
def _d(iso, lang):
    y, m, d = iso.split('-'); return f"{int(d)} {MOIS[lang][int(m)-1]} {y}"

def news_html(lang, root):
    fr = lang == 'fr'
    items = sorted(json.load(open(os.path.join(OUT, 'data', 'news.json'))), key=lambda n: n['date'], reverse=True)
    if not items: return ''
    def card(n, main=False):
        img = (f'<figure class="nw-img"><img src="{root}{n["image"]}" alt="" loading="lazy" width="800" height="313">'
               f'<figcaption>{n.get("credit","")}</figcaption></figure>') if n.get('image') else f'<div class="nw-ico" aria-hidden="true">{n["icon"]}</div>'
        cls = 'nw' + (' nw-main' if main else '') + (' nw-soon' if n['kind'] == 'soon' else '')
        return (f'<article class="{cls} reveal">{img}<div class="nw-body"><p class="nw-meta"><span class="nw-tag">{n["tag"][lang]}</span>'
                f'<time datetime="{n["date"]}">{_d(n["date"], lang)}</time></p><h3>{n["title"][lang]}</h3><p>{n["text"][lang]}</p></div></article>')
    h2 = 'Quoi de neuf dans <span class="hl">l\'appli</span> ? 🆕' if fr else 'Novidades no <span class="hl">app</span> 🆕'
    lead = ("Nouveaux métiers, nouvelles fonctions, rendez-vous à venir : tout ce qui arrive dans Fala Diana." if fr
            else "Novas profissões, novas funções, encontros que vêm por aí: tudo o que chega no Fala Diana.")
    return (f'<section class="news"><div class="wrap"><h2 class="reveal">{h2}</h2><p class="lead reveal">{lead}</p>'
            f'<div class="nws">{card(items[0], True)}<div class="nw-list">{"".join(card(n) for n in items[1:5])}</div></div></div></section>')

def route_html(lang):
    fr = lang == 'fr'
    h2 = ('De Cayenne à Rio, <span class="hl">en 35 escales</span>' if fr else 'Do A1 ao B2, <span class="hl">em 35 escalas</span>')
    lead = ("Dans l'appli, ton apprentissage est un voyage : chaque leçon est une escale, avec un thème du quotidien et une photo du vrai Brésil." if fr
            else "No app, o seu aprendizado é uma viagem: cada aula é uma escala, com um tema do dia a dia.")
    esc = 'escales' if fr else 'escalas'
    stops = [('A1','10',('Salutations, nombres, à table…' if fr else 'Cumprimentos, números, comida…'),'s1'),
             ('A2','10',('Le quotidien, les sorties…' if fr else 'O dia a dia, os passeios…'),'s2'),
             ('B1','10',('Raconter, donner ton avis…' if fr else 'Contar, dar a sua opinião…'),'s3'),
             ('B2','5',('Débattre, travailler…' if fr else 'Debater, trabalhar…'),'s4')]
    st = ''.join(f'<li class="stop {c} reveal"><b>{lv}</b><span><strong>{n} {esc}</strong>{t}</span></li>' for lv,n,t,c in stops)
    a = 'Cayenne' if fr else 'A1'; b = 'Rio' if fr else 'B2'
    free = ("Le niveau A1 est gratuit 🎁" if fr else "O nível A1 é grátis 🎁")
    return f"""<section class="route"><div class="wrap">
<h2 class="reveal">{h2}</h2><p class="lead reveal">{lead}</p>
<div class="map" aria-hidden="true"><svg viewBox="0 0 1000 160" preserveAspectRatio="none"><path id="rp" d="M30 120 C 200 10, 330 150, 500 80 S 800 10, 970 60" fill="none"/></svg>
<span class="pin p0">📍 {a}</span><span class="plane">✈️</span><span class="pin p1">🏁 {b}</span></div>
<ol class="stops">{st}</ol>
<p class="free reveal">{free}</p>
</div></section>"""

urls = []

# ---------------- FR : accueil ----------------
FAQ_FR = [
  ("L'appli Fala Diana est-elle gratuite ?", "Oui, les premières leçons sont gratuites. L'abonnement Premium (9,99 € par mois) débloque tout le contenu, sans publicité et sans engagement."),
  ("Pour qui est Fala Diana ?", "Pour les francophones qui apprennent le portugais du Brésil, et pour les Brésiliens qui apprennent le français, du niveau débutant (A1) au niveau B2."),
  ("Est-ce que je peux parler avec de vrais Brésiliens ?", "Oui. La Communauté te permet d'échanger avec des natifs, par message ou en appel, avec ou sans caméra."),
  ("L'appli prépare-t-elle au CELPE-Bras ?", "Oui, Fala Diana propose un espace de préparation au CELPE-Bras, l'examen officiel de portugais du Brésil."),
]
body = f'''
<section class="hero"><div class="confetti" aria-hidden="true"><i>🦜</i><i>🥥</i><i>☀️</i><i>🌴</i><i>💛</i><i>🇧🇷</i><i>🎶</i><i>🍍</i></div><div class="wrap grid">
<div>
<div class="pick" role="group" aria-label="Choisis ton parcours / Escolha o seu caminho">
<span class="on"><b>🇫🇷 → 🇧🇷</b><small>Je parle français,<br>j'apprends le portugais</small></span>
<a href="pt/" lang="pt-BR"><b>🇧🇷 → 🇫🇷</b><small>Falo português,<br>quero aprender francês</small></a>
</div>
<p class="typer" aria-hidden="true">Diana : « <span class="tw" data-w='["Oi, tudo bem ?","Bora praticar ?","Que saudade !","Valeu, hein !"]'></span> »</p>
<h1>Apprends le portugais du Brésil… sans tomber dans les pièges</h1>
<p class="lead">L'appli créée en Guyane, entre la France et le Brésil. Des leçons courtes, de vraies voix brésiliennes, les faux amis expliqués avec humour, et des natifs pour pratiquer.</p>
<div class="btns"><a class="btn" href="{APPSTORE}"> App Store</a><a class="btn light" href="{PLAY}">▶ Google Play</a></div>
</div>
<div class="collage">
<figure class="pol"><img src="assets/guyane-montabo.jpg" alt="Plage de Montabo et ses cocotiers, en Guyane" width="400" height="500" fetchpriority="high"><span>Montabo, Guyane</span></figure>
<figure class="pol"><img src="assets/barcos.jpg" alt="Barque de pêcheur sur une plage de Fortaleza, au Brésil" width="400" height="500"><span>Fortaleza, Brasil</span></figure>
<figure class="pol wide"><img src="assets/macapa.jpg" alt="Lettres géantes « Meio do Mundo » à Macapá, sur la ligne de l'équateur" width="550" height="248"><span>Macapá, au milieu du monde</span></figure>
<div class="bubble" style="left:-10px;top:-6px">Oi, tudo bem ? 👋</div>
<div class="bubble b2" style="right:-6px;top:200px">Valeu ! 🙌</div>
<div class="bubble b3" style="left:-14px;top:150px">Que saudade ! 💛</div>
<div class="bubble b4" style="right:-4px;bottom:-14px">Bora ! 🚀</div>
</div>
</div>
<p class="wrap credit">Photos : Diana / Fala Diana</p></section>
<div class="marquee" aria-hidden="true"><div>{MARQ_FR}{MARQ_FR}</div></div>

<section><div class="wrap">
<h2>Tout pour <span style="color:var(--accent)">vraiment</span> parler</h2>
<div class="cards">
<div class="card reveal"><div class="ico">📚</div><h3>Du A1 au B2</h3><p>Des leçons courtes avec l'audio de natifs, des flashcards, des quiz et des exercices de compréhension. Un peu chaque jour, et ça rentre.</p></div>
<div class="card reveal"><div class="ico">🙈</div><h3>Les faux amis, enfin</h3><p>« Esquisito » ne veut pas dire exquis, et « puxe » ne se pousse pas. Chaque leçon te montre les pièges.</p></div>
<div class="card reveal"><div class="ico">🎙️</div><h3>Tu parles, elle corrige</h3><p>Une professeure virtuelle t'écoute, corrige ta prononciation et t'explique.</p></div>
<div class="card reveal"><div class="ico">🤝</div><h3>Des natifs pour pratiquer</h3><p>Échange avec des Brésiliens par message ou en appel, avec ou sans caméra. Bientôt : les Rodas de conversa.</p></div>
<div class="card reveal"><div class="ico">🎓</div><h3>Objectif CELPE-Bras</h3><p>Un espace dédié à l'examen officiel de portugais du Brésil.</p></div>
<div class="card reveal"><div class="ico">💼</div><h3>Le portugais de ton métier</h3><p>Du vocabulaire par profession pour être à l'aise au travail.</p></div>
</div></div></section>

{news_html('fr','')}
{route_html('fr')}
<section class="sec-c4"><div class="wrap">
<h2 style="text-align:center">Teste-toi en 30 secondes 😏</h2>
<div class="quiz" data-q='{json.dumps(QFR, ensure_ascii=False).replace("'", "&#39;")}' data-ok="✅ Bravo !" data-ko="😅 Raté !"><div class="k" style="font-weight:700">FAUX AMI OU PAS ?</div><div class="q"></div><div class="opts"></div><div class="fb" aria-live="polite"></div><button class="next" type="button" hidden>Question suivante →</button></div>
<p style="text-align:center;margin-top:24px;font-weight:700">Il y en a des dizaines comme ça dans l'appli.</p>
</div></section>

{videos_html('fr','')}
<section class="sec-c3"><div class="wrap" style="text-align:center">
<h2>Un aperçu de l'appli</h2>
<div class="phones">
<figure class="phone"><img src="assets/app-accueil.jpg" alt="Écran d'accueil de l'appli Fala Diana" loading="lazy" width="390" height="844"><figcaption>Ton carnet de route</figcaption></figure>
<figure class="phone"><img src="assets/app-lecon.jpg" alt="Une leçon de portugais dans Fala Diana" loading="lazy" width="390" height="844"><figcaption>Des leçons courtes</figcaption></figure>
<figure class="phone"><img src="assets/app-pratique.jpg" alt="La pratique orale dans Fala Diana" loading="lazy" width="390" height="844"><figcaption>Tu pratiques à l'oral</figcaption></figure>
</div></div></section>

<section><div class="wrap split">
<div class="duo"><figure class="polaroid me"><img src="assets/diana.jpg" alt="Portrait de Diana, créatrice de Fala Diana" width="640" height="800" loading="lazy"><figcaption>Oi, eu sou a Diana ! 👋</figcaption></figure></div>
<div class="reveal">
<h2>Née en Guyane, <span style="color:var(--accent)">entre deux mondes</span></h2>
<p>Diana a grandi en Guyane, à deux pas du Brésil, avec la double nationalité française et brésilienne. Elle a créé Fala Diana pour transmettre ce qu'elle vit au quotidien : passer d'une langue à l'autre, d'une culture à l'autre, avec le sourire.</p>
<p>Ici, pas de méthode robotisée : de la vraie culture, des expressions qu'on entend vraiment dans la rue, et beaucoup d'humour.</p>
<figure class="polaroid mini"><img src="assets/guyane-route-l.jpg" alt="Coucher de soleil sur une route de Guyane" width="600" height="450" loading="lazy"><figcaption>Chez moi, en Guyane</figcaption></figure>
<p class="credit">Photos : Diana / Fala Diana</p>
</div></div></section>

<section class="sec-c5" id="cours"><div class="wrap split">
<div><img class="avatar" src="assets/diana-avatar.jpg" alt="Diana, professeure de portugais du Brésil" width="120" height="120" loading="lazy"><h2>Envie d'une vraie prof ?</h2>
<p>Diana propose aussi des <strong>cours particuliers de portugais du Brésil</strong>, en visio ou en présentiel à Cayenne, et des <strong>cours en petit groupe</strong>. À la demande, sur devis, selon ton niveau et tes objectifs (voyage, travail, CELPE-Bras…).</p>
<a class="btn" href="mailto:{CONTACT}">✉️ Demander un devis</a>
<p style="margin-top:12px;font-size:.9rem">Écris à : {CONTACT} · <a href="cgv-cours.html">Conditions générales des cours</a></p></div>
<div class="cards" style="margin:0">
<div class="card"><h3>En visio</h3><p>Où que tu sois, à l'heure qui t'arrange.</p></div>
<div class="card"><h3>En présentiel</h3><p>À Cayenne, seul(e) ou en petit groupe.</p></div>
</div></div></section>

<section><div class="wrap" style="text-align:center">
<h2>Combien ça coûte ?</h2>
<div class="cards" style="max-width:720px;margin:26px auto 0;text-align:left">
<div class="card"><h3>Gratuit</h3><p class="price">0 €</p><p>Les premières leçons pour découvrir l'appli, à ton rythme.</p></div>
<div class="card"><h3>Premium</h3><p class="price">9,99 € <small style="font-size:1rem">/ mois</small></p><p>Tout le contenu débloqué, sans publicité et sans engagement.</p></div>
</div></div></section>

<section class="faq"><div class="wrap article">
<h2>Questions fréquentes</h2>
{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ_FR)}
</div></section>
'''
urls.append(page('index.html', 'fr', "Fala Diana : apprendre le portugais du Brésil (appli iPhone et Android)",
     "Appli pour apprendre le portugais du Brésil : leçons courtes, vraies voix brésiliennes, faux amis, préparation au CELPE-Bras et Communauté de natifs. Leçons gratuites.",
     body, faux=("FAUX", "« esquisito » ≠ exquis", "« Esquisito », en portugais, veut dire… bizarre. Si tu complimentes un plat avec ce mot, ton hôte va s'inquiéter !", "« Exquis », em português, é « delicioso » ou « requintado »."),
     jsonld=[APP_LD, faq_ld(FAQ_FR)], alt=[('fr', ''), ('pt-BR', 'pt/'), ('x-default', '')]))

# ---------------- FR : apprendre le portugais du Brésil ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Guide</span>
<h1>Comment apprendre le portugais du Brésil quand on parle français ?</h1>
<p class="lead">Bonne nouvelle : en tant que francophone, tu pars avec une longueur d'avance. Mauvaise nouvelle : cette proximité cache des pièges. Voici comment t'y prendre.</p>
<figure class="polaroid"><img src="assets/barcos-l.jpg" alt="Barques de pêcheurs dans une baie du Brésil" loading="lazy" width="700" height="289"><figcaption>Uma praia, une plage brésilienne</figcaption></figure>
<p class="credit">Photos : Diana / Fala Diana</p>
<h2>1. Choisis le bon portugais</h2>
<p>Le portugais du Brésil et celui du Portugal se comprennent, mais l'accent, une partie du vocabulaire et certaines tournures changent. Si ton objectif est le Brésil (voyage, travail, famille, Guyane), apprends directement le portugais brésilien, avec des voix brésiliennes.</p>
<h2>2. Profite de ce que tu sais déjà</h2>
<p>Énormément de mots se ressemblent : « a informação » (l'information), « o hospital » (l'hôpital), « a música » (la musique). Les terminaisons en -tion deviennent souvent -ção : nation → « nação ». Tu comprendras vite beaucoup de choses à l'écrit.</p>
<h2>3. Méfie-toi des faux amis</h2>
<p>C'est LE piège des francophones. « Puxe » sur une porte veut dire « tirez », « o apelido » est un surnom, et « a propina » un pot-de-vin. Apprends-les tôt, avec des exemples drôles : ils restent mieux en tête. <a href="faux-amis-portugais-francais.html">Voir notre liste de faux amis</a>.</p>
<h2>4. Travaille l'oreille dès le début</h2>
<p>Le portugais brésilien se parle vite, avec des sons qui n'existent pas en français (les nasales comme « não », le « r » aspiré de « Rio »). Écoute des natifs chaque jour, même cinq minutes, et répète à voix haute.</p>
<h2>5. Parle, même avec des fautes</h2>
<p>Les Brésiliens sont en général ravis qu'on essaie de parler leur langue. Échange avec des natifs le plus tôt possible : c'est là que tout se débloque.</p>
<h2>6. Un peu chaque jour plutôt que beaucoup une fois</h2>
<p>Dix minutes par jour valent mieux qu'une heure le dimanche. Des leçons courtes et une petite routine font toute la différence.</p>
<h2>Et avec Fala Diana ?</h2>
<p>L'appli reprend exactement ces principes : leçons courtes de niveau A1 à B2, audio de natifs brésiliens, faux amis expliqués dans chaque leçon, pratique orale avec correction, et une Communauté pour parler avec de vrais Brésiliens.</p>
</div></section>'''
urls.append(page('apprendre-portugais-bresil.html', 'fr', "Apprendre le portugais du Brésil quand on parle français : 6 conseils",
     "Comment apprendre le portugais brésilien quand on est francophone : choisir le bon accent, éviter les faux amis, travailler l'oral. Conseils et appli Fala Diana.",
     body, faux=("", "« a propina » ≠ la propine", "Au Brésil, « a propina », c'est un pot-de-vin ! Pour un pourboire, dis « a gorjeta ».", "« La propine » (Bélgica) é a taxa de matrícula da faculdade.")))

# ---------------- FR : faux amis ----------------
FA = [("esquisito", "bizarre", "exquis", "delicioso / requintado"),
      ("puxe (puxar)", "tirez", "poussez", "empurre"),
      ("o apelido", "le surnom", "le nom de famille ? Non : « o sobrenome »", "o sobrenome"),
      ("a propina", "le pot-de-vin", "le pourboire ? Non : « a gorjeta »", "a gorjeta"),
      ("chato", "ennuyeux, pénible", "chat ? Non : « o gato »", "o gato"),
      ("o presunto", "le jambon", "le présumé suspect", "o suspeito"),
      ("acordar", "se réveiller", "accorder", "conceder / afinar"),
      ("a fantasia", "le déguisement", "la fantaisie (aussi)", "a fantasia, a imaginação"),
      ("a oficina", "le garage, l'atelier", "l'officine (pharmacie)", "a farmácia"),
      ("o batom", "le rouge à lèvres", "le bâton", "o bastão"),
      ("a taça", "la coupe, le verre à pied", "la tasse ? Non : « a xícara »", "a xícara"),
      ("o refrigerante", "le soda", "le réfrigérateur ? Non : « a geladeira »", "a geladeira"),
      ("casar", "se marier", "casser ? Non : « quebrar »", "quebrar"),
      ("as férias", "les vacances", "les jours fériés ? Non : « os feriados »", "os feriados"),
      ("a cola", "la colle (et l'antisèche !)", "le cola", "o refrigerante de cola")]
rows = ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>' for a, b, c, d in FA)
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Faux amis</span>
<h1>Les faux amis portugais–français qui piègent tout le monde</h1>
<p class="lead">Le portugais ressemble tellement au français qu'on se croit à l'abri. Erreur ! Voici les faux amis les plus traîtres, avec leur vrai sens.</p>
<div class="tbl"><table>
<thead><tr><th>Mot portugais</th><th>Ce qu'il veut dire</th><th>Ce qu'on croit (et le bon mot)</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<h2>Pourquoi les faux amis sont si fréquents ?</h2>
<p>Le français et le portugais viennent tous les deux du latin. Beaucoup de mots ont la même racine, mais leur sens a évolué différemment au fil des siècles, d'un côté de l'Atlantique comme de l'autre.</p>
<h2>Comment les retenir ?</h2>
<p>Associe chaque faux ami à une petite scène drôle : imagine-toi pousser une porte où il est écrit « puxe »… et rester coincé. Dans Fala Diana, chaque leçon et chaque post a son faux ami du jour, expliqué avec humour.</p>
</div></section>'''
urls.append(page('faux-amis-portugais-francais.html', 'fr', "Faux amis portugais français : la liste des pièges à connaître",
     "Esquisito, puxe, apelido, propina… La liste des faux amis entre le portugais du Brésil et le français, avec leur vrai sens et le bon mot à utiliser.",
     body, faux=("", "« chato » ≠ un chat", "Si un Brésilien te dit « que chato! », il ne parle pas d'un animal : il trouve ça pénible !", "« Chato » em francês é « ennuyeux » ou « pénible ».")))

# ---------------- FR : CELPE-Bras ----------------
FAQ_C = [("Qu'est-ce que le CELPE-Bras ?", "C'est le certificat officiel de maîtrise du portugais brésilien, délivré par le gouvernement brésilien. Il est demandé pour certaines études, certains postes et certaines démarches au Brésil."),
         ("Comment se déroule l'examen ?", "L'examen évalue la compréhension et l'expression à travers des tâches intégrées : une partie écrite à partir de documents audio, vidéo et textes, et une partie orale en interaction."),
         ("Où trouver les dates et les inscriptions ?", "Les sessions et les inscriptions sont publiées par l'Inep, l'organisme brésilien qui organise l'examen. Vérifie toujours les dates officielles sur son site.")]
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Examen</span>
<h1>Préparer le CELPE-Bras quand on est francophone</h1>
<p class="lead">Le CELPE-Bras est le certificat officiel de portugais du Brésil. Diana l'a elle-même obtenu : voici l'essentiel pour t'y préparer sereinement.</p>
<h2>Ce que l'examen attend de toi</h2>
<p>Pas de questions de grammaire isolées : le CELPE-Bras évalue ta capacité à utiliser le portugais dans des situations réelles. Tu lis, tu écoutes, puis tu écris un texte adapté à une situation (une lettre, un e-mail, un article…), et tu échanges à l'oral.</p>
<h2>Nos conseils</h2>
<ul>
<li><strong>Entraîne-toi sur des documents authentiques</strong> : reportages, articles et vidéos brésiliennes.</li>
<li><strong>Respecte toujours la consigne</strong> : à qui tu écris, dans quel but, avec quel ton.</li>
<li><strong>Travaille les faux amis</strong> : ils coûtent cher en clarté.</li>
<li><strong>Parle avec des natifs</strong> pour gagner en aisance à l'oral.</li>
</ul>
<h2>Le CELPE-Bras dans Fala Diana</h2>
<p>L'appli propose un espace dédié à la préparation du CELPE-Bras, en complément du parcours de leçons et de la pratique orale.</p>
<div class="faq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ_C)}</div>
</div></section>'''
urls.append(page('celpe-bras.html', 'fr', "Préparer le CELPE-Bras : conseils pour les francophones",
     "Le CELPE-Bras, certificat officiel de portugais du Brésil : déroulement de l'examen, conseils de préparation et espace dédié dans l'appli Fala Diana.",
     body, faux=("", "« a cola » ≠ le cola", "Au Brésil, « a cola » c'est la colle… et aussi l'antisèche ! Évite d'en parler le jour de l'examen 😉", "« Colar » na prova é « tricher » em francês."), jsonld=faq_ld(FAQ_C)))

# ---------------- FR : blog ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Blog</span>
<h1>Le carnet de Fala Diana</h1>
<p class="lead">Culture, traditions et curiosités entre la Guyane, la France et le Brésil.</p>
<div class="cards">
<a class="card reveal" href="sao-silvestre.html" style="text-decoration:none;color:inherit"><img src="../assets/sao-silvestre.jpg" alt="Coureurs à São Paulo au coucher du soleil, aquarelle" loading="lazy"><h3 style="margin-top:12px">Au Brésil, la Saint-Sylvestre… ça se court !</h3><p>La course de São Silvestre et les « simpatias » du Nouvel An.</p></a>
<a class="card reveal" href="6-janvier-guyane-bresil.html" style="text-decoration:none;color:inherit"><img src="../assets/vaval.jpg" alt="Arrivée du roi Vaval à Cayenne, aquarelle" loading="lazy"><h3 style="margin-top:12px">6 janvier : deux fêtes, un même jour</h3><p>Le Carnaval de Guyane commence, la Folia de Reis se termine.</p></a>
</div></div></section>'''
urls.append(page('blog/index.html', 'fr', "Blog Fala Diana : culture et langue entre la Guyane, la France et le Brésil",
     "Articles sur la culture brésilienne, guyanaise et française, les traditions et le vocabulaire, par Fala Diana.", body))

body = '''<section class="page-hero"><div class="wrap article">
<span class="tag">Culture brésilienne</span>
<h1>Au Brésil, la Saint-Sylvestre… ça se court !</h1>
<figure class="polaroid"><img src="../assets/sao-silvestre.jpg" alt="Coureurs sur une avenue de São Paulo au coucher du soleil, aquarelle" width="720" height="900"><figcaption>São Paulo, 31/12</figcaption></figure>
<p class="credit">Illustration créée avec l'IA</p>
<p>En France, la Saint-Sylvestre, c'est une soirée. Au Brésil, c'est aussi une course : « a Corrida de São Silvestre » (la course de la Saint-Sylvestre). Elle a lieu tous les 31 décembre à São Paulo depuis 1925, sur 15 km, avec départ et arrivée sur l'avenida Paulista.</p>
<h2>Une idée venue… de Paris</h2>
<p>En 1924, le journaliste brésilien Cásper Líbero assiste à Paris à une course de nuit aux flambeaux. Il rapporte l'idée à São Paulo. La première édition part le 31 décembre 1925 à 23h40 : le vainqueur franchit la ligne… en 1926 ! Au passage, deux mots utiles : « a largada » (le départ) et « a chegada » (l'arrivée).</p>
<h2>Les « simpatias » du Nouvel An</h2>
<p>Attention au faux ami : « uma simpatia », au Nouvel An, ce n'est pas de la sympathie, mais un petit rituel porte-bonheur. Quelques-uns, moins connus que le blanc et les sept vagues :</p>
<ul>
<li>Pas de poulet ni de dinde : la volaille « cisca para trás » (gratte le sol en reculant)… ça ferait reculer dans la vie ! Le porc, lui, « fuça para frente » (fouille vers l'avant).</li>
<li>Un billet dans la chaussure droite (« nota no sapato ») pour ne pas manquer d'argent.</li>
<li>Une feuille de laurier dans le portefeuille (« folha de louro na carteira »), gardée toute l'année.</li>
<li>Des grains de raisin à minuit (« comer uvas »), un vœu pour chaque grain.</li>
</ul>
</div></section>'''
urls.append(page('blog/sao-silvestre.html', 'fr', "La course de São Silvestre et les « simpatias » du Nouvel An au Brésil",
     "Pourquoi les Brésiliens courent le 31 décembre à São Paulo, une idée venue de Paris, et les « simpatias » porte-bonheur du Nouvel An expliquées aux francophones.",
     body, faux=("", "« a simpatia » ≠ la sympathie", "Au Nouvel An, « fazer uma simpatia », c'est faire un petit rituel porte-bonheur.", "« La sympathie », em português, é « a simpatia »… no sentido de gentileza!")))

body = '''<section class="page-hero"><div class="wrap article">
<span class="tag">Guyane ⇄ Brésil</span>
<h1>6 janvier : deux fêtes, un même jour</h1>
<p class="lead">En Guyane, la fête commence. Au Brésil, elle se termine.</p>
<figure class="polaroid"><img src="../assets/vaval.jpg" alt="Arrivée du roi Vaval sur la place des Palmistes, aquarelle" width="720" height="900"><figcaption>Cayenne</figcaption></figure>
<p class="credit">Illustration créée avec l'IA</p>
<h2>En Guyane : le roi Vaval ouvre le Carnaval</h2>
<p>Le premier week-end après l'Épiphanie, Vaval, le roi du Carnaval, fait son entrée, souvent par une arrivée surprise : par la mer, en hélicoptère, en parachute… Il régnera jusqu'au mercredi des Cendres, où il sera brûlé. Entre-temps, on mange la galette créole chaque vendredi (crème vanille-cannelle, goyave ou coco), et le samedi soir, les touloulous mènent les bals parés-masqués.</p>
<h2>Au Brésil : la Folia de Reis</h2>
<p>Du 24 décembre au 6 janvier, des groupes de musiciens passent de maison en maison derrière « a bandeira » (la bannière), en chantant pour les Rois mages. Les « palhaços » (clowns) protègent l'enfant Jésus des soldats d'Hérode. Le 6 janvier, la fête se termine.</p>
</div></section>'''
urls.append(page('blog/6-janvier-guyane-bresil.html', 'fr', "6 janvier : le Carnaval de Guyane commence, la Folia de Reis se termine",
     "Le 6 janvier entre Guyane et Brésil : arrivée du roi Vaval, galette créole et touloulous d'un côté, Folia de Reis de l'autre. Culture et vocabulaire.",
     body, faux=("", "« la galette » ≠ « o galeto »", "La galette, c'est le gâteau des rois. Au Brésil, « o galeto », c'est un petit poulet grillé !", "« O galeto », em francês, é « un coquelet grillé ».")))

# ---------------- PT : início ----------------
FAQ_PT = [("O app Fala Diana é gratuito?", "Sim, as primeiras aulas são gratuitas. O Premium (R$ 29,90 por mês) libera todo o conteúdo, sem anúncios e sem fidelidade."),
          ("Para quem é a Fala Diana?", "Para brasileiros que aprendem francês e para francófonos que aprendem o português do Brasil, do nível iniciante (A1) ao B2."),
          ("O app prepara para os exames do título de residência e da naturalização?", "Sim. O espaço Objectif France prepara o teste de francês exigido (TCF IRN, TEF IRN ou DELF, do nível A2 ao B2) e o exame cívico, com teste de nível grátis e simulados. O Fala Diana é uma preparação, não uma certificação oficial: os exames são feitos nos centros autorizados."),
          ("Posso conversar com falantes nativos de francês?", "Sim. Na Comunidade você troca mensagens ou faz chamadas com nativos, com ou sem câmera.")]
body = f'''
<section class="hero"><div class="confetti" aria-hidden="true"><i>🥐</i><i>🗼</i><i>☕</i><i>🇫🇷</i><i>🧀</i><i>💙</i><i>🎨</i><i>🥖</i></div><div class="wrap grid">
<div>
<div class="pick" role="group" aria-label="Escolha o seu caminho / Choisis ton parcours">
<a href="../" lang="fr"><b>🇫🇷 → 🇧🇷</b><small>Je parle français,<br>j'apprends le portugais</small></a>
<span class="on"><b>🇧🇷 → 🇫🇷</b><small>Falo português,<br>quero aprender francês</small></span>
</div>
<p class="typer" aria-hidden="true">Diana: « <span class="tw" data-w='["Bonjour, ça va ?","On y va ?","C\u2019est parti !","À bientôt !"]'></span> »</p>
<h1>Aprenda francês sem cair nas armadilhas</h1>
<p class="lead">O app criado na Guiana Francesa, entre a França e o Brasil. Aulas curtas, áudio de nativos, os falsos amigos explicados com humor e uma comunidade para praticar.</p>
<div class="btns"><a class="btn light" href="{APPSTORE_BR}"> App Store</a><a class="btn light" href="{PLAY}">▶ Google Play</a></div>
</div>
<div class="collage">
<figure class="pol"><img src="../assets/louvre.jpg" alt="Pirâmide do Louvre, em Paris" width="400" height="500" fetchpriority="high"><span>Paris</span></figure>
<figure class="pol"><img src="../assets/carrousel.jpg" alt="Arco do Carrousel, jardim das Tulherias, Paris" width="400" height="500"><span>Les Tuileries</span></figure>
<figure class="pol"><img src="../assets/reims.jpg" alt="Fonte Subé na praça Drouet-d'Erlon, em Reims" width="400" height="500"><span>Reims</span></figure>
<div class="bubble" style="left:-10px;top:-6px">Bonjour ! 👋</div>
<div class="bubble b2" style="right:-6px;top:200px">Ça va ? 😊</div>
<div class="bubble b3" style="left:8%;bottom:70px">Oh là là ! 🥐</div>
<div class="bubble b4" style="right:12%;bottom:-4px">Allez, on y va ! 🚀</div>
</div>
</div>
<p class="wrap credit">Fotos: Diana / Fala Diana</p></section>
<div class="marquee" aria-hidden="true"><div>{MARQ_PT}{MARQ_PT}</div></div>
<section><div class="wrap"><h2>Tudo para falar <span style="color:var(--accent)">de verdade</span></h2>
<div class="cards">
<div class="card reveal"><div class="ico">📚</div><h3>Do A1 ao B2</h3><p>Aulas curtas com áudio de nativos, flashcards, quiz e exercícios de compreensão.</p></div>
<div class="card reveal"><div class="ico">🙈</div><h3>Os falsos amigos</h3><p>« Attendre » não é atender, « embrasser » não é abraçar… Cada aula mostra as armadilhas.</p></div>
<div class="card reveal"><div class="ico">🎙️</div><h3>Você fala, ela corrige</h3><p>Uma professora virtual ouve, corrige a sua pronúncia e explica.</p></div>
<div class="card reveal"><div class="ico">🤝</div><h3>Nativos para praticar</h3><p>Mensagem ou chamada, com ou sem câmera. Em breve: as Rodas de conversa.</p></div>
<div class="card reveal"><div class="ico">🛂</div><h3>Objectif France: os seus papéis</h3><p>Preparação para as provas exigidas para morar na França: o teste de francês (TCF IRN, TEF IRN ou DELF, do A2 ao B2) e o exame cívico, para o título de residência, o cartão de residente ou a naturalização. Teste de nível grátis.</p></div>
<div class="card reveal"><div class="ico">💼</div><h3>Francês para a sua vida</h3><p>Vocabulário por profissão (turismo, hotelaria…) e expressões do dia a dia, explicados por quem vive entre os dois mundos.</p></div>
</div></div></section>
{news_html('pt','../')}
{route_html('pt')}
<section class="sec-c2"><div class="wrap">
<h2 style="text-align:center">Teste-se em 30 segundos 😏</h2>
<div class="quiz" data-q='{json.dumps(QPT, ensure_ascii=False).replace("'", "&#39;")}' data-ok="✅ Isso aí!" data-ko="😅 Errou!"><div class="k" style="font-weight:700">FALSO AMIGO OU NÃO?</div><div class="q"></div><div class="opts"></div><div class="fb" aria-live="polite"></div><button class="next" type="button" hidden>Próxima pergunta →</button></div>
</div></section>
{videos_html('pt','../')}
<section class="sec-c3"><div class="wrap" style="text-align:center"><h2>Uma prévia do app</h2>
<div class="phones">
<figure class="phone"><img src="../assets/app-accueil.jpg" alt="Tela inicial do app Fala Diana" loading="lazy" width="390" height="844"><figcaption>O seu diário de bordo</figcaption></figure>
<figure class="phone"><img src="../assets/app-lecon.jpg" alt="Uma aula no app Fala Diana" loading="lazy" width="390" height="844"><figcaption>Aulas curtas</figcaption></figure>
<figure class="phone"><img src="../assets/app-pratique.jpg" alt="Prática oral no app Fala Diana" loading="lazy" width="390" height="844"><figcaption>Prática oral</figcaption></figure>
</div><p class="credit">Capturas da versão para francófonos.</p></div></section>
<section class="sec-c5" id="cours"><div class="wrap split">
<div><img class="avatar" src="../assets/diana-avatar.jpg" alt="Diana, professora de francês" width="120" height="120" loading="lazy"><h2>Quer aulas com professora?</h2>
<p>A Diana também dá <strong>aulas particulares</strong> e <strong>aulas em grupo</strong>, por vídeo ou presencialmente em Caiena. Sob demanda e sob orçamento, de acordo com o seu nível e os seus objetivos.</p>
<a class="btn" href="mailto:{CONTACT}">✉️ Pedir um orçamento</a>
<p style="margin-top:12px;font-size:.9rem">Escreva para: {CONTACT} · <a href="condicoes-gerais.html">Condições gerais das aulas</a></p></div>
<div class="cards" style="margin:0"><div class="card"><h3>Por vídeo</h3><p>De onde você estiver.</p></div><div class="card"><h3>Presencial</h3><p>Em Caiena, sozinho ou em grupo.</p></div></div>
</div></section>
<section><div class="wrap" style="text-align:center"><h2>Quanto custa?</h2>
<div class="cards" style="max-width:720px;margin:26px auto 0;text-align:left">
<div class="card"><h3>Grátis</h3><p class="price">R$ 0</p><p>As primeiras aulas para conhecer o app.</p></div>
<div class="card"><h3>Premium</h3><p class="price">R$ 29,90 <small style="font-size:1rem">/ mês</small></p><p>Todo o conteúdo liberado, sem anúncios e sem fidelidade.</p></div>
</div></div></section>
<section class="faq"><div class="wrap article"><h2>Perguntas frequentes</h2>
{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ_PT)}</div></section>'''
urls.append(page('pt/index.html', 'pt', "Fala Diana: aprender francês (app para iPhone e Android)",
     "App para aprender francês: aulas curtas com áudio de nativos, falsos amigos, pronúncia e comunidade com falantes nativos. Primeiras aulas grátis.",
     body, faux=("", "« embrasser » ≠ abraçar", "Em francês, « embrasser » é beijar! Para abraçar, diga « serrer dans ses bras ».", "« Abraçar », en français : « serrer dans ses bras »."),
     jsonld=[dict(APP_LD, offers=[{"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, {"@type": "Offer", "price": "29.90", "priceCurrency": "BRL"}]), faq_ld(FAQ_PT)],
     alt=[('fr', ''), ('pt-BR', 'pt/'), ('x-default', '')]))

body = '''<section class="page-hero"><div class="wrap article">
<span class="tag">Guia</span>
<h1>Como aprender francês sendo brasileiro?</h1>
<p class="lead">Você já sai na frente: o português e o francês vêm do latim. Mas essa proximidade esconde armadilhas. Veja como fazer.</p>
<h2>1. Aproveite o que você já sabe</h2>
<p>Muitas palavras se parecem: « l'information » (a informação), « la musique » (a música). As terminações em -ção viram muitas vezes -tion: nação → « nation ».</p>
<h2>2. Cuidado com os falsos amigos</h2>
<p>« Attendre » é esperar, « le collège » é o ensino fundamental II, e « la tombe » é o túmulo. <a href="falsos-amigos-frances-portugues.html">Veja a nossa lista</a>.</p>
<h2>3. Treine o ouvido desde o início</h2>
<p>O francês tem sons que não existem em português (o « u » de « tu », o « eu » de « deux ») e muitas letras que não se pronunciam. Ouça nativos todos os dias e repita em voz alta.</p>
<h2>4. Fale, mesmo errando</h2>
<p>Converse com nativos o quanto antes: é aí que tudo destrava.</p>
<h2>5. Um pouco todo dia</h2>
<p>Dez minutos por dia valem mais do que uma hora no domingo.</p>
<h2>E com a Fala Diana?</h2>
<p>O app segue exatamente esses princípios: aulas curtas do A1 ao B2, áudio de nativos, falsos amigos em cada aula, prática oral com correção e uma comunidade para conversar.</p>
</div></section>'''
urls.append(page('pt/aprender-frances.html', 'pt', "Como aprender francês sendo brasileiro: 5 dicas",
     "Dicas para brasileiros que querem aprender francês: aproveitar o português, evitar os falsos amigos, treinar a pronúncia. Conheça o app Fala Diana.",
     body, faux=("", "« attendre » ≠ atender", "Em francês, « attendre » é esperar! Para atender o telefone, diga « répondre au téléphone ».", "« Atender », en français : « répondre ».")))

FA_PT = [("attendre", "esperar", "atender? Não: « répondre »"), ("embrasser", "beijar", "abraçar? Não: « serrer dans ses bras »"),
         ("le collège", "o ensino fundamental II", "a faculdade? Não: « l'université »"), ("la tombe", "o túmulo", "o tombo? Não: « la chute »"),
         ("propre", "limpo (ou próprio)", "só próprio? Também quer dizer limpo!"), ("le magazine", "a revista", "a loja? Não: « le magasin »"),
         ("assister", "assistir (estar presente)", "assistir TV? « regarder la télé »"), ("la carte", "o mapa, o cartão, o cardápio", "a carta? Não: « la lettre »"),
         ("le raisin", "a uva", "a uva-passa? Não: « le raisin sec »"), ("le sol", "o chão", "o sol? Não: « le soleil »"),
         ("un pote", "um amigo, um parceiro", "um pote? Não: « un pot »"), ("une preuve", "uma prova (evidência)", "uma prova de escola? « un examen »")]
rows = ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in FA_PT)
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Falsos amigos</span>
<h1>Falsos amigos francês–português: as armadilhas que pegam todo mundo</h1>
<p class="lead">O francês parece tanto com o português que a gente se acha protegido. Engano! Veja os falsos amigos mais traiçoeiros.</p>
<div class="tbl"><table>
<thead><tr><th>Palavra em francês</th><th>O que quer dizer</th><th>O que a gente acha (e a palavra certa)</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<h2>Como memorizar?</h2>
<p>Associe cada falso amigo a uma cena engraçada. Na Fala Diana, cada aula e cada post têm o seu falso amigo do dia, explicado com humor.</p>
</div></section>'''
urls.append(page('pt/falsos-amigos-frances-portugues.html', 'pt', "Falsos amigos francês português: a lista das armadilhas",
     "Attendre, embrasser, collège, tombe… A lista dos falsos amigos entre o francês e o português, com o significado certo e a palavra correta.",
     body, faux=("", "« le sol » ≠ o sol", "Em francês, « le sol » é o chão! O sol é « le soleil ».", "« Le sol », em português: o chão.")))

# ---------------- Mentions légales (à compléter) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Mentions légales</h1>
<p><strong>Éditrice du site :</strong> Diana Buzaré, entrepreneure individuelle, nom commercial « Fala Diana ».<br>
SIREN 944 149 574 — SIRET 944 149 574 00013 — activité : autres enseignements (APE 85.59B).<br>
Adresse : 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guyane (France).<br>
Contact : <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<p><strong>Directrice de la publication :</strong> Diana Buzaré.</p>
<p><strong>Hébergement :</strong> GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — téléphone : +1 877 448 4820 — <a href="https://pages.github.com" rel="noopener">pages.github.com</a>.</p>
<p><strong>Propriété intellectuelle :</strong> les textes, le logo et les visuels Fala Diana sont protégés ; toute reproduction sans autorisation est interdite.</p>
<p><strong>Médiation de la consommation :</strong> conformément au Code de la consommation, après une réclamation écrite adressée à Fala Diana restée sans réponse satisfaisante, tu peux recourir gratuitement au médiateur de la consommation : CM2C, 49 rue de Ponthieu, 75008 Paris — tél. 01 89 47 00 14 — <a href="https://www.cm2c.net/declarer-un-litige.php" rel="noopener">www.cm2c.net/declarer-un-litige.php</a> — litiges@cm2c.net.</p>
<p><strong>Données personnelles :</strong> ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Voir la <a href="confidentialite.html">politique de confidentialité du site</a>.</p>
<p><strong>Crédits photos :</strong> photos de Diana (Macapá, Fortaleza, Montabo et routes de Guyane, Paris, Reims) ; hôtel de ville de Cayenne : Cayambe / Wikimedia Commons, CC BY-SA 3.0 ; accueil de clinique : Martha Dominguez de Gouveia / Unsplash ; illustrations des articles du blog créées avec l'IA.</p>
</div></section>'''
urls.append(page('mentions-legales.html', 'fr', "Mentions légales – Fala Diana", "Mentions légales du site Fala Diana.", body))

# ---------------- CGV cours (FR) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Conditions générales de vente des cours</h1>
<p class="lead">Cours particuliers et en petit groupe de portugais du Brésil et de français, en visio ou à Cayenne. En vigueur au 28 décembre 2026.</p>
<h2>1. Qui propose les cours ?</h2>
<p>Diana Buzaré, entrepreneure individuelle, nom commercial « Fala Diana », SIREN 944 149 574, 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guyane (France). Contact : <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>2. Ce que couvrent ces conditions</h2>
<p>Les cours particuliers et en petit groupe de portugais du Brésil et de français, donnés en visio ou en présentiel à Cayenne, à des particuliers. Elles ne concernent pas l'appli Fala Diana, dont l'abonnement Premium est vendu par l'App Store et Google Play.</p>
<h2>3. Devis et commande</h2>
<ul><li>Chaque demande donne lieu à un devis gratuit : nombre et durée des cours, format (visio ou présentiel, seul ou en groupe), objectif (voyage, travail, CELPE-Bras…) et prix.</li>
<li>Le devis est valable 30 jours.</li>
<li>La commande est passée quand l'élève accepte le devis par écrit (e-mail ou message) et règle le premier cours ou le forfait.</li>
<li>Pour un élève mineur, le devis est accepté par son parent ou son représentant légal.</li></ul>
<h2>4. Prix</h2>
<ul><li>Les prix sont indiqués en euros sur le devis. Exonération de TVA, article 261-4-4° b du Code général des impôts.</li>
<li>Deux formules : <strong>au cours</strong>, chaque cours étant payé à l'avance, au plus tard 24 heures avant ; ou <strong>en forfait</strong> (par exemple 5 ou 10 cours), payé en une fois à la réservation, à un prix par cours plus avantageux, valable 3 mois à partir du premier cours.</li></ul>
<h2>5. Paiement</h2>
<p>Paiement à l'avance, par virement bancaire ou par carte (lien de paiement envoyé avec la confirmation). En présentiel, les espèces sont aussi acceptées, contre un reçu. Une facture est envoyée pour chaque paiement. En cas de motif légitime (maladie, déménagement, perte d'emploi…), les cours d'un forfait non encore utilisés sont remboursés.</p>
<h2>6. Droit de rétractation (14 jours)</h2>
<p>Quand le contrat est conclu à distance (e-mail, téléphone, en ligne) ou en dehors d'un local professionnel, l'élève peut se rétracter sans motif pendant <strong>14 jours</strong> à partir de l'acceptation du devis, par e-mail ou avec le formulaire ci-dessous.</p>
<ul><li>Si l'élève demande expressément que les cours commencent avant la fin de ces 14 jours puis se rétracte, il paie seulement les cours déjà donnés.</li>
<li>Si tous les cours commandés ont été donnés avant la fin des 14 jours, à sa demande expresse et en reconnaissant qu'il perd ce droit, l'élève ne peut plus se rétracter.</li>
<li>Les sommes à rembourser le sont dans les 14 jours, par le même moyen de paiement.</li></ul>
<h2>7. Annulation et report d'un cours</h2>
<ul><li><strong>Cours particulier</strong> : annulation ou report sans frais jusqu'à <strong>24 heures</strong> avant. Passé ce délai, le cours est dû (ou décompté du forfait), sauf force majeure.</li>
<li><strong>Cours en groupe</strong> (3 à 6 élèves) : le cours a lieu même si un élève est absent ; il n'est pas rattrapé. S'il y a moins de 3 inscrits, Diana propose de reporter, de passer en cours particulier au tarif prévu, ou rembourse.</li>
<li>Si Diana annule un cours, il est reporté à une date convenue ensemble ou remboursé.</li>
<li>Un retard de l'élève ne prolonge pas le cours. Au-delà de 15 minutes sans nouvelles, le cours est considéré comme manqué.</li></ul>
<h2>8. Cours en visio</h2>
<p>Les cours ont lieu sur Google Meet (lien envoyé avant chaque cours), ou en appel vidéo WhatsApp si l'élève préfère. L'élève s'occupe de sa connexion et de son matériel. Si la connexion de Diana coupe, le temps perdu est rattrapé. Les cours ne sont pas enregistrés sans l'accord de chacun.</p>
<h2>9. Engagements</h2>
<p>Diana prépare et donne des cours adaptés au niveau et aux objectifs de l'élève. La réussite à un examen (CELPE-Bras, TCF, DELF…) dépend aussi du travail de l'élève : aucun résultat n'est garanti.</p>
<h2>10. Données personnelles</h2>
<p>Les données de l'élève (nom, e-mail, téléphone, niveau) servent uniquement à organiser les cours et à facturer. Elles sont conservées 3 ans après le dernier cours (10 ans pour les factures, obligation comptable). Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>
<h2>11. Réclamation et médiation</h2>
<p>En cas de souci, l'élève écrit d'abord à Diana. Si aucune solution n'est trouvée, il peut saisir gratuitement le médiateur de la consommation : CM2C, 49 rue de Ponthieu, 75008 Paris — tél. 01 89 47 00 14 — <a href="https://www.cm2c.net/declarer-un-litige.php" rel="noopener">www.cm2c.net/declarer-un-litige.php</a> — litiges@cm2c.net, dans un délai d'un an après sa réclamation écrite.</p>
<h2>12. Droit applicable</h2>
<p>Ces conditions sont soumises au droit français. Un élève qui vit dans un autre pays (au Brésil, par exemple) garde les protections impératives de son propre droit de la consommation.</p>
<h2>Formulaire de rétractation</h2>
<p>À envoyer par e-mail à <a href="mailto:{CONTACT}">{CONTACT}</a>, seulement si tu souhaites te rétracter :</p>
<blockquote>À l'attention de Diana Buzaré (Fala Diana), 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guyane.<br>
Je notifie par la présente ma rétractation du contrat portant sur les cours ci-dessous.<br>
Devis accepté le : … — Nom de l'élève : … — Adresse : … — Date : … — Signature (si envoi papier) : …</blockquote>
</div></section>'''
urls.append(page('cgv-cours.html', 'fr', "Conditions générales de vente des cours – Fala Diana", "Conditions générales des cours particuliers et en groupe de portugais du Brésil et de français avec Diana.", body))

# ---------------- CGV cours (PT) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Condições gerais de venda das aulas</h1>
<p class="lead">Aulas particulares e em pequenos grupos de francês e de português do Brasil, por vídeo ou em Caiena. Em vigor desde 28 de dezembro de 2026.</p>
<h2>1. Quem oferece as aulas?</h2>
<p>Diana Buzaré, empresária individual na França, nome comercial « Fala Diana », SIREN 944 149 574, 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guiana Francesa (França). Contato: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>2. O que estas condições cobrem</h2>
<p>As aulas particulares e em pequenos grupos de francês e de português do Brasil, por vídeo ou presenciais em Caiena, para pessoas físicas. Elas não se aplicam ao app Fala Diana, cuja assinatura Premium é vendida pela App Store e pelo Google Play.</p>
<h2>3. Orçamento e pedido</h2>
<ul><li>Cada pedido recebe um orçamento gratuito: número e duração das aulas, formato (vídeo ou presencial, individual ou em grupo), objetivo (viagem, trabalho, título de residência…) e preço.</li>
<li>O orçamento é válido por 30 dias.</li>
<li>O pedido é feito quando o aluno aceita o orçamento por escrito (e-mail ou mensagem) e paga a primeira aula ou o pacote.</li>
<li>Para um aluno menor de idade, o orçamento é aceito pelo responsável legal.</li></ul>
<h2>4. Preços</h2>
<ul><li>Os preços são indicados em euros no orçamento. Isento de IVA francês (artigo 261-4-4° b do Código Geral de Impostos).</li>
<li>Duas opções: <strong>por aula</strong>, cada aula paga com antecedência, no máximo 24 horas antes; ou <strong>pacote</strong> (por exemplo 5 ou 10 aulas), pago de uma vez na reserva, com preço por aula mais vantajoso, válido por 3 meses a partir da primeira aula.</li></ul>
<h2>5. Pagamento</h2>
<p>Pagamento antecipado, por transferência bancária ou por cartão (link de pagamento enviado com a confirmação). Nas aulas presenciais, também aceitamos dinheiro, com recibo. Uma fatura é enviada a cada pagamento. Em caso de motivo legítimo (doença, mudança, perda de emprego…), as aulas não usadas de um pacote são reembolsadas.</p>
<h2>6. Direito de arrependimento (14 dias)</h2>
<p>Quando o contrato é feito à distância (e-mail, telefone, internet) ou fora de um local comercial, o aluno pode desistir sem justificativa durante <strong>14 dias</strong> a partir da aceitação do orçamento, por e-mail ou com o formulário abaixo.</p>
<ul><li>Se o aluno pedir expressamente que as aulas comecem antes do fim desses 14 dias e depois desistir, ele paga somente as aulas já dadas.</li>
<li>Se todas as aulas contratadas forem dadas antes do fim dos 14 dias, a pedido expresso do aluno e reconhecendo que perde esse direito, ele não pode mais desistir.</li>
<li>Os valores a devolver são reembolsados em até 14 dias, pelo mesmo meio de pagamento.</li></ul>
<h2>7. Cancelamento e remarcação</h2>
<ul><li><strong>Aula particular</strong>: cancelamento ou remarcação sem custo até <strong>24 horas</strong> antes. Depois disso, a aula é devida (ou descontada do pacote), salvo força maior.</li>
<li><strong>Aula em grupo</strong> (3 a 6 alunos): a aula acontece mesmo se um aluno faltar; ela não é reposta. Com menos de 3 inscritos, a Diana propõe remarcar, passar para aula particular pelo preço previsto, ou reembolsa.</li>
<li>Se a Diana cancelar uma aula, ela é remarcada em data combinada ou reembolsada.</li>
<li>O atraso do aluno não prolonga a aula. Depois de 15 minutos sem notícias, a aula é considerada perdida.</li></ul>
<h2>8. Aulas por vídeo</h2>
<p>As aulas acontecem pelo Google Meet (link enviado antes de cada aula), ou por chamada de vídeo no WhatsApp se o aluno preferir. O aluno cuida da sua conexão e do seu equipamento. Se a conexão da Diana cair, o tempo perdido é reposto. As aulas não são gravadas sem o acordo de todos.</p>
<h2>9. Compromissos</h2>
<p>A Diana prepara e dá aulas adaptadas ao nível e aos objetivos do aluno. A aprovação em um exame (TCF, TEF, DELF, CELPE-Bras…) depende também do esforço do aluno: nenhum resultado é garantido.</p>
<h2>10. Dados pessoais</h2>
<p>Os dados do aluno (nome, e-mail, telefone, nível) servem apenas para organizar as aulas e faturar. São guardados por 3 anos após a última aula (10 anos para as faturas, obrigação contábil). Veja a <a href="privacidade.html">política de privacidade</a>.</p>
<h2>11. Reclamação e mediação</h2>
<p>Em caso de problema, o aluno escreve primeiro para a Diana. Se não houver solução, ele pode recorrer gratuitamente ao mediador de consumo: CM2C, 49 rue de Ponthieu, 75008 Paris, França — tel. +33 1 89 47 00 14 — <a href="https://www.cm2c.net/declarer-un-litige.php" rel="noopener">www.cm2c.net/declarer-un-litige.php</a> — litiges@cm2c.net (mediação em francês), em até um ano após a reclamação por escrito.</p>
<h2>12. Lei aplicável</h2>
<p>Estas condições seguem a lei francesa. Um aluno que mora em outro país (no Brasil, por exemplo) mantém as proteções obrigatórias da lei de defesa do consumidor do seu país.</p>
<h2>Formulário de arrependimento</h2>
<p>Enviar por e-mail para <a href="mailto:{CONTACT}">{CONTACT}</a>, somente se você quiser desistir:</p>
<blockquote>À atenção de Diana Buzaré (Fala Diana), 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guiana Francesa.<br>
Comunico a minha desistência do contrato referente às aulas abaixo.<br>
Orçamento aceito em: … — Nome do aluno: … — Endereço: … — Data: … — Assinatura (se enviado em papel): …</blockquote>
</div></section>'''
urls.append(page('pt/condicoes-gerais.html', 'pt', "Condições gerais de venda das aulas – Fala Diana", "Condições gerais das aulas particulares e em grupo de francês e português do Brasil com a Diana.", body))

# ---------------- Confidentialité (FR) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Politique de confidentialité du site</h1>
<p class="lead">Ce site sert à présenter l'appli Fala Diana. Il ne dépose aucun cookie, n'utilise aucun outil de mesure d'audience et ne contient aucun formulaire.</p>
<h2>Qui est responsable ?</h2>
<p>Diana Buzaré, entrepreneure individuelle (Fala Diana), 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guyane (France). Contact : <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>Quelles données, pourquoi, combien de temps ?</h2>
<div class="tbl"><table><thead><tr><th>Données</th><th>Pourquoi</th><th>Base légale</th><th>Durée</th></tr></thead><tbody>
<tr><td>Données techniques de connexion (adresse IP, navigateur, page demandée), enregistrées par l'hébergeur</td><td>Afficher le site et le protéger contre les attaques</td><td>Intérêt légitime (sécurité du site)</td><td>Durée fixée par l'hébergeur GitHub (voir sa politique)</td></tr>
<tr><td>Ton e-mail et ton message, si tu nous écris (demande de devis, question)</td><td>Te répondre, préparer un devis pour des cours</td><td>Mesures précontractuelles à ta demande</td><td>3 ans après notre dernier échange</td></tr>
<tr><td id="audience">Mesure d'audience anonyme : page vue, langue, site d'où tu arrives (Instagram, Google…), sections affichées, boutons cliqués. Pas de cookie, pas d'adresse IP ni d'identifiant enregistrés</td><td>Savoir quelles pages et quelles parties du site sont utiles, et l'améliorer</td><td>Intérêt légitime ; mesure d'audience exemptée de consentement (lignes directrices CNIL)</td><td>25 mois</td></tr>
<tr><td id="youtube">Données envoyées à YouTube si tu lances une vidéo (adresse IP, données de navigation)</td><td>Lire la vidéo</td><td>Ton action : la vidéo ne se charge que si tu cliques dessus</td><td>Selon la politique de Google</td></tr>
</tbody></table></div>
<h2>Qui reçoit ces données ?</h2>
<p>Uniquement Diana, et les prestataires techniques : GitHub, Inc. (hébergement du site, États-Unis), Railway (serveur qui reçoit la mesure d'audience, la même que celui de l'appli), Google (messagerie Gmail et YouTube, États-Unis). Ces transferts hors de l'Union européenne sont encadrés par le cadre de protection des données UE–États-Unis (Data Privacy Framework) ou par les clauses contractuelles types de la Commission européenne. Aucune donnée n'est vendue.</p>
<h2>Tes droits</h2>
<p>Tu peux demander l'accès, la rectification, l'effacement ou la limitation de tes données, t'opposer à leur traitement et demander leur portabilité, en écrivant à <a href="mailto:{CONTACT}">{CONTACT}</a>. Réponse sous un mois. Si tu estimes que tes droits ne sont pas respectés, tu peux adresser une réclamation à la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>
<h2>Cookies</h2>
<p>Le site ne dépose aucun cookie. La mesure d'audience ne lit ni n'écrit rien sur ton appareil, sauf si tu la refuses : ton choix est alors gardé dans ton navigateur. Elle est aussi désactivée si ton navigateur envoie le signal « Do Not Track » ou « Global Privacy Control ». <button type="button" class="btn light" data-optout data-off="Refuser la mesure d'audience" data-on="Mesure refusée : la réactiver">Refuser la mesure d'audience</button></p>
<p>Les polices de caractères sont hébergées sur le site lui-même (aucun appel à Google Fonts). Seul le lecteur YouTube, si tu cliques sur une vidéo, peut déposer ses propres traceurs ; nous utilisons la version « youtube-nocookie » qui en limite l'usage.</p>
<h2>Et l'appli ?</h2>
<p>L'appli Fala Diana a sa propre <a href="https://api.faladiana.app/api/legal/privacy" rel="noopener">politique de confidentialité</a>.</p>
<p class="credit">Dernière mise à jour : 28 décembre 2026.</p>
</div></section>'''
urls.append(page('confidentialite.html', 'fr', "Politique de confidentialité – Fala Diana", "Comment le site Fala Diana traite tes données : pas de cookie, pas de suivi.", body))

# ---------------- Aviso legal (PT) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Aviso legal</h1>
<p><strong>Responsável pelo site:</strong> Diana Buzaré, empresária individual (entrepreneure individuelle) na França, nome comercial « Fala Diana ».<br>
SIREN 944 149 574 — SIRET 944 149 574 00013 (registro de empresas francês) — atividade: outros ensinos (APE 85.59B).<br>
Endereço: 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guiana Francesa (França).<br>
Contato: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<p><strong>Diretora de publicação:</strong> Diana Buzaré.</p>
<p><strong>Hospedagem:</strong> GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos — telefone: +1 877 448 4820 — <a href="https://pages.github.com" rel="noopener">pages.github.com</a>.</p>
<p><strong>Propriedade intelectual:</strong> os textos, o logotipo e as imagens da Fala Diana são protegidos; é proibida a reprodução sem autorização.</p>
<p><strong>Mediação de consumo:</strong> conforme o Código do Consumo francês, depois de uma reclamação por escrito à Fala Diana sem resposta satisfatória, você pode recorrer gratuitamente ao mediador de consumo: CM2C, 49 rue de Ponthieu, 75008 Paris, França — tel. +33 1 89 47 00 14 — <a href="https://www.cm2c.net/declarer-un-litige.php" rel="noopener">www.cm2c.net/declarer-un-litige.php</a> — litiges@cm2c.net (mediação em francês).</p>
<p><strong>Dados pessoais:</strong> este site não usa cookies nem ferramentas de medição de audiência. Veja a <a href="privacidade.html">política de privacidade do site</a>.</p>
<p><strong>Créditos das fotos:</strong> fotos da Diana (Paris, Tulherias, Reims, Macapá, Fortaleza, Guiana); prefeitura de Caiena: Cayambe / Wikimedia Commons, CC BY-SA 3.0; recepção de clínica: Martha Dominguez de Gouveia / Unsplash.</p>
</div></section>'''
urls.append(page('pt/aviso-legal.html', 'pt', "Aviso legal – Fala Diana", "Aviso legal do site Fala Diana.", body))

# ---------------- Privacidade (PT, LGPD) ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<h1>Política de privacidade do site</h1>
<p class="lead">Este site apresenta o app Fala Diana. Ele não usa cookies, não usa ferramentas de medição de audiência e não tem formulário.</p>
<h2>Quem é o controlador dos dados?</h2>
<p>Diana Buzaré, empresária individual (Fala Diana), 44 rue du Père Durand, Bourg de Tonne, 97356 Montsinéry-Tonnegrande, Guiana Francesa (França). Canal de comunicação para assuntos de dados pessoais: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>Quais dados, para quê e por quanto tempo?</h2>
<div class="tbl"><table><thead><tr><th>Dados</th><th>Finalidade</th><th>Base legal (LGPD, art. 7)</th><th>Prazo</th></tr></thead><tbody>
<tr><td>Dados técnicos de conexão (endereço IP, navegador, página acessada), registrados pela hospedagem</td><td>Exibir o site e protegê-lo contra ataques</td><td>Legítimo interesse (segurança)</td><td>Prazo definido pelo GitHub (veja a política dele)</td></tr>
<tr><td>O seu e-mail e a sua mensagem, se você escrever para a gente (orçamento, dúvida)</td><td>Responder e preparar um orçamento de aulas</td><td>Procedimentos preliminares a um contrato, a seu pedido</td><td>3 anos após o último contato</td></tr>
<tr><td id="audience">Medição de audiência anônima: página vista, idioma, site de origem (Instagram, Google…), seções exibidas, botões clicados. Sem cookie, sem endereço IP nem identificador registrados</td><td>Saber quais páginas e partes do site são úteis, e melhorá-lo</td><td>Legítimo interesse</td><td>25 meses</td></tr>
<tr><td id="youtube">Dados enviados ao YouTube se você assistir a um vídeo (endereço IP, dados de navegação)</td><td>Reproduzir o vídeo</td><td>A sua ação: o vídeo só carrega se você clicar</td><td>Conforme a política do Google</td></tr>
</tbody></table></div>
<h2>Com quem os dados são compartilhados?</h2>
<p>Somente com a Diana e com os prestadores técnicos: GitHub, Inc. (hospedagem, Estados Unidos), Railway (servidor que recebe a medição de audiência, o mesmo do app) e Google (Gmail e YouTube, Estados Unidos). Nenhum dado é vendido.</p>
<h2>Os seus direitos (LGPD, art. 18)</h2>
<p>Você pode pedir a confirmação do tratamento, o acesso, a correção, a anonimização, o bloqueio ou a eliminação dos seus dados, a portabilidade e informações sobre o compartilhamento, além de se opor ao tratamento, escrevendo para <a href="mailto:{CONTACT}">{CONTACT}</a>. Você também pode apresentar uma reclamação à Autoridade Nacional de Proteção de Dados (ANPD, <a href="https://www.gov.br/anpd" rel="noopener">gov.br/anpd</a>). Quem está na União Europeia também pode reclamar à CNIL (França).</p>
<h2>Cookies</h2>
<p>O site não grava cookies. A medição de audiência não lê nem grava nada no seu aparelho, salvo se você recusá-la: a sua escolha fica então guardada no navegador. Ela também é desativada se o navegador enviar o sinal « Do Not Track » ou « Global Privacy Control ». <button type="button" class="btn light" data-optout data-off="Recusar a medição de audiência" data-on="Medição recusada: reativar">Recusar a medição de audiência</button></p>
<p>As fontes são hospedadas no próprio site (sem Google Fonts). Só o player do YouTube, se você clicar em um vídeo, pode usar os seus próprios rastreadores; usamos a versão « youtube-nocookie », que limita esse uso.</p>
<h2>E o app?</h2>
<p>O app Fala Diana tem a sua própria <a href="https://api.faladiana.app/api/legal/privacy" rel="noopener">política de privacidade</a>.</p>
<p class="credit">Última atualização: 28 de dezembro de 2026.</p>
</div></section>'''
urls.append(page('pt/privacidade.html', 'pt', "Política de privacidade – Fala Diana", "Como o site Fala Diana trata os seus dados: sem cookies, sem rastreamento.", body))

# ---------------- PT : blog ----------------
body = f'''<section class="page-hero"><div class="wrap article">
<span class="tag">Blog</span>
<h1>O caderno da Fala Diana</h1>
<p class="lead">Cultura, idioma e dicas práticas entre o Brasil, a Guiana Francesa e a França.</p>
<div class="cards">
<a class="card reveal" href="morar-na-guiana-francesa.html" style="text-decoration:none;color:inherit"><img src="../../assets/guyane-montabo.jpg" alt="Praia de Montabo com coqueiros, na Guiana Francesa" loading="lazy" width="800" height="1000"><h3 style="margin-top:12px">Como é morar na Guiana Francesa?</h3><p>Documentos, idioma, dia a dia: o que saber antes de atravessar o Oiapoque.</p></a>
</div></div></section>'''
urls.append(page('pt/blog/index.html', 'pt', "Blog Fala Diana: cultura e idioma entre o Brasil, a Guiana Francesa e a França",
     "Artigos sobre a Guiana Francesa, a França e o idioma francês para brasileiros, pela Fala Diana.", body))

body = '''<section class="page-hero"><div class="wrap article">
<span class="tag">Guiana Francesa</span>
<h1>Como é morar na Guiana Francesa?</h1>
<p class="lead">Do outro lado do rio Oiapoque começa a França… e a União Europeia. O que muda no dia a dia, e por que o francês faz toda a diferença.</p>
<figure class="polaroid"><img src="../../assets/guyane-montabo.jpg" alt="Praia de Montabo com coqueiros, em Caiena" width="720" height="900"><figcaption>Montabo, Caiena</figcaption></figure>
<p class="credit">Foto: Diana / Fala Diana</p>
<h2>Um pedaço da França na América do Sul</h2>
<p>A Guiana Francesa não é um país: é um território da França, e faz parte da União Europeia. Por isso, a moeda é o euro, as leis são francesas e o idioma oficial é o francês. Nas ruas, você também ouve o crioulo guianense, o português, o espanhol, línguas indígenas e muitas outras. A capital é Caiena, e Kourou abriga o centro espacial de onde decolam os foguetes europeus.</p>
<h2>Entrar: o que mudou em 2026</h2>
<p>Desde 31 de julho de 2026, brasileiros não precisam mais de visto para viagens curtas à Guiana Francesa (até 30 dias, segundo o acordo anunciado pelos dois governos). Basta o passaporte válido. Por terra, a entrada é pela ponte sobre o rio Oiapoque, entre Oiapoque (AP) e Saint-Georges.</p>
<p><strong>Atenção:</strong> essa isenção vale para viagens curtas. Para morar, estudar ou trabalhar, é preciso um visto de longa duração ou um título de residência (« un titre de séjour »). As regras mudam: confira sempre no site oficial France-Visas e no consulado da França antes de viajar.</p>
<h2>O francês, do primeiro dia ao título de residência</h2>
<p>Na Guiana, quase tudo acontece em francês: aluguel, banco, escola das crianças, consultas médicas, entrevistas de emprego e, claro, a administração. E desde 1º de janeiro de 2026, quem pede um primeiro título de residência plurianual na França precisa comprovar o nível A2 de francês e ser aprovado em um exame cívico (para o cartão de residente de 10 anos, o nível exigido é B1).</p>
<p>Ou seja: aprender francês não é só um bônus, é parte do projeto.</p>
<h2>Palavras que você vai usar logo</h2>
<ul>
<li>« un rendez-vous »: um horário marcado (na prefeitura, no médico, no banco…)</li>
<li>« un justificatif de domicile »: um comprovante de endereço</li>
<li>« une attestation »: uma declaração, um comprovante</li>
<li>« le loyer »: o aluguel</li>
<li>« la mairie »: a prefeitura (a da cidade)</li>
<li>« la préfecture »: o órgão do Estado que cuida, entre outras coisas, dos títulos de residência. Não confunda com a prefeitura!</li>
</ul>
<h2>O dia a dia</h2>
<p>O clima é equatorial: quente e úmido o ano todo, com uma longa estação de chuvas. Os preços são em euro e muitos produtos vêm da Europa, então o custo de vida costuma ser alto para quem chega do Brasil. Em compensação, a cultura é riquíssima: o Carnaval da Guiana dura semanas, de janeiro até a Quarta-Feira de Cinzas, e na mesa você encontra o « couac » (uma farinha de mandioca bem parecida com a farinha d'água do Norte) e o « bouillon d'awara », o prato da Páscoa.</p>
<h2>Prepare o seu francês com a Fala Diana</h2>
<p>A Fala Diana foi criada aqui, na Guiana Francesa. No app, você aprende o francês do dia a dia com aulas curtas e áudio de nativos, e o espaço Objectif France prepara para o teste de francês e o exame cívico exigidos para o título de residência. As primeiras aulas são gratuitas.</p>
<p style="font-size:.85rem">A Fala Diana não presta assessoria de imigração. As informações deste artigo são gerais e podem mudar: para o seu caso, consulte sempre os sites oficiais.</p>
</div></section>'''
urls.append(page('pt/blog/morar-na-guiana-francesa.html', 'pt', "Como é morar na Guiana Francesa: documentos, idioma e dia a dia",
     "Guia para brasileiros: entrada sem visto desde julho de 2026, título de residência, nível de francês exigido e dia a dia na Guiana Francesa.",
     body, faux=("", "« la prime » ≠ a prima", "No trabalho, « la prime » é o bônus, a gratificação. A prima é « la cousine »!", "« A prima », en français : « la cousine ».")))

# sitemap + robots
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('\n'.join(urls))
