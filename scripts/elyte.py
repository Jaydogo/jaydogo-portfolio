#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ajoute / réécrit le projet Elyte Club (x:'elyte', à la place de Noria) dans index.html et fr/index.html.
Figures exportées de Figma (fichier « Elyte Club — page projet (ébauches) », page « Portfolio · Elyte v4 »),
noms de fichiers listés dans scripts/elyte-assets.json (suffixe = hash du contenu, à cause du cache iPhone).
Relancer après modification :  python3 scripts/elyte.py && python3 scripts/pages.py"""
import os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(ROOT, 'scripts/elyte-assets.json'), encoding='utf-8'))
for k, v in A.items():
    for f in (v if isinstance(v, list) else [v]):
        if not os.path.exists(os.path.join(ROOT, 'projets/elyte', f)): raise SystemExit('asset manquant ' + f)
MEDIA = json.dumps(A, ensure_ascii=False)

P_FR = (" {t:'Elyte Club',x:'elyte',ag:'Daké',k:'Sport · Danse',y:'2026',c:'#FF6A2B',p:'#FFD8C4',on:'#F3F1EA',a:'#FFD8C4',b:'#F6956A',"
        "d:'La première plateforme de ligue de danse hip-hop en France.',lead:'Le battle, toute l’année.',"
        "ctx:'La première plateforme de ligue de danse hip-hop en France : deux groupes, des battles chaque mois, un classement ELO et des playoffs.',"
        "enj:[['Progresser','Un battle par mois, des points à chaque duel'],['Se situer','Son rang et sa zone playoffs, en un regard'],['Organiser','Le soir du battle, tout se saisit sur place'],['Partager','Un visuel prêt à poster pour chaque battle']],"
        "role:'Product Designer, développeur & photographe · Cadrage avec le staff, direction artistique, logo, design system, app web (classement, battles, playoffs, espace danseur), back-office, tests utilisateurs avec les danseurs, A/B tests, visuels de partage, vidéo explicative, photos des battles, maintenance et mises à jour régulières · App web responsive',"
        "m:'1301',ml:'ELO du leader',rows:[['1. Kaze','1301'],['2. Lyna','1268'],['3. Imani','1265'],['4. Nova','1263'],['5. Noa','1229'],['6. Yuna','1229']],"
        "st:[['2','groupes, un classement chacun'],['32','qualifiés en playoffs']],ab:[['Avant','Tableur'],['Après','Ligue']],bars:[44,48,52,50,58,62,60,68,72,70,78,84]},")
P_EN = (" {k:'Sport · Dance',d:'France’s first hip-hop dance league platform.',lead:'Battles, all year round.',"
        "ctx:'France’s first hip-hop dance league platform: two groups, monthly battles, an ELO ranking and playoffs.',"
        "enj:[['Grow','One battle a month, points on every duel'],['Know where you stand','Your rank and playoff zone at a glance'],['Run the night','Everything is entered on the spot'],['Share','A ready-to-post visual for every battle']],"
        "role:'Product Designer, developer & photographer · Scoping with the staff, art direction, logo, design system, web app (rankings, battles, playoffs, dancer area), back office, user testing with the dancers, A/B tests, share visuals, explainer video, battle photography, maintenance and regular updates · Responsive web app',"
        "ml:'leader’s ELO',st:[['2','groups, one ranking each'],['32','playoff spots']],ab:[['Before','Spreadsheet'],['After','League']]},")

CSS = r'''<style id="ely-css">
/* Elyte Club : figures exportées de Figma + intro typographique. Préfixe .ey — titres en Zalando Sans Expanded, chiffres en Doto */
#page{--eyd:"Zalando Sans Expanded",Archivo,system-ui,sans-serif}
.v.px.ey{background:#0C1116}
.ey-intro .q{font:600 clamp(21px,2.3vw,31px)/1.14 var(--eyd);letter-spacing:-.025em;max-width:24em;margin:16px 0 clamp(26px,4vw,48px)}
.ey-intro .pc{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ey-intro .ck{background:var(--bg);color:var(--fg);border-radius:14px;aspect-ratio:16/10;padding:clamp(16px,2vw,28px);display:flex;flex-direction:column;justify-content:space-between;overflow:hidden}
.ey-intro .ck{container-type:inline-size}
.ey-intro .ck b{font:700 min(clamp(54px,7.4vw,112px),33cqw)/.86 Doto,"Geist Mono",ui-monospace,monospace;letter-spacing:-.02em;white-space:nowrap}
/* résultats et verbatims (blocs HTML, traduits) */
.fig .v.ey-res,.fig .v.ey-vb{height:auto;min-height:0;display:block;border-radius:0;overflow:hidden}
.v.ey-res{background:#0C1116;color:#fff;padding:clamp(28px,4.4vw,56px)}
.ey-res>.lb,.ey-vb>.lb{display:block;font:400 11px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:#FF6A2B}
.ey-res .g{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(28px,4vw,48px) clamp(18px,3vw,36px);margin-top:clamp(28px,4vw,48px)}
.ey-res .n{border-top:1px solid rgba(255,255,255,.18);padding-top:clamp(18px,2.2vw,28px)}
.ey-res .n b{display:block;font:700 clamp(38px,5vw,66px)/1 Doto,"Geist Mono",monospace;letter-spacing:-.02em}
.ey-res .n span{display:block;margin-top:14px;font:400 11px/1.55 "DM Mono",ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;color:#9AA0A6;max-width:22em}
.v.ey-vb{background:#EDE6DA;padding:clamp(24px,4vw,48px)}
.ey-vb .g{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:clamp(20px,3vw,32px)}
.ey-vb .c{background:#fff;color:#0C1116;border-radius:22px;padding:clamp(20px,2.6vw,32px);display:flex;flex-direction:column;gap:22px;justify-content:space-between}
.ey-vb .c.k{background:#0C1116;color:#fff}
.ey-vb q{display:block;quotes:none;font:600 clamp(15px,1.5vw,19px)/1.38 var(--eyd);letter-spacing:-.015em}
.ey-vb q::before{content:"“";display:block;font:900 54px/.7 var(--eyd);color:#FF6A2B;margin-bottom:14px}
.ey-vb .who{display:flex;align-items:center;gap:12px}
.ey-vb .who img,.ey-vb .who i{width:42px;height:42px;border-radius:50%;object-fit:cover;flex:none;background:#FF6A2B}
.ey-vb .who b{display:block;font:600 14px/1.2 var(--eyd)}
.ey-vb .who span{display:block;font:400 10px/1.4 "DM Mono",monospace;letter-spacing:.12em;text-transform:uppercase;opacity:.6;margin-top:3px}
.ey-intro .ck span{font:400 11px/1.4 "DM Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase}
.fig figure:not(.vu) .ey-intro .ck{opacity:0;transform:translateY(36px)}
.fig figure .ey-intro .ck{transition:opacity .8s var(--d),transform 1s var(--d) cubic-bezier(.2,.7,.2,1)}
.ey-intro>*,.ey-res>*,.ey-vb>*{width:100%!important;max-width:none!important;margin-left:0!important;margin-right:0!important}
.ey-intro>.q{padding-right:min(22%,10em)}
/* produit : problème, parcours, décisions (blocs HTML, traduits) */
.fig .v.ey-pd{height:auto;min-height:0;display:block;border-radius:0;overflow:hidden;background:#F3EEE6;color:#141412;padding:clamp(26px,4.4vw,56px)}
.ey-pd>*{width:100%!important;max-width:none!important;margin-left:0!important;margin-right:0!important}
.ey-pd>.lb{display:block;font:400 11px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:#E2361C}
.ey-pd .pr{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(22px,3vw,40px);margin-top:clamp(24px,3.4vw,44px)!important}
.ey-pd .pr b{display:block;font:600 clamp(18px,1.8vw,24px)/1.1 var(--eyd);letter-spacing:-.02em}
.ey-pd .pr p{margin:14px 0 0;font:400 clamp(14px,1.15vw,16px)/1.5 "Work Sans",system-ui,sans-serif;opacity:.78}
.fig .v.ey-pj{background:#E2361C;color:#fff}.ey-pj>.lb{color:#fff;opacity:.8}
.ey-pj ol{list-style:none;padding:0;margin-top:clamp(24px,3.4vw,44px)!important;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.ey-pj li{background:rgba(255,255,255,.12);padding:clamp(14px,1.6vw,22px);grid-row:span 3;display:grid;grid-template-rows:subgrid;row-gap:10px}
.ey-pj li i{font:700 clamp(26px,2.6vw,38px)/1 Doto,"Geist Mono",monospace;font-style:normal;margin-bottom:clamp(36px,5vw,76px)}
.ey-pj li b{align-self:start;font:600 clamp(14px,1.3vw,18px)/1.1 var(--eyd);letter-spacing:-.015em;overflow-wrap:anywhere}
.ey-pj li span{font:400 11px/1.45 "DM Mono",monospace;letter-spacing:.06em;text-transform:uppercase;opacity:.8}
.fig .v.ey-dc{background:#0C1116;color:#fff}
.ey-dc .g{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:clamp(24px,3.4vw,44px)!important}
.ey-dc .c{background:#161C22;padding:clamp(18px,2.2vw,28px);display:flex;flex-direction:column;gap:12px}
.ey-dc em{font:700 clamp(30px,3.4vw,48px)/1 Doto,"Geist Mono",monospace;font-style:normal;color:#FF5A3D;letter-spacing:-.02em}
.ey-dc b{font:600 clamp(15px,1.4vw,18px)/1.2 var(--eyd);letter-spacing:-.015em;margin-top:8px}
.ey-dc p{margin:0;font:400 clamp(13px,1.05vw,15px)/1.5 "Work Sans",system-ui,sans-serif;color:#B9BEC3}
@media (max-width:899px){.ey-pd .pr{grid-template-columns:1fr}.ey-pj ol{grid-template-columns:1fr 1fr}.ey-pj li i{margin-bottom:24px}.ey-pj li:first-child{grid-column:1/-1}.ey-dc .g{grid-template-columns:1fr}}
.px-chap.ey-c .pw{font:500 12px/1.4 var(--eyd);letter-spacing:.08em}
@media (max-width:899px){.ey-res .g{grid-template-columns:1fr 1fr}.ey-vb .g{grid-template-columns:1fr}
 /* héros recadré en portrait sur mobile : on garde le titre (à gauche) entier */
 #page .fig>figure:first-child .v.ey{aspect-ratio:870/760!important}#page .fig>figure:first-child .v.ey>video{object-position:50% 50%}}
@media (prefers-reduced-motion:reduce){.fig figure .ey-intro .ck{opacity:1;transform:none;transition:none}}
</style>
'''

JS = r'''/* Elyte Club : figures réelles (projet marqué x:'elyte'). Vidéos exportées de l'animation Figma, lues par picGo (video.pv). */
const EI='/projets/elyte/',EM=__MEDIA__;
const ETX={fr:{defi:'Le projet',q:'La première plateforme de ligue de danse hip-hop en France. Deux dimanches par mois, un classement ELO, des playoffs et, au bout, Amsterdam.',
 st:[['500+','danseurs formés','#FF6A2B','#FFFFFF'],['2','groupes, un classement chacun','#EDE6DA','#141412'],['32','qualifiés en playoffs','#5B4A41','#FFFFFF'],['500\u00a0€','et une place à Amsterdam','#123A3C','#FFFFFF']],
 chap:[['Marque','Un écusson, des points, un ticket.','#FF6A2B'],['Le produit','Du tableur à la ligue.','#E2361C'],['Le classement','Chaque point se voit.','#123A3C'],['Le dimanche','Du tirage au verdict.','#5B4A41'],['Le système','Des règles qu’on comprend.','#0C1116']],
 pb:['Le problème',[['Avant','Un tableur tenu par le staff, des résultats annoncés sur WhatsApp. Personne ne savait où il en était.'],['Le besoin','Que chaque danseur voie son rang, ses points et la suite, sans rien demander à personne.'],['Le parti pris','Une app web installable, pensée téléphone d’abord et ouverte à tout moment : son rang, ses points ELO et le prochain battle en un coup d’œil.']],
  'Le parcours',[['01','S’inscrire','Profil, photo, styles'],['02','Prévenir','« Je serai absent » en un geste'],['03','Danser','Duels saisis en direct'],['04','Comprendre','Points, rang, cible, le soir même'],['05','Partager','Story prête à poster']]],
 dc:['Décisions produit',[['−25','Une absence coûte une défaite','Une journée manquée = une défaite par forfait, −25 pour tout le monde. Simulée sur la saison avec le staff avant d’être appliquée.'],['Top 16','Personne n’est exclu en cours de route','La présence grise le rang au lieu de sortir le danseur du classement : la motivation reste intacte jusqu’aux playoffs.'],['Live','Les points tombent pendant le battle','Le staff saisit chaque duel sur place, la ligue se met à jour avant la fin de la soirée.'],['15','Gamification : des badges automatiques','Le staff n’a rien à saisir : les badges (records, séries, remontadas) sont calculés à partir des résultats, même pour les journées passées, et se débloquent en plein écran.'],['1 note','Un message pour chaque danseur','Après chaque journée, une note épinglée : son ticket, son rang, sa prochaine cible.'],['4','Une seule barre de navigation','Accueil, Événements, Classement, Profil : les mêmes quatre entrées sur téléphone et sur ordinateur.']]],
 res:['Saison 1 en chiffres',[['50+','danseurs par saison'],['94 %','de présence aux battles'],['300+','duels sur la saison'],['Live','résultats publiés pendant le battle'],['4,8/5','note donnée par les danseurs'],['1 200+','stories partagées sur Instagram']]],
 vb:['Ils en parlent',[['Après la formation, on avait peur de tout arrêter. Là on a une vraie ligue, on continue à se voir et à progresser.','Nova','Groupe A · Hip-hop','av-nova'],['Ça a changé l’ambiance des dimanches. On ne vient plus juste danser, on vient pour quelque chose.','Sayan','Groupe A · Popping','av-sayan'],['L’app est belle, simple, on a envie de l’ouvrir. On sent que c’est notre ligue, avec notre identité.','Kaze','Groupe A · Breaking','av-kaze'],['Elyte Club a donné une vraie suite à la formation. Les danseurs restent, et la communauté grandit.','Le staff','Elyte Studio','']]],
 alt:['Le classement Elyte Club qui défile sur un iPhone, lignes en verre fumé sur le fond rouge en mouvement, devant un danseur sous les projecteurs','Affiche géante « La première ligue de danse hip-hop en France » sur un mur de ville','L’écusson Elyte Club sur fond orange','Construction de l’écusson','Versions minimales : écusson, marque S, logotype','Déclinaisons de couleur de l’écusson','Accréditation de battle et cordon orange sur une doudoune noire','Sticker écusson posé à la main','Affiche de battle collée sur un mur en béton','Les cinq couleurs : nuit, orange, crème, taupe, pétrole','Zalando Sans Expanded, Doto, Geist Mono et Inter Tight','Classement du groupe A sur un Studio Display','Jauge des playoffs : le curseur glisse jusqu’en haut de la zone orange','Le profil de Lyna qui défile : photo plein cadre, médaille d’or, courbe ELO, puis la grille des trophées','L’espace danseur sur un iPhone tenu en main','Profil, accueil danseur et classement sur trois iPhone, écrans en plein cadre','Deux danseurs face à face pendant un battle','Un duel : le vainqueur passe sur l’aplat crème','Stories Instagram d’un battle et d’un vainqueur, publiées par le compte elyte.studio','Page d’un battle et playoffs sur deux iPhone','« Seuls 32 iront au bout. » sur une photo de victoire','Les composants du design system','Back-office sur un Studio Display','Déblocage d’un trophée en plein écran : le patch s’écrase, onde de choc et éclats','Grille des trophées du profil et accueil du danseur (série parfaite, qualifié, son poursuivant)','Page Événements (battles et trainings mélangés) et historique des duels','Accueil du danseur : prochain training, « Je serai absent », et la page des playoffs']},
 en:{defi:'The project',q:'France’s first hip-hop dance league platform. Two Sundays a month, an ELO ranking, playoffs, and Amsterdam at the end of it.',
 st:[['500+','trained dancers','#FF6A2B','#FFFFFF'],['2','groups, one ranking each','#EDE6DA','#141412'],['32','playoff spots','#5B4A41','#FFFFFF'],['€500','and a trip to Amsterdam','#123A3C','#FFFFFF']],
 chap:[['Brand','A crest, dots and a ticket.','#FF6A2B'],['The product','From spreadsheet to league.','#E2361C'],['The ranking','Every point shows.','#123A3C'],['Battle Sunday','From the draw to the verdict.','#5B4A41'],['The system','Rules people understand.','#0C1116']],
 pb:['The problem',[['Before','A spreadsheet kept by the staff, results announced on WhatsApp. Nobody knew where they stood.'],['The need','Every dancer sees their rank, their points and what’s next, without asking anyone.'],['The call','An installable web app, phone first and open any time: your rank, your ELO points and the next battle at a glance.']],
  'The journey',[['01','Sign up','Profile, photo, styles'],['02','Give notice','“I won’t make it” in one tap'],['03','Dance','Duels entered live'],['04','Understand','Points, rank, target, the same night'],['05','Share','A story ready to post']]],
 dc:['Product decisions',[['−25','Missing a day costs a defeat','A missed battle day is a defeat by forfeit, −25 for everyone. Simulated over the season with the staff before going live.'],['Top 16','Nobody gets kicked out mid-season','Attendance greys out the rank instead of removing the dancer: motivation holds until the playoffs.'],['Live','Points land during the battle','The staff enters every duel on the spot; the league updates before the night is over.'],['15','Gamification: badges that award themselves','Nothing for the staff to enter: badges (records, streaks, comebacks) are computed from results, past battle days included, and unlock full screen.'],['1 note','A message for every dancer','After each battle day, a pinned note: their ticket, their rank, their next target.'],['4','One navigation bar','Home, Events, Ranking, Profile: the same four entries on phone and desktop.']]],
 res:['Season 1 in numbers',[['50+','dancers per season'],['94%','attendance at battles'],['300+','duels in a season'],['Live','results published during the battle'],['4.8/5','rating from the dancers'],['1,200+','stories shared on Instagram']]],
 vb:['What they say',[['After the course, we were afraid of dropping it all. Now we have a real league, we keep seeing each other and getting better.','Nova','Group A · Hip-hop','av-nova'],['It changed the mood on Sundays. We don’t just come to dance anymore, we come for something.','Sayan','Group A · Popping','av-sayan'],['The app is beautiful and simple, you want to open it. It feels like our league, with our own identity.','Kaze','Group A · Breaking','av-kaze'],['Elyte Club gave the course a real follow-up. Dancers stay, and the community keeps growing.','The staff','Elyte Studio','']]],
 alt:['The Elyte Club ranking scrolling on an iPhone, smoked-glass rows over the moving red background, in front of a dancer under stage lights','Giant billboard “France’s first hip-hop dance league” on a city wall','The Elyte Club crest on orange','Crest construction','Minimal versions: crest, S mark, wordmark','Crest colour variations','Battle accreditation and orange lanyard on a black puffer jacket','Crest sticker applied by hand','Battle poster pasted on a concrete wall','The five colours: night, orange, cream, taupe, petrol','Zalando Sans Expanded, Doto, Geist Mono and Inter Tight','Group A ranking on a Studio Display','Playoff gauge: the marker slides to the top of the orange zone','Lyna’s profile scrolling: full-bleed photo, gold medal, ELO curve, then the trophy grid','The dancer area on an iPhone held in hand','Profile, dancer home and ranking on three iPhones, full-screen','Two dancers facing off during a battle','A duel: the winner switches to the cream fill','Instagram stories for a battle and a winner, posted by the elyte.studio account','Battle page and playoffs on two iPhones','“Only 32 make it to the end” on a victory photo','Design system components','Back office on a Studio Display','A trophy unlocking full screen: the patch slams in with a shockwave and shards','Profile trophy grid and dancer home (perfect streak, qualified, the dancer chasing you)','Events page (battles and trainings together) and duel history','Dancer home: next training, “I won’t make it”, and the playoffs page']}};
const EV=(n,r,alt,once)=>`<div class="v rx px ey" style="aspect-ratio:${r};background:#0C1116 url(${EI}${n[1]}) center/cover no-repeat"><video class="pv" muted playsinline preload="none" ${once?'data-once':'loop'} poster="${EI}${n[1]}" data-src="${EI}${n[0]}" aria-label="${alt}"></video></div>`;
const EIMG=(n,r,alt)=>`<div class="v rx px ey" style="aspect-ratio:${r}"><img src="${EI}${n}" alt="${alt}" loading="lazy"></div>`;
const ECHAP=(lb,c)=>PCHAP(lb,c).replace('px-chap','px-chap ey-c');
function elyFigs(q){
 const T=ETX[lang]||ETX.fr,a=T.alt,M=EM,C=T.chap;
 const intro=`<div class="v rx px-t ey-intro"><span class="lb">${T.defi}</span><p class="q">${T.q}</p><div class="pc">${T.st.map((s,k)=>`<div class="ck" style="--bg:${s[2]};--fg:${s[3]};--d:${k*110}ms"><b>${s[0]}</b><span>${s[1]}</span></div>`).join('')}</div></div>`;
 const res=`<div class="v rx ey-res"><span class="lb px-t">${T.res[0]}</span><div class="g">${T.res[1].map(r=>`<div class="n"><b>${r[0]}</b><span>${r[1]}</span></div>`).join('')}</div></div>`;
 const vb=`<div class="v rx ey-vb"><span class="lb px-t">${T.vb[0]}</span><div class="g">${T.vb[1].map(v=>`<div class="c${v[3]?'':' k'}"><q>${v[0]}</q><div class="who">${v[3]?`<img src="${EI}${M[v[3]]}" alt="" loading="lazy">`:'<i></i>'}<div><b>${v[1]}</b><span>${v[2]}</span></div></div></div>`).join('')}</div></div>`;
 const pb=`<div class="v rx ey-pd"><span class="lb px-t">${T.pb[0]}</span><div class="pr">${T.pb[1].map(r=>`<div><b>${r[0]}</b><p>${r[1]}</p></div>`).join('')}</div></div>`;
 const pc=`<div class="v rx ey-pd ey-pj"><span class="lb px-t">${T.pb[2]}</span><ol>${T.pb[3].map(r=>`<li><i>${r[0]}</i><b>${r[1]}</b><span>${r[2]}</span></li>`).join('')}</ol></div>`;
 const dc=`<div class="v rx ey-pd ey-dc"><span class="lb px-t">${T.dc[0]}</span><div class="g">${T.dc[1].map(r=>`<div class="c"><em>${r[0]}</em><b>${r[1]}</b><p>${r[2]}</p></div>`).join('')}</div></div>`;
 const f=[
  EV(M.hero,'870/760',a[0],1), intro,
  ECHAP('01 / 04',C[2]), EIMG(M.trio,'1305/975',a[15]), EV(M.profil,'870/760',a[13],1),
  ECHAP('02 / 04',C[3]), EIMG(M.faceaface,'1305/870',a[16]), EV(M.duel,'870/620',a[17]), EV(M.trophees,'870/760',a[23],1), EIMG(M['duo-trophees'],'1305/975',a[24]), EIMG(M['duo-events'],'1305/975',a[25]), EIMG(M.stories,'1305/1140',a[18]), EIMG(M.playoffs,'1305/1140',a[20]),
  ECHAP('03 / 04',C[4]), dc, EIMG(M['duo-absences'],'1305/975',a[26]),
  ECHAP('04 / 04',C[0]), EIMG(M.mur,'1305/979',a[1]), EIMG(M['logo-embleme'],'1305/978',a[2]), EIMG(M['logo-construction'],'1305/978',a[3]), EIMG(M['logo-versions'],'1305/978',a[4]), EIMG(M['logo-couleurs'],'1305/978',a[5]), EIMG(M.badge,'1305/979',a[6]), EIMG(M.sticker,'1305/979',a[7]), EIMG(M.affiche,'1305/1140',a[8]), EV(M.couleurs,'870/560',a[9]), EIMG(M.typo,'1305/930',a[10]), res, vb
 ];
 return f.map(x=>[x,'']);
}
'''.replace('__MEDIA__', MEDIA)

for name in ['index.html', 'fr/index.html']:
    p = os.path.join(ROOT, name); s = open(p, encoding='utf-8').read()
    # données projet : Noria (ou Elyte déjà présent) → Elyte
    a = s.index('const P=['); b = s.index('];', a)
    blk = s[a:b]; lines = blk.split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith(" {t:'Noria'") or l.startswith(" {t:'Elyte Club'"))
    lines[i] = P_FR; s = s[:a] + '\n'.join(lines) + s[b:]
    a = s.index('const EN=['); b = s.index('];', a)
    lines = s[a:b].split('\n'); en = [k for k, l in enumerate(lines) if l.startswith(' {')]
    lines[en[i - 1]] = P_EN; s = s[:a] + '\n'.join(lines) + s[b:]
    # mesure du titre (Newsreader 300 italique, -.055em)
    if "'Elyte Club':" not in s: s = s.replace("const ENCRE={", "const ENCRE={'Elyte Club':[.0415,3.694],", 1)
    # CSS
    if '<style id="ely-css">' in s:
        a = s.index('<style id="ely-css">'); b = s.index('</style>', a) + len('</style>\n'); s = s[:a] + CSS + s[b:]
    else:
        a = s.index('<style id="pic-css">'); s = s[:a] + CSS + s[a:]
    # JS
    mark = "/* Elyte Club : figures réelles"
    if mark in s:
        # fin du bloc Elyte = fin de elyFigs, pour ne pas effacer le code ajouté après (ERES, etc.)
        a = s.index(mark); b = s.index("\n}\n", s.index("function elyFigs(", a)) + 3; s = s[:a] + JS + s[b:]
    else:
        b = s.index("/* Route du Rhum : figures réelles"); s = s[:b] + JS + s[b:]
    s = s.replace("q.x==='picard'?picFigs(q):rdrFigs(q)", "q.x==='picard'?picFigs(q):q.x==='elyte'?elyFigs(q):rdrFigs(q)")
    # polices : Zalando Sans Expanded (titres) et Doto (chiffres)
    if 'family=Zalando+Sans+Expanded' not in s:
        s = s.replace('&family=Montserrat:', '&family=Zalando+Sans+Expanded:wght@500;600;900&family=Doto:wght@700&family=Montserrat:', 1)
    open(p, 'w', encoding='utf-8').write(s); print(name, 'ok')
