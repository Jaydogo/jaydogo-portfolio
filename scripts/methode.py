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
         'me': [['Ateliers de cadrage', 'Avec les équipes Picard, cinq lots priorisés.'], ['Usages et données', 'Analytics, parcours d’achat, irritants relevés.'],
                ['Wireframes et prototypes', 'Testés en utilisateurs à chaque lot.'], ['UI et design system', 'Du mobile au 2048 px, accessibilité RGAA.'], ['Specs et recette', 'Avec les développeurs, jusqu’à la mise en ligne.']]},
  'en': {'pb': ['A frozen-food catalogue organised like a warehouse: thousands of items, cold product pages, in-store pickup hidden at the end of the funnel.',
                'Suggest meal ideas, find the right product in three taps, pick delivery or pickup from the start.',
                'The site as a cookbook: appetite first, product second, Picard & Moi at every step.'],
         'me': [['Scoping workshops', 'With the Picard teams, five prioritised releases.'], ['Usage and data', 'Analytics, purchase journeys, pain points.'],
                ['Wireframes and prototypes', 'User-tested for every release.'], ['UI and design system', 'From mobile to 2048 px, RGAA accessibility.'], ['Specs and QA', 'With the developers, all the way to launch.']]}},
 'elyte': {
  'fr': {'pb': ['Un tableur tenu par le staff, des résultats annoncés sur WhatsApp. Personne ne savait où il en était.',
                'Que chaque danseur voie son rang, ses points et la suite, sans rien demander à personne.',
                'Une app web installable, pensée téléphone d’abord, ouverte le dimanche soir comme un réseau social.'],
         'me': [['Cadrage avec le staff', 'Règles de la ligue, ELO, playoffs, posés ensemble.'], ['Prototype en conditions réelles', 'Testé pendant un battle, sur les téléphones des danseurs.'],
                ['Tests avec les danseurs', 'Retours après chaque journée, A/B tests sur les écrans clés.'], ['Design system', 'Jetons, composants et DA de la marque.'], ['Mises à jour continues', 'Une règle validée en semaine, en ligne au battle suivant.']]},
  'en': {'pb': ['A spreadsheet kept by the staff, results announced on WhatsApp. Nobody knew where they stood.',
                'Every dancer sees their rank, their points and what’s next, without asking anyone.',
                'An installable web app, phone first, opened on Sunday night like a social feed.'],
         'me': [['Scoping with the staff', 'League rules, ELO and playoffs, set together.'], ['Prototype in real conditions', 'Tested during a battle, on the dancers’ phones.'],
                ['Testing with dancers', 'Feedback after every battle day, A/B tests on key screens.'], ['Design system', 'Tokens, components and brand direction.'], ['Continuous updates', 'A rule agreed during the week, live by the next battle.']]}},
 'rdr': {
  'fr': {'pb': ['L’ancienne app empilait les actualités : on s’y perdait, et on l’ouvrait peu.',
                'Accompagner 1,5 million de visiteurs au village et le public à distance, avant, pendant et après la course.',
                'Deux usages, une app : le village au premier plan sur place, la course en direct partout ailleurs.'],
         'me': [['Benchmark et audit', 'L’existant et les apps de grandes courses.'], ['Ateliers de cadrage', 'Avec l’organisation, les usages prioritaires.'],
                ['Architecture et parcours', 'Tout trouver en deux gestes.'], ['Prototypes et tests', 'Wireframes, UI et tests utilisateurs.'], ['Suivi du développement', 'iOS, Android et web, jusqu’au départ.']]},
  'en': {'pb': ['The old app stacked news items: people got lost and rarely opened it.',
                'Serve 1.5 million visitors at the race village and the remote audience, before, during and after the race.',
                'Two uses, one app: the village up front on site, the live race everywhere else.'],
         'me': [['Benchmark and audit', 'The existing app and other major-race apps.'], ['Scoping workshops', 'With the organisers, the priority uses.'],
                ['Architecture and journeys', 'Find anything in two taps.'], ['Prototypes and tests', 'Wireframes, UI and user testing.'], ['Development follow-up', 'iOS, Android and web, up to the start.']]}},
 'relais': {
  'fr': {'pb': ['Un catalogue de 580 hôtels et restaurants, plus annuaire que voyage.',
                'Faire rêver sans perdre le chemin de la réservation.',
                'Un magazine de voyage : l’image d’abord, la recherche dans le même écran, trois écrans du rêve au prix.'],
         'me': [['Audit et benchmark', 'L’ancien site et l’hôtellerie de luxe.'], ['Entretiens', 'Voyageurs et équipes réservation, personas et parcours.'],
                ['Architecture', 'Maisons, destinations, inspirations.'], ['Wireframes et tests', 'Le tunnel de réservation testé en utilisateurs.'], ['DA et design system', 'Un seul système pour 580 maisons.']]},
  'en': {'pb': ['A catalogue of 580 hotels and restaurants that read more like a directory than a journey.',
                'Make people dream without losing the way to booking.',
                'A travel magazine: image first, search on the same screen, three screens from dream to price.'],
         'me': [['Audit and benchmark', 'The old site and luxury hospitality.'], ['Interviews', 'Travellers and booking teams, personas and journeys.'],
                ['Architecture', 'Properties, destinations, inspiration.'], ['Wireframes and tests', 'The booking funnel user-tested.'], ['Art direction and design system', 'One system for 580 properties.']]}},
 'dalkia': {
  'fr': {'pb': ['Un site lourd, des dizaines de pages et de photos, pour une marque qui parle de sobriété énergétique.',
                'Consommer moins sans perdre la force de la marque.',
                'Moins de pages, deux nuances, des images en trame verte, et la sobriété expliquée dès l’arrivée.'],
         'me': [['Audit d’éco-conception', 'Poids, pages et parcours passés au crible.'], ['Arborescence resserrée', 'Moins de pages, chacune utile.'],
                ['Système en deux nuances', 'Une palette sobre et une typo système.'], ['Trame d’image', 'Une seule trame pour toutes les photos.'], ['Mesure', 'Poids et requêtes, avant et après.']]},
  'en': {'pb': ['A heavy site, dozens of pages and photos, for a brand that talks about energy sobriety.',
                'Use less without losing the strength of the brand.',
                'Fewer pages, two shades, halftone images, and sobriety explained from the very first screen.'],
         'me': [['Eco-design audit', 'Weight, pages and journeys reviewed.'], ['A tighter sitemap', 'Fewer pages, each one useful.'],
                ['A two-shade system', 'A restrained palette and a system font.'], ['Image halftone', 'One screen for every photo.'], ['Measurement', 'Weight and requests, before and after.']]}},
 'eres': {
  'fr': {'pb': ['Un catalogue de lingerie, de maillots et de prêt-à-porter qui ne racontait pas la Maison.',
                'Désirer comme dans un magazine, acheter sans détour.',
                'La photographie d’abord, le produit juste après : sur la carte, nom, coloris, prix, rien de plus.'],
         'me': [['Audit et benchmark', 'Le site et les maisons de luxe.'], ['Ateliers', 'Avec les équipes e-commerce et marque.'],
                ['Parcours et wireframes', 'Le parcours d’achat testé en utilisateurs.'], ['DA éditoriale et UI', 'Fiche produit, guide des tailles, panier.'], ['Recette et KPI', 'Suivi après la mise en ligne.']]},
  'en': {'pb': ['A lingerie, swimwear and ready-to-wear catalogue that didn’t tell the Maison’s story.',
                'Desire it like a magazine, buy it without detours.',
                'Photography first, product right after: on the card, name, colour, price, nothing more.'],
         'me': [['Audit and benchmark', 'The site and luxury houses.'], ['Workshops', 'With the e-commerce and brand teams.'],
                ['Journeys and wireframes', 'The purchase journey user-tested.'], ['Editorial direction and UI', 'Product page, size guide, basket.'], ['QA and KPIs', 'Tracked after launch.']]}},
 'xaalys': {
  'fr': {'pb': ['Les apps bancaires pour ados ressemblaient à des apps de parents : austères, et vite abandonnées.',
                'Deux utilisateurs dans un cadre bancaire réglementé : un ado qui a envie d’ouvrir l’app, un parent qui la recommande.',
                'Une app de jeune d’abord, le contrôle parental en coulisses : le parent valide, l’ado décide.'],
         'me': [['Parcours ado et parent', 'Deux parcours qui se croisent, de l’ouverture au virement.'], ['Tests utilisateurs', 'Avec des familles, ado et parent ensemble.'],
                ['UI iOS & Android', 'Solde, carte, projets, cagnottes.'], ['Design system', 'Composants partagés entre les deux apps.'], ['Campagne', 'Affiches et réseaux pour le lancement.']]},
  'en': {'pb': ['Banking apps for teens looked like their parents’ apps: austere, and quickly dropped.',
                'Two users in a regulated banking setting: a teen who wants to open the app, a parent who recommends it.',
                'A teen app first, parental control behind the scenes: the parent approves, the teen decides.'],
         'me': [['Teen and parent journeys', 'Two journeys that meet, from sign-up to transfer.'], ['User testing', 'With families, teen and parent together.'],
                ['iOS & Android UI', 'Balance, card, goals, money pots.'], ['Design system', 'Components shared across both apps.'], ['Campaign', 'Posters and social for the launch.']]}},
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
.pm .pm-c.k{background:var(--pmc);color:var(--pmo)}
.pm .pm-c.k em{opacity:.8}
.pm .pm-c.k i{margin-top:14px;font:700 clamp(30px,3vw,44px)/1 "DM Mono",ui-monospace,monospace;font-style:normal;letter-spacing:-.04em}
.pm .pm-c.k b{margin-top:auto}
.pm .pm-c:not(.k) b{margin-top:0}
.pm .pm-c:not(.k) p{margin-top:18px}
@media (max-width:899px){.pm .pm-c{flex-basis:82%}.pm .pm-a{display:none}.pm .pm-n i{opacity:.7}}
</style>
'''

JS = r'''/* Le problème, la méthode : un module par projet, inséré après l'intro (pmAdd autour du choix des figures). */
const PM=__PM__,PML=__LB__;
function pmFig(q){const d=PM[q.x];if(!d)return null;const T=d[lang]||d.fr,L=PML[lang]||PML.fr,n=3+T.me.length;
 const ar=(k,lb)=>`<button type="button" class="pm-a" data-d="${k}" aria-label="${lb}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="${k<0?'M10 3L5 8l5 5':'M6 3l5 5-5 5'}" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>`;
 return `<div class="v rx pm" style="--pmc:${q.c};--pmo:${q.on||'#fff'}"><div class="pm-i"><div class="pm-h"><span>${L.t}</span><div class="pm-n"><i>1 / ${n}</i>${ar(-1,L.prev)}${ar(1,L.next)}</div></div><div class="pm-t" tabindex="0">${T.pb.map((t,k)=>`<div class="pm-c"><b>${L.pb[k]}</b><p>${t}</p></div>`).join('')}${T.me.map((m,k)=>`<div class="pm-c k"><em>${L.me}</em><i>0${k+1}</i><b>${m[0]}</b><p>${m[1]}</p></div>`).join('')}</div></div></div>`}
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
