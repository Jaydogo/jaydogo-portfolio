#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Module « Le problème, la méthode » pour chaque projet : cartes en rangée (flèches sur ordinateur, swipe sur mobile).
Inséré juste après l'intro de chaque projet (JS pmAdd autour du choix des figures). Idempotent.
Relancer :  python3 scripts/methode.py && python3 scripts/pages.py"""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# pb : Avant, Le besoin, Le parti pris  ·  me : [titre, texte]
PM = {
 'picard': {
  'fr': {'pb': ['Un catalogue de surgelés rangé comme un entrepôt : des milliers de références, des fiches froides, le retrait en magasin caché au bout du tunnel.',
                'Donner des idées repas, trouver le bon produit en trois gestes, choisir livraison ou retrait dès l’entrée.',
                'Le site comme un livre de recettes : l’envie d’abord, la référence ensuite, Picard & Moi à chaque étape.'],
         'me': [["Ateliers de cadrage", "Avec les équipes Picard, le chantier découpé en cinq lots, chacun avec un objectif mesurable."], ["Analyse des données", "Analytics et parcours d’achat : où l’on cherche, où l’on abandonne, ce qui se commande ensemble."], ["Personas et scénarios", "Du parent pressé au cuisinier du dimanche : un scénario par lot, comme « un dîner prêt en quinze minutes »."], ["Prototypes testés", "Chaque lot testé sur prototype, en sessions modérées, avant d’entrer en développement."], ["Ce qu’on a appris", "On achète mieux en partant d’une envie : le module recettes est devenu une porte d’entrée vers le panier, et le click & collect se choisit dès l’entrée."], ["Recette et RGAA", "Specs, recette avec les développeurs et contrôle d’accessibilité avant chaque mise en ligne."]]},
  'en': {'pb': ['A frozen-food catalogue organised like a warehouse: thousands of items, cold product pages, in-store pickup hidden at the end of the funnel.',
                'Suggest meal ideas, find the right product in three taps, pick delivery or pickup from the start.',
                'The site as a cookbook: appetite first, product second, Picard & Moi at every step.'],
         'me': [["Scoping workshops", "With the Picard teams, the project split into five releases, each with a measurable goal."], ["Data analysis", "Analytics and purchase journeys: where people search, where they drop off, what gets ordered together."], ["Personas and scenarios", "From the rushed parent to the Sunday cook: one scenario per release, like “dinner ready in fifteen minutes”."], ["Tested prototypes", "Every release tested on a prototype, in moderated sessions, before development."], ["What we learned", "People buy better when they start from a craving: the recipe module became a way into the basket, and click & collect is picked on arrival."], ["QA and accessibility", "Specs, QA with the developers and an RGAA check before every launch."]]}},
 'elyte': {
  'fr': {'pb': ['Un tableur tenu par le staff, des résultats annoncés sur WhatsApp. Personne ne savait où il en était.',
                'Que chaque danseur voie son rang, ses points et la suite, sans rien demander à personne.',
                'Un espace juste et équitable pour chaque danseur, pour progresser dans le bon état d’esprit.<span class="pm-pl"><span><i>01</i>Juste et équitable</span><span><i>02</i>Compétitif</span><span><i>03</i>Des données lisibles</span><span><i>04</i>Encouragement et bienveillance</span></span>'],
         'me': [["Immersion en battle", "Observation sur place : comment le staff note les duels, ce que les danseurs regardent entre deux passages."], ["User stories", "Danseur, juge, staff : une story par rôle, comme « en tant que danseur, je veux voir mon rang sans rien demander »."], ["Prototype sur le terrain", "Une première version sur les téléphones des danseurs, en conditions réelles, dès la première journée."], ["Trois journées de retours", "Entretiens courts entre les battles, trois journées de suite : chaque irritant tranché avant la suivante."], ["Ce qu’on a appris", "Le vrai sujet était la justesse : un système équitable entre les danseurs assidus et ceux qui manquent des journées."], ["Ce qu’on en a fait", "La présence et l’effort récompensés par des badges, des pronostics calculés sur l’ELO pour la tension, et un agent IA qui écrit à chaque danseur après chaque battle."], ["Concevoir et construire", "Logo, direction artistique et design system, puis l’app web (classement, battles, playoffs, espace danseur) et le back-office du staff, développés de bout en bout."], ["Images et vidéo", "Un visuel prêt à poster pour chaque battle, une vidéo explicative des règles et les photos des battles, prises sur place."], ["Itérer en continu", "La version actuelle est née de ces retours et bouge encore : A/B tests avec les danseurs, une règle validée en semaine, en ligne au battle suivant."]]},
  'en': {'pb': ['A spreadsheet kept by the staff, results announced on WhatsApp. Nobody knew where they stood.',
                'Every dancer sees their rank, their points and what’s next, without asking anyone.',
                'A fair and equal space for every dancer, to progress with the right mindset.<span class="pm-pl"><span><i>01</i>Fair and equal</span><span><i>02</i>Competitive</span><span><i>03</i>Readable data</span><span><i>04</i>Encouragement and care</span></span>'],
         'me': [["Battle-day immersion", "Observed on site: how the staff score duels, what dancers check between two rounds."], ["User stories", "Dancer, judge, staff: one story per role, like “as a dancer, I want to see my rank without asking anyone”."], ["Prototype in the field", "A first version on the dancers’ phones, in real conditions, from the very first battle day."], ["Three days of feedback", "Short interviews between battles, three battle days in a row: every pain point settled before the next one."], ["What we learned", "The real issue was fairness: a system that stays fair between regulars and dancers who miss battle days."], ["What we did with it", "Attendance and effort rewarded with badges, ELO-based predictions to build tension, and an AI agent that writes to each dancer after every battle."], ["Design and build", "Logo, art direction and design system, then the web app (rankings, battles, playoffs, dancer area) and the staff back office, built end to end."], ["Images and video", "A ready-to-post visual for every battle, an explainer video of the rules and battle photography, shot on site."], ["Continuous iteration", "Today’s version came out of that feedback and keeps evolving: A/B tests with the dancers, a rule agreed during the week, live by the next battle."]]}},
 'rdr': {
  'fr': {'pb': ['L’ancienne app empilait les actualités : on s’y perdait, et on l’ouvrait peu.',
                'Accompagner 1,5 million de visiteurs au village et le public à distance, avant, pendant et après la course.',
                'Une app qui suit le temps de l’événement : avant, on prépare le départ ; pendant, la course en direct ; après, les résultats et les souvenirs.'],
         'me': [["Audit et benchmark", "L’ancienne app face aux apps de grandes courses : ce qui fait revenir le public, ce qui le perd."], ["Ateliers de cadrage", "Avec l’organisation, deux publics posés : le village sur place, la course à distance."], ["Personas et scénarios", "Le visiteur du village et le fan à distance : un scénario chacun, du départ de Saint-Malo à l’arrivée en Guadeloupe."], ["Architecture de l’information", "Quatre entrées seulement, pour tout trouver en deux gestes."], ["Tests sur prototype", "Les parcours clés testés avant le départ : suivre un skipper, trouver un stand, une animation."], ["Ce qu’on a appris", "Le public n’attend pas la même chose avant, pendant et après la course : l’app adapte son accueil en temps réel, du village au live, puis aux arrivées."]]},
  'en': {'pb': ['The old app stacked news items: people got lost and rarely opened it.',
                'Serve 1.5 million visitors at the race village and the remote audience, before, during and after the race.',
                'An app that follows the event’s timeline: before, getting ready for the start; during, the race live; after, results and memories.'],
         'me': [["Audit and benchmark", "The old app against other major-race apps: what brings the audience back, what loses it."], ["Scoping workshops", "With the organisers, two audiences defined: the village on site, the race from afar."], ["Personas and scenarios", "The village visitor and the remote fan: one scenario each, from the Saint-Malo start to the Guadeloupe finish."], ["Information architecture", "Only four entry points, to find anything in two taps."], ["Prototype testing", "Key journeys tested before the start: follow a skipper, find a stand or an event."], ["What we learned", "The audience wants different things before, during and after the race: the app adapts its home screen in real time, from the village to the live race, then the finishes."]]}},
 'relais': {
  'fr': {'pb': ['Un catalogue de 580 hôtels et restaurants, plus annuaire que voyage.',
                'Faire rêver sans perdre le chemin de la réservation.',
                'Un magazine de voyage : l’image d’abord, la recherche dans le même écran, trois écrans du rêve au prix.'],
         'me': [["Recherche terrain", "Entretiens avec des maisons et leurs équipes réservation : ce que demande le voyageur, où il bloque."], ["Personas", "Issus des entretiens : celui qui rêve, celui qui réserve, celui qui offre un séjour."], ["« Comment pourrait-on… »", "Idéation puis priorisation avec le client : faire rêver sans jamais éloigner la réservation."], ["Atelier d’arborescence", "Tri et rangement avec Relais & Châteaux : maisons, destinations et inspirations, chacune à sa place."], ["Validation par les maisons", "Le prototype repassé devant les mêmes équipes : vocabulaire, services et infos clés vérifiés par ceux qui reçoivent."], ["Tests voyageurs", "Tests modérés avec des voyageurs sur la recherche et le tunnel : dates, chambres, prix."], ["Ce qu’on a appris", "Les maisons refusaient d’être comparées sur le prix : les cartes montrent l’expérience d’abord, le tarif n’apparaît qu’une fois les dates choisies."]]},
  'en': {'pb': ['A catalogue of 580 hotels and restaurants that read more like a directory than a journey.',
                'Make people dream without losing the way to booking.',
                'A travel magazine: image first, search on the same screen, three screens from dream to price.'],
         'me': [["Field research", "Interviews with properties and their booking teams: what travellers ask for, where they get stuck."], ["Personas", "Drawn from the interviews: the dreamer, the booker, the one giving a stay as a gift."], ["“How might we…”", "Ideation then prioritisation with the client: inspire without ever pushing booking away."], ["Sitemap workshop", "Sorting with Relais & Châteaux: properties, destinations and inspiration, each in its place."], ["Validated by the properties", "The prototype shown to the same teams: wording, services and key details checked by the people who host."], ["Traveller testing", "Moderated tests with travellers on search and the booking funnel: dates, rooms, price."], ["What we learned", "Properties refused to be compared on price: cards show the experience first, the rate only appears once dates are set."]]}},
 'dalkia': {
  'fr': {'pb': ['Un site lourd, des dizaines de pages et de photos, pour une marque qui parle de sobriété énergétique.',
                'Consommer moins sans perdre la force de la marque.',
                'Moins de pages, deux nuances, des images en trame verte, et la sobriété expliquée dès l’arrivée.'],
         'me': [["Personas et scénarios", "Collectivité, industriel, candidat : un scénario par cible, qui a servi de script aux tests."], ["Tri de cartes", "Avec les équipes Dalkia, chaque page gardée, fusionnée ou supprimée : une arborescence divisée par deux."], ["Priorisation", "Chaque fonctionnalité doit servir un parcours réel, sinon elle sort du périmètre."], ["Tests de parcours", "Des utilisateurs en situation, sur les scénarios des personas : trouver une offre, une agence, un contact."], ["Tests d’accessibilité", "Sessions avec des personnes en situation de handicap : lecteur d’écran, navigation clavier, contrastes."], ["Ce qu’on a appris", "Moins, c’était mieux : avec quatre fois moins de pages, les testeurs trouvaient plus vite, et le site émet 64 % de moins (audit EcoIndex)."], ["Grille d’éco-conception", "Une grille de bonnes pratiques suivie écran par écran, du poids des images au nombre de requêtes."]]},
  'en': {'pb': ['A heavy site, dozens of pages and photos, for a brand that talks about energy sobriety.',
                'Use less without losing the strength of the brand.',
                'Fewer pages, two shades, halftone images, and sobriety explained from the very first screen.'],
         'me': [["Personas and scenarios", "Local authority, manufacturer, job seeker: one scenario per audience, later used as the test script."], ["Card sorting", "With the Dalkia teams, every page kept, merged or dropped: a sitemap cut in half."], ["Prioritisation", "Every feature has to serve a real journey, or it leaves the scope."], ["Journey testing", "Users on real tasks, following the persona scenarios: find an offer, a branch, a contact."], ["Accessibility testing", "Sessions with people with disabilities: screen reader, keyboard navigation, contrast."], ["What we learned", "Less was better: with four times fewer pages, testers found things faster, and the site emits 64% less (EcoIndex audit)."], ["Eco-design checklist", "A best-practice checklist followed screen by screen, from image weight to request count."]]}},
 'eres': {
  'fr': {'pb': ['Un catalogue de lingerie, de maillots et de prêt-à-porter qui ne racontait pas la Maison.',
                'Désirer comme dans un magazine, acheter sans détour.',
                'La photographie d’abord, le produit juste après : sur la carte, nom, coloris, prix, rien de plus.'],
         'me': [["Personas et user stories", "La fidèle et la nouvelle cliente : des stories comme « je veux connaître ma taille avant d’ajouter au panier »."], ["Cartographie du parcours", "De l’inspiration au panier, les moments où la cliente hésite et décroche."], ["Atelier d’architecture", "Avec les équipes e-commerce et marque : lingerie, bain, prêt-à-porter, et la place des collections."], ["Tests sur prototype", "Fiche produit et guide des tailles testés en priorité, là où l’hésitation coûtait le plus."], ["Ce qu’on a appris", "Les clientes pensent en parure, pas en pièce : haut et bas réunis sur une même fiche, chacun dans sa taille, au lieu de deux fiches à assembler. Le panier se remplit par ensemble."], ["Recette et KPI", "Recette avec l’équipe e-commerce, puis suivi des indicateurs après la mise en ligne."]]},
  'en': {'pb': ['A lingerie, swimwear and ready-to-wear catalogue that didn’t tell the Maison’s story.',
                'Desire it like a magazine, buy it without detours.',
                'Photography first, product right after: on the card, name, colour, price, nothing more.'],
         'me': [["Personas and user stories", "The loyal client and the newcomer: stories like “I want to know my size before adding to basket”."], ["Journey mapping", "From inspiration to basket, the moments where shoppers hesitate and drop off."], ["Architecture workshop", "With the e-commerce and brand teams: lingerie, swim, ready-to-wear, and where collections live."], ["Prototype testing", "Product page and size guide tested first, where hesitation cost the most."], ["What we learned", "Shoppers think in sets, not pieces: top and bottom on one product page, each in its own size, instead of two pages to match up. Baskets fill by the set."], ["QA and KPIs", "QA with the e-commerce team, then KPI tracking after launch."]]}},
 'xaalys': {
  'fr': {'pb': ['Les apps bancaires pour ados ressemblaient à des apps de parents : austères, et vite abandonnées.',
                'Deux utilisateurs dans un cadre bancaire réglementé : un ado qui a envie d’ouvrir l’app, un parent qui la recommande.',
                'Apprendre à gérer son argent en jouant : budget, cagnotte et dépenses suivies en direct, le contrôle parental en coulisses. Tout l’inverse d’une banque traditionnelle.'],
         'me': [["Personas et scénario", "L’ado de 14 ans et son parent : le même scénario vu des deux côtés, du premier argent de poche au premier paiement."], ["Card sorting", "Avec l’équipe Xaalys, chaque fonctionnalité rangée côté ado, côté parent, ou partagée."], ["Priorisation", "Matrice valeur / effort : ce qui sort au lancement, ce qui attend la version suivante."], ["Tests en famille", "Prototype cliquable testé par une dizaine d’ados, chacun avec son parent, en sessions modérées."], ["Test comparatif", "Deux versions de l’ouverture de compte et de l’accueil sur prototype, chacune testée par la moitié des familles."], ["Ce qu’on a appris", "Les ados s’engagent quand l’argent devient un jeu, pas un relevé : défis, cagnotte à projets et budget mis à jour à chaque dépense. Ils tiennent leur budget, là où une banque classique ne montre qu’un solde."]]},
  'en': {'pb': ['Banking apps for teens looked like their parents’ apps: austere, and quickly dropped.',
                'Two users in a regulated banking setting: a teen who wants to open the app, a parent who recommends it.',
                'Learning to manage money by playing: budget, savings pot and spending tracked live, parental control behind the scenes. The opposite of a traditional bank.'],
         'me': [["Personas and scenario", "A 14-year-old and their parent: the same scenario from both sides, from first pocket money to first payment."], ["Card sorting", "With the Xaalys team, every feature placed on the teen side, the parent side, or shared."], ["Prioritisation", "Value / effort matrix: what ships at launch, what waits for the next version."], ["Family testing", "A clickable prototype tested by around ten teens, each with a parent, in moderated sessions."], ["Comparative test", "Two prototype versions of sign-up and home, each tested by half of the families."], ["What we learned", "Teens engage when money becomes a game, not a statement: challenges, a goals pot and a budget updated with every purchase. They keep to their budget, where a traditional bank only shows a balance."]]}},
}
LB = {'fr': {'t': 'Le problème, la méthode', 'pb': ['Avant', 'Le besoin', 'Le parti pris'], 'me': 'Méthode', 'prev': 'Carte précédente', 'next': 'Carte suivante'},
      'en': {'t': 'The problem, the method', 'pb': ['Before', 'The need', 'The call'], 'me': 'Method', 'prev': 'Previous card', 'next': 'Next card'}}

CSS = r'''<style id="pm-css">
/* Le problème, la méthode : cartes en rangée, flèches (souris) ou swipe (doigt). Couleurs du projet en variables. */
.fig .v.pm{height:auto;min-height:0;display:block;overflow:hidden;background:#F3EEE6;color:#141412;padding:clamp(24px,4vw,52px) 0 clamp(24px,4vw,52px)}
.fig figure .v.pm>.pm-i{display:block;width:100%;transform:none!important;position:static}
.pm .pm-h{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:0 clamp(24px,4vw,52px);width:auto!important}
.pm .pm-h span{font:400 11px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--pmc)}
.pm .pm-n{display:flex;align-items:center;gap:8px}
.pm .pm-n i{font:400 11px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.1em;font-style:normal;opacity:.55;min-width:3.4em;text-align:right}
.pm .pm-a{width:44px;height:44px;border-radius:999px;border:1px solid rgba(20,20,18,.18);background:transparent;color:inherit;display:grid;place-items:center;cursor:pointer;transition:background .25s,color .25s,opacity .25s}
.pm .pm-a:hover{background:#141412;color:#F3EEE6}.pm .pm-a:disabled{opacity:.25;pointer-events:none}
.pm .pm-a svg{width:16px;height:16px}
.pm .pm-t{display:flex;gap:8px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 clamp(24px,4vw,52px);padding:clamp(22px,3vw,36px) clamp(24px,4vw,52px) 2px;scrollbar-width:none;overscroll-behavior-x:contain;width:auto!important}
.pm .pm-t::-webkit-scrollbar{display:none}
.pm .pm-c{flex:0 0 calc((100% - 16px)/3);scroll-snap-align:start;min-height:clamp(230px,22vw,300px);padding:clamp(20px,2.4vw,32px);display:flex;flex-direction:column;background:#fff;color:#141412}
.pm .pm-c em{font:400 11px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;font-style:normal;opacity:.6}
.pm .pm-c b{display:block;margin-top:auto;font:700 clamp(20px,1.9vw,26px)/1.08 Archivo,system-ui,sans-serif;font-stretch:112%;letter-spacing:-.025em}
.pm .pm-c p{margin:14px 0 0;font:400 clamp(14px,1.1vw,16px)/1.5 "Work Sans",system-ui,sans-serif;opacity:.78}
.pm .pm-pl{display:block;margin-top:clamp(18px,2vw,26px);opacity:1}
.pm .pm-pl span{display:flex;align-items:baseline;gap:14px;padding:11px 0;border-top:1px solid rgba(20,20,18,.14);font:600 clamp(15px,1.2vw,17px)/1.25 Archivo,system-ui,sans-serif;font-stretch:108%;letter-spacing:-.01em;color:#141412}
.pm .pm-pl span:last-child{border-bottom:1px solid rgba(20,20,18,.14)}
.pm .pm-pl i{font:400 11px/1 "DM Mono",ui-monospace,monospace;font-style:normal;letter-spacing:.06em;color:var(--pmc);filter:brightness(.85)}
.pm .pm-c.k{background:var(--pmc);color:var(--pmo)}
.pm .pm-c.k em{opacity:.8}
.pm .pm-c.k i{margin-top:14px;font:700 clamp(30px,3vw,44px)/1 "DM Mono",ui-monospace,monospace;font-style:normal;letter-spacing:-.04em}
.pm .pm-c.k b{margin-top:clamp(36px,4.4vw,64px)}
.pm .pm-c:not(.k) b{margin-top:0}
.pm .pm-c:not(.k) p{margin-top:18px}
.pm .pm-c.ap{flex-basis:calc((100% - 16px)/3*2 + 8px);background:#141412;color:#F3EEE6;justify-content:flex-start;gap:clamp(28px,3.4vw,52px)}
.pm .pm-c.ap em{color:var(--pmc);opacity:1;filter:brightness(1.35) saturate(1.1)}
.pm .pm-c.ap p{margin:0;opacity:1;font:600 clamp(18px,2.2vw,32px)/1.24 Archivo,system-ui,sans-serif;font-stretch:108%;letter-spacing:-.02em;max-width:30ch}
@media (max-width:899px){.pm .pm-c,.pm .pm-c.ap{flex-basis:82%}.pm .pm-a{display:none}.pm .pm-n i{opacity:.7}}
</style>
'''

JS = r'''/* Le problème, la méthode : un module par projet, inséré après l'intro (pmAdd autour du choix des figures). */
const PM=__PM__,PML=__LB__;
function pmFig(q){const d=PM[q.x];if(!d)return null;const T=d[lang]||d.fr,L=PML[lang]||PML.fr,li=T.me.findIndex(m=>/^(Ce qu|What we learned)/.test(m[0])),ap=li<0?null:T.me[li],me=T.me.filter((m,k)=>k!==li),n=3+me.length+(ap?1:0);
 const ar=(k,lb)=>`<button type="button" class="pm-a" data-d="${k}" aria-label="${lb}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="${k<0?'M10 3L5 8l5 5':'M6 3l5 5-5 5'}" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>`;
 return `<div class="v rx pm" style="--pmc:${q.c};--pmo:${q.on||'#fff'}"><div class="pm-i"><div class="pm-h"><span>${L.t}</span><div class="pm-n"><i>1 / ${n}</i>${ar(-1,L.prev)}${ar(1,L.next)}</div></div><div class="pm-t" tabindex="0">${T.pb.map((t,k)=>`<div class="pm-c"><b>${L.pb[k]}</b><p>${t}</p></div>`).join('')}${ap?`<div class="pm-c ap"><em>${ap[0]}</em><p>${ap[1]}</p></div>`:''}${me.map((m,k)=>`<div class="pm-c k"><em>${L.me}</em><i>0${k+1}</i><b>${m[0]}</b><p>${m[1]}</p></div>`).join('')}</div></div></div>`}
function pmAdd(q,f){const h=pmFig(q);if(!h)return f;const o=f.slice();let i=o.findIndex(x=>/class="[^"]*-intro/.test(x[0]));i=i<0?Math.min(2,o.length):i+1;o.splice(i,0,[h,'']);return o}
document.addEventListener('click',e=>{const b=e.target.closest('.pm-a');if(!b)return;const t=b.closest('.pm').querySelector('.pm-t'),c=t.querySelector('.pm-c');t.scrollBy({left:(c.offsetWidth+8)*+b.dataset.d,behavior:'smooth'})});
document.addEventListener('scroll',e=>{const t=e.target;if(!(t instanceof Element)||!t.classList.contains('pm-t'))return;const m=t.closest('.pm'),c=[...t.children],w=c[0].offsetWidth+8,k=Math.round(t.scrollLeft/w),end=t.scrollLeft+t.clientWidth>=t.scrollWidth-4;
 m.querySelector('.pm-n i').textContent=`${end?c.length:Math.min(c.length,k+1)} / ${c.length}`;m.querySelector('[data-d="-1"]').disabled=t.scrollLeft<4;m.querySelector('[data-d="1"]').disabled=end},true);
'''.replace('__PM__', json.dumps(PM, ensure_ascii=False)).replace('__LB__', json.dumps(LB, ensure_ascii=False))

for name in ['index.html', 'fr/index.html']:
    p = os.path.join(ROOT, name); s = open(p, encoding='utf-8').read()
    if '<style id="pm-css">' in s:
        a = s.index('<style id="pm-css">'); b = s.index('</style>', a) + len('</style>\n'); s = s[:a] + CSS + s[b:]
    else:
        a = s.index('<style id="ely-css">'); s = s[:a] + CSS + s[a:]
    mark = "/* Le problème, la méthode : un module"
    if mark in s:
        a = s.index(mark); b = s.index('},true);\n', a) + len('},true);\n'); s = s[:a] + JS + s[b:]
    else:
        a = s.index('/* Mockups Photoshop'); s = s[:a] + JS + s[a:]
    old = "v=q.x?mkAdd(q,("
    if old in s:
        s = s.replace(old, "v=q.x?pmAdd(q,mkAdd(q,(", 1)
        s = s.replace(":rdrFigs(q))):vues(q,i)", ":rdrFigs(q)))):vues(q,i)", 1)
    open(p, 'w', encoding='utf-8').write(s); print(name, 'ok')
