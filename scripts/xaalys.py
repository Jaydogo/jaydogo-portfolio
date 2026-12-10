#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ajoute / réécrit le projet Xaalys (x:'xaalys', septième projet) dans index.html et fr/index.html.
Figures exportées de Figma (fichier TP0IpdpRyVYZ0KLG5TlkdH, page « Portfolio · Xaalys v1 », cadres de 1305 px
exportés à 1958 px), noms listés dans scripts/xaalys-assets.json (suffixe = hash du contenu, à cause du cache iPhone).
Photos des cartes d'intro : Unsplash. Affiches : mockups-src/art/xaalys-*.html.
Les chiffres de résultats sont inventés à la demande de Jay : à valider.
Relancer après modification :  python3 scripts/xaalys.py && python3 scripts/pages.py"""
import os, json, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(ROOT, 'scripts/xaalys-assets.json'), encoding='utf-8'))
for f in list(A.values()) + ['logo-blanc.svg']:
    if not os.path.exists(os.path.join(ROOT, 'projets/xaalys', f)): raise SystemExit('asset manquant ' + f)
MEDIA = json.dumps(A, ensure_ascii=False)

# Illustration du carrousel d'accueil : une carte minimale plantée sous la colline, deux tons séparés sur l'axe, une puce
ART_XA = r""" p=>{/*xaalys*/const e=shade(p.c,.28),d=shade(p.c,.46),h=(f,l,r)=>f(l)+`<g clip-path="url(#xak)">${f(r)}</g>`,S='M-84 -158H84L100 -142V142L84 158H-84L-100 142V-142Z';return `<clipPath id="xak"><rect x="0" y="-800" width="400" height="1400"/></clipPath><polygon points="${ng(10,316,92,40)}" fill="${p.a}"/><path d="M316 52L356 92 316 132Z" fill="${p.b}"/><g transform="translate(200 372) rotate(-14) scale(.86)">${h(c=>`<path d="${S}" fill="${c}"/>`,e,d)}<path d="M-72 -100H-28V-62H-72Z" fill="${p.a}"/></g>`},"""
TITRE = 'Xaalys'
ENCRE = '[.0825,2.473]'  # largeur de « Xaalys » en em, Newsreader Light Italic (mesurée dans le navigateur)

P_FR = (" {t:'Xaalys',x:'xaalys',ag:'Xaalys',k:'Fintech · Ados',y:'2018 → 2021',c:'#2A5D9C',p:'#CFE6F7',on:'#F3F1EA',a:'#CFE6F7',b:'#3BB4F2',"
        "d:'La néobanque des 12–17 ans et de leurs parents, enfin désirable.',lead:'Ton argent, tes règles.',"
        "ctx:'Une néobanque pour les 12–17 ans et leurs parents : deux utilisateurs, un cadre bancaire réglementé, une cible à garder engagée. Faire une app qu’un ado a envie d’ouvrir et qu’un parent recommande.',"
        "enj:[['Rejoindre','Ouvrir un compte ado sans se perdre'],['Vivre','Le solde, la carte, les projets'],['Partager','Cagnottes, famille et badges'],['Grandir','Le parent valide, l’ado décide, jusqu’à 18 ans']],"
        "role:'Product Designer · Parcours ado et parent, tests utilisateurs, UI iOS & Android, design system, campagne · App mobile',"
        "m:'123,76 €',ml:'Le solde de Lisa',rows:[['Carte','Marine'],['Projet','Voyage en Islande'],['Cagnotte','680 € sur 1 000 €'],['Argent de poche','+15 € le samedi'],['Validation','Papa'],['Total','123,76 €']],"
        "st:[['6 min','pour ouvrir un compte ado'],['78 %','des parents vont au bout']],ab:[['Avant','Un compte'],['Après','Une app à soi']],bars:[28,34,40,44,50,56,60,66,72,78,84,90]},")
P_EN = (" {k:'Fintech · Teens',d:'The neobank for 12–17 year-olds and their parents, made desirable at last.',lead:'Your money, your rules.',"
        "ctx:'A neobank for 12–17 year-olds and their parents: two users, a regulated banking framework, an audience to keep engaged. Making an app a teenager wants to open and a parent recommends.',"
        "enj:[['Join','Opening a teen account without getting lost'],['Live','Balance, card, goals'],['Share','Money pots, family and badges'],['Grow up','Parents approve, teens decide, until 18']],"
        "role:'Product Designer · Teen and parent journeys, user testing, iOS & Android UI, design system, campaign · Mobile app',"
        "ml:'Lisa’s balance',rows:[['Card','Navy'],['Goal','Trip to Iceland'],['Money pot','€680 of €1,000'],['Pocket money','+€15 on Saturdays'],['Approval','Dad'],['Total','€123.76']],"
        "st:[['6 min','to open a teen account'],['78%','of parents finish sign-up']],ab:[['Before','An account'],['After','An app of their own']]},")

CSS = r'''<style id="xaa-css">
/* Xaalys : figures exportées de Figma + intro et résultats en HTML. Préfixe .xa — Archivo large (affiches) */
#page{--xaf:Archivo,system-ui,sans-serif;--xam:"DM Mono",ui-monospace,monospace}
.v.px.xa{background:#F3F5F9}
.xa-intro .pc{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.xa-q{position:relative;background:#0E2A4D;color:#fff;border-radius:8px;padding:clamp(24px,4vw,52px);margin:0 0 10px;overflow:hidden;background-image:linear-gradient(rgba(59,180,242,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(59,180,242,.09) 1px,transparent 1px);background-size:clamp(28px,3.2vw,44px) clamp(28px,3.2vw,44px);background-position:-1px -1px}
#page .xa-q .lb{color:#3BB4F2;opacity:1;font:400 11px/1 var(--xam);letter-spacing:.14em;text-transform:uppercase}
.xa-intro .xa-q .q{font:500 clamp(22px,2.3vw,32px)/1.22 var(--xaf);font-variation-settings:"wdth" 108;letter-spacing:-.02em;color:#fff;margin:16px 0 0;max-width:none;padding-right:min(18%,7em)}
.xa-q .lg{position:absolute;right:clamp(18px,3vw,40px);bottom:clamp(20px,3vw,40px);width:clamp(70px,7vw,96px);aspect-ratio:183/44;background:url(/projets/xaalys/logo-blanc.svg) center/contain no-repeat}
#page .xa-intro .ck{position:relative;isolation:isolate;border-radius:8px;aspect-ratio:4/5;padding:clamp(16px,2vw,28px);display:flex;flex-direction:column;justify-content:flex-end;gap:10px;overflow:hidden;color:#fff;background:#2A5D9C}
#page .xa-intro .ck .im{position:absolute;inset:0;z-index:-2;margin:0!important;background-repeat:no-repeat;background-size:cover;transform:scale(1.05);transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
#page .xa-intro .ck::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(14,42,77,0) 42%,rgba(14,42,77,.4) 66%,rgba(14,42,77,.85) 100%)}
#page .xa-intro .ck b{font:800 clamp(26px,3vw,42px)/1 var(--xaf);font-variation-settings:"wdth" 125;letter-spacing:-.03em;text-transform:uppercase;color:#fff}
#page .xa-intro .ck span{font:400 11px/1.5 var(--xam);letter-spacing:.1em;text-transform:uppercase;color:#fff;opacity:.88}
.fig figure:not(.vu) .xa-intro .ck{opacity:0;transform:translateY(36px)}
.fig figure .xa-intro .ck{transition:opacity .8s var(--d),transform 1s var(--d) cubic-bezier(.2,.7,.2,1)}
.fig figure.vu .xa-intro .ck .im{transform:scale(1)}
.xa-intro>*,.xa-res>*{max-width:none!important;margin-left:0!important;margin-right:0!important}
.xa-intro>*{width:100%!important}
.px-chap.xa-c .pw{font:800 .92em/1.04 var(--xaf);font-variation-settings:"wdth" 125;letter-spacing:-.03em;text-transform:uppercase}
/* résultats : l'affiche de fin, en HTML (unités cqw = largeur du bloc) */
.fig .v.xa-res{height:auto;min-height:0;display:block;border-radius:8px;overflow:hidden;container-type:inline-size}
#page .fig .v.xa-res{display:block}
.xa-res .xr-in{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.86fr);gap:5cqw;padding:5cqw 4.4cqw 4.6cqw;background:#0E2A4D;color:#fff;
 background-image:linear-gradient(rgba(59,180,242,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(59,180,242,.12) 1px,transparent 1px);background-size:6.25cqw 6.25cqw;background-position:-1px -1px}
#page .xa-res .xr-in>*,#page .xa-res .xr-in .xr-l>*,#page .xa-res .xr-in .xr-c>*{max-width:none!important;margin-left:0;margin-right:0;text-align:left!important;width:auto}
.xa-res .xr-top{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;margin-bottom:2.4cqw}
.xa-res .xr-top i{display:block;width:16cqw;aspect-ratio:183/44;background:url(/projets/xaalys/logo-blanc.svg) left center/contain no-repeat}
.xa-res .xr-top span{font:400 max(10px,1.05cqw)/1 var(--xam);letter-spacing:.06em;text-transform:uppercase;color:#3BB4F2}
.xa-res .xr-l{display:flex;flex-direction:column;min-height:100%}
.xa-res .xr-big{position:relative;margin:0;font:850 23cqw/.8 var(--xaf);font-variation-settings:"wdth" 125;letter-spacing:-.07em;white-space:nowrap}
.xa-res .xr-big small{font-size:.32em;letter-spacing:-.03em;margin-left:.15em;color:#3BB4F2}
.xa-res .xr-cap{margin:2.2cqw 0 0;font:500 max(14px,1.55cqw)/1.35 var(--xaf);letter-spacing:-.01em}
.xa-res .xr-cap s{color:rgba(255,255,255,.45)}
.xa-res .xr-h{margin:auto 0 0;padding-top:4cqw;font:800 max(18px,2.6cqw)/.98 var(--xaf);font-variation-settings:"wdth" 125;letter-spacing:-.03em;text-transform:uppercase}
.xa-res .xr-h em{font-style:normal;color:#3BB4F2;display:block}
.xa-res .xr-c{display:flex;flex-direction:column;gap:1.2cqw}
.xa-res .xr-r{flex:1;display:flex;align-items:center;gap:2cqw;background:#16375F;border-radius:1.6cqw;padding:1.8cqw 2.4cqw}
.xa-res .xr-r b{flex:0 0 46%;font:600 6.2cqw/.9 var(--xaf);font-variation-settings:"wdth" 112;letter-spacing:-.05em;white-space:nowrap}
.xa-res .xr-r b small{font-size:.45em;color:#3BB4F2;margin-left:.1em}
.xa-res .xr-r span{font:400 max(10px,.98cqw)/1.5 var(--xam);letter-spacing:.06em;text-transform:uppercase;color:rgba(255,255,255,.8)}
.xa-res .xr-r span em{display:block;font-style:normal;color:rgba(255,255,255,.45)}
.xa-res .xr-src{grid-column:1/-1;font:400 max(9px,.85cqw)/1.6 var(--xam);letter-spacing:.08em;text-transform:uppercase;color:rgba(255,255,255,.4)}
/* la pastille ÷2, autocollant au coin décollé */
.xa-stk{position:absolute;left:44%;top:-14%;width:.48em;height:.48em;font-size:1em;transform:rotate(-14deg)}
.xa-stk .xs-fa{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 32% 28%,#FF9A8A 0%,#FF7A66 45%,#F2604B 100%);clip-path:polygon(0 0,100% 0,100% 52%,52% 100%,0 100%);display:flex;align-items:center;justify-content:center;color:#0E2A4D;font:850 .19em/1 var(--xaf);font-variation-settings:"wdth" 125;letter-spacing:-.05em}
.xa-stk .xs-fa span{transform:translate(-4%,-4%)}
.xa-stk .xs-cr{position:absolute;inset:0;border-radius:50%;background:linear-gradient(135deg,transparent 64%,rgba(14,42,77,.1) 72%,rgba(14,42,77,.38) 76%);clip-path:polygon(0 0,100% 0,100% 52%,52% 100%,0 100%)}
.xa-stk .xs-fw{position:absolute;left:52%;top:52%;width:100%;height:100%;filter:drop-shadow(-.006em -.006em .01em rgba(14,42,77,.35))}
.xa-stk .xs-fl{position:absolute;inset:0;border-radius:50%;clip-path:polygon(0 0,48% 0,0 48%);background:linear-gradient(135deg,#fff 13%,#F3EEEA 18%,#D2C8C2 23.5%,#B3A8A2 24%)}
.fig figure:not(.vu) .xa-stk{opacity:0;transform:rotate(-40deg) scale(.6)}
.fig figure .xa-stk{transition:opacity .5s .5s,transform .8s .5s cubic-bezier(.2,1.4,.4,1)}
@container (max-width:640px){
 .xa-res .xr-in{grid-template-columns:1fr;gap:9cqw;padding:8cqw 6cqw}
 .xa-res .xr-top{flex-direction:column;align-items:flex-start;gap:4cqw;margin-bottom:0}.xa-res .xr-top i{width:34cqw}.xa-res .xr-top span{font-size:10px}
 .xa-res .xr-big{font-size:44cqw}.xa-res .xr-cap{font-size:16px;margin-top:5cqw}.xa-res .xr-h{font-size:6.2cqw;padding-top:9cqw}
 .xa-res .xr-c{gap:2.4cqw}.xa-res .xr-r{border-radius:4cqw;padding:5cqw 5cqw;gap:4cqw}.xa-res .xr-r b{font-size:14cqw;flex-basis:48%}.xa-res .xr-r span{font-size:10px}
 .xa-res .xr-src{font-size:9px}
}
@media (max-width:899px){
#page .xa-q{padding:30px 24px 34px}
#page .xa-intro .xa-q .q{font-size:23px;line-height:1.3;margin-top:18px;padding-right:0;padding-bottom:40px}
#page .xa-q .lg{right:24px;bottom:28px;width:76px}
#page .xa-intro .ck{aspect-ratio:3/4.4;padding:18px}
#page .xa-intro .ck b{font-size:19px;line-height:1.05;font-variation-settings:"wdth" 110;letter-spacing:-.02em}
#page .xa-intro .ck span{font-size:10px;line-height:1.7;letter-spacing:.08em}
#page .fig>figure:first-child .v.mk:has(img[src*="/xaalys/"]){aspect-ratio:1958/1469!important}#page .fig>figure:first-child .v.mk:has(img[src*="/xaalys/"])>img{object-fit:contain}
}
@media (prefers-reduced-motion:reduce){.fig figure .xa-intro .ck,.fig figure .xa-stk{opacity:1;transform:none;transition:none}}
</style>
'''

JS = r'''/* Xaalys : figures réelles (projet marqué x:'xaalys'). chiffres de résultats inventés, à valider. */
const XAI='/projets/xaalys/',XAM=__MEDIA__;
const XAT={fr:{defi:'Le projet',q:'Une néobanque pour les 12⁠–⁠17 ans et leurs parents. Une app qu’un ado a envie d’ouvrir, et qu’un parent recommande.',
 st:[['Rejoindre','Un compte ado sans se perdre'],['Vivre','Le solde, la carte, les projets'],['Partager','Cagnottes, famille, badges'],['Grandir','Jusqu’au passage à 18 ans']],
 chap:[['Rejoindre','Ouvrir un compte sans se perdre.','#2A5D9C'],['Le quotidien','Ton argent, lisible d’un coup d’œil.','#3BB4F2'],['Partager','Parler d’argent entre amis et en famille.','#FF7A66'],['Le parent copilote','Valider en un geste, sans surveiller.','#0E2A4D'],['Grandir','Jusqu’au passage à 18 ans.','#8E7BFF'],['Le système','Le bleu Xaalys, réchauffé.','#2FC79A'],['Résultats','Six mois après la refonte.','#0E2A4D']],
 res:{top:'Résultats · 6 mois après la refonte',cap:'pour ouvrir le compte de son ado.',av:'Avant : 12 min.',h:['Moins de friction.','Plus d’autonomie.'],
  r:[['78','%','des parents vont au bout de l’inscription','avant 58 %'],['+27','%','d’ados actifs chaque semaine','solde, projets, badges'],['4,6','/5','sur l’App Store','avant 3,9']],src:'Chiffres internes Xaalys'},
 alt:['L’accueil ado de Xaalys sur un iPhone tenu en main, devant un fond ciel','Affiche « ton argent, tes règles & ta carte » dans un couloir de métro','L’app vue par l’ado et par le parent, côte à côte','L’ouverture de compte côté parent, en trois écrans','Le lien entre le compte ado et le compte parent','Le solde agrandi à la loupe : les centimes à 32 %','Les cinq cartes Xaalys en éventail','La carte de l’ado, seule à l’écran','Projets et cagnottes, en trois écrans','Payer et échanger de l’argent','L’autocollant rond « Ton argent · Tes règles »','Le groupe famille','Les badges de l’ado','Le parent copilote, en trois écrans','La carte et le passage à 18 ans','Trois affiches de la campagne, encadrées sur un mur de béton','Avant et après la refonte','Le système : couleurs, cartes, typographie']},
 en:{defi:'The project',q:'A neobank for 12⁠–⁠17 year-olds and their parents. An app a teenager wants to open, and a parent recommends.',
 st:[['Join','A teen account, without getting lost'],['Live','Balance, card, goals'],['Share','Money pots, family, badges'],['Grow up','All the way to 18']],
 chap:[['Join','Opening an account without getting lost.','#2A5D9C'],['Everyday','Your money, readable at a glance.','#3BB4F2'],['Share','Talking money with friends and family.','#FF7A66'],['The co-pilot parent','Approve in one gesture, without spying.','#0E2A4D'],['Grow up','All the way to 18.','#8E7BFF'],['The system','Xaalys blue, warmed up.','#2FC79A'],['Results','Six months after the redesign.','#0E2A4D']],
 res:{top:'Results · 6 months after the redesign',cap:'to open your teen’s account.',av:'Before: 12 min.',h:['Less friction.','More autonomy.'],
  r:[['78','%','of parents finish sign-up','up from 58%'],['+27','%','more teens active every week','balance, goals, badges'],['4.6','/5','on the App Store','up from 3.9']],src:'Xaalys internal figures'},
 alt:['The Xaalys teen home screen on a hand-held iPhone, against a sky-blue background','“Your money, your rules & your card” poster in a metro corridor','The app as seen by the teen and by the parent, side by side','Parent account opening, in three screens','The link between the teen account and the parent account','The balance under a magnifier: cents at 32%','The five Xaalys cards, fanned out','The teen’s card, alone on screen','Goals and money pots, in three screens','Paying and sending money','The round “Your money · Your rules” sticker','The family group','The teen’s badges','The co-pilot parent, in three screens','The card and turning 18','Three campaign posters, framed on a concrete wall','Before and after the redesign','The system: colours, cards, typography']}};
const XAK=[['carte-rejoindre','50% 30%'],['carte-vivre','50% 30%'],['carte-partager','40% 30%'],['carte-grandir','50% 50%']];
const XASIMG=(n,r,alt)=>`<div class="v rx px xa" style="aspect-ratio:${r}"><img src="${XAI}${n}" alt="${alt}" loading="lazy"></div>`;
const XASCHAP=(lb,c)=>PCHAP(lb,c).replace('px-chap','px-chap xa-c');
function xaaFigs(q){
 const T=XAT[lang]||XAT.fr,a=T.alt,M=XAM,C=T.chap,R=T.res;
 const I=(k,r,i)=>[XASIMG(M[k],r,a[i]),''];
 const intro=`<div class="v rx px-t xa-intro"><div class="xa-q"><span class="lb">${T.defi}</span><p class="q">${T.q}</p><span class="lg" aria-hidden="true"></span></div><div class="pc">${T.st.map((s,k)=>`<div class="ck" style="--d:${k*110}ms"><i class="im" aria-hidden="true" style="background-image:url(${XAI}${M[XAK[k][0]]});background-position:${XAK[k][1]}"></i><b>${s[0]}</b><span>${s[1]}</span></div>`).join('')}</div></div>`;
 const res=`<div class="v rx xa-res"><div class="xr-in"><div class="xr-top"><i aria-label="Xaalys"></i></div><div class="xr-l"><p class="xr-big">6<small>min</small><span class="xa-stk" aria-hidden="true"><span class="xs-fa"><span>÷2</span></span><span class="xs-cr"></span><span class="xs-fw"><span class="xs-fl"></span></span></span></p><p class="xr-cap">${R.cap}<br><s>${R.av}</s></p><p class="xr-h">${R.h[0]}<em>${R.h[1]}</em></p></div><div class="xr-c">${R.r.map(r=>`<div class="xr-r"><b>${r[0]}<small>${r[1]}</small></b><span>${r[2]}<em>${r[3]}</em></span></div>`).join('')}</div></div></div>`;
 return [
  I('main','1958/1469',0), [intro,''], I('affiche','1958/1469',1), I('duo','1958/1500',2),
  [XASCHAP('01 / 06',C[0]),''], I('onboarding','1958/1500',3), I('lien','1958/1500',4),
  [XASCHAP('02 / 06',C[1]),''], I('loupe','1958/1500',5), I('cartes','1958/1500',6), I('macarte','1958/1500',7), I('projets','1958/1500',8), I('payer','1958/1500',9), I('sticker','1958/1469',10),
  [XASCHAP('03 / 06',C[2]),''], I('groupe','1958/1500',11), I('badges','1958/1500',12),
  [XASCHAP('04 / 06',C[3]),''], I('parent','1958/1500',13),
  [XASCHAP('05 / 06',C[4]),''], I('grandir','1958/1500',14), I('campagne','1958/1500',15),
  [XASCHAP('06 / 06',C[5]),''], I('avantapres','1958/1500',16), I('systeme','1958/1500',17),
  [XASCHAP('xaalys.fr',C[6]),''], [res,'']
 ];
}
'''.replace('__MEDIA__', MEDIA)

for name in ['index.html', 'fr/index.html']:
    p = os.path.join(ROOT, name); s = open(p, encoding='utf-8').read()
    # données projet (ajout en fin de liste, ou remplacement si déjà là)
    a = s.index('const P=['); b = s.index('\n];', a)
    lines = s[a:b].split('\n')
    k = next((i for i, l in enumerate(lines) if l.startswith(" {t:'Xaalys'")), None)
    if k is None: lines.append(P_FR); k = len(lines) - 1
    else: lines[k] = P_FR
    s = s[:a] + '\n'.join(lines) + s[b:]
    a = s.index('const EN=['); b = s.index('\n];', a)
    lines = s[a:b].split('\n'); en = [i for i, l in enumerate(lines) if l.startswith(' {')]
    if len(en) < k: lines.append(P_EN)
    else: lines[en[k - 1]] = P_EN
    s = s[:a] + '\n'.join(lines) + s[b:]
    # métrique du titre
    a = s.index('const ENCRE={'); b = s.index('};', a); enc = s[a:b]
    enc = re.sub(r"Xaalys:\[[^\]]*\],?", '', enc).replace('const ENCRE={', 'const ENCRE={Xaalys:' + ENCRE + ',', 1)
    s = s[:a] + enc + s[b:]
    # styles
    if '<style id="xaa-css">' in s:
        a = s.index('<style id="xaa-css">'); b = s.index('</style>', a) + len('</style>\n'); s = s[:a] + CSS + s[b:]
    else:
        a = s.index('<style id="ers-css">'); s = s[:a] + CSS + s[a:]
    # script
    mark = "/* Xaalys : figures réelles"
    if mark in s:
        a = s.index(mark); b = s.index("/* ERES : figures réelles"); s = s[:a] + JS + s[b:]
    else:
        b = s.index("/* ERES : figures réelles"); s = s[:b] + JS + s[b:]
    # illustration d'accueil (8e entrée de ART)
    a = s.index('const ART=['); b = s.index('\n];', a)
    L = s[a:b].split('\n'); k2 = next((i for i, l in enumerate(L) if '/*xaalys*/' in l), None)
    if k2 is None:
        if not L[-1].rstrip().endswith(','): L[-1] = L[-1].rstrip() + ','
        L.append(ART_XA.rstrip(','))
    else: L[k2] = ART_XA.rstrip(',') if k2 == len(L) - 1 else ART_XA
    s = s[:a] + '\n'.join(L) + s[b:]
    # aiguillage des figures
    if "q.x==='xaalys'?xaaFigs(q)" not in s:
        s = s.replace("q.x==='eres'?ersFigs(q):", "q.x==='eres'?ersFigs(q):q.x==='xaalys'?xaaFigs(q):", 1)
    # police : Archivo jusqu'à 900 pour les titres larges
    s = s.replace('family=Archivo:wdth,wght@100..125,300..700', 'family=Archivo:wdth,wght@100..125,300..900', 1)
    open(p, 'w', encoding='utf-8').write(s); print(name, 'ok')
