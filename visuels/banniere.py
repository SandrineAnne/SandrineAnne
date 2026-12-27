#!/usr/bin/env python3
"""La bannière du profil : images/j-arrive.svg, et images/j-arrive-tel.svg pour les petits écrans. Un triporteur file de mairie en mairie, et son fil coud la route.
Tout est dans le fichier : textes en tracés, animation en CSS, jouée une fois. Sans animation (réglage du visiteur), l'image d'arrivée s'affiche.
La rue vient de la page des outils : python3 banniere.py ../../SandrineAnne.github.io"""
import io, math, pathlib, re, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont

ICI = pathlib.Path(__file__).resolve().parent
PAGE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ICI.parent.parent / 'SandrineAnne.github.io')
sys.path.insert(0, str(PAGE / 'outils'))
from dessins import village

B = TTFont(ICI / 'polices/bricolage-800.woff2')
F = instantiateVariableFont(TTFont(ICI / 'polices/figtree.woff2'), {'wght': 750})


def trace(t, police, taille, x, y, ancre='start', serre=0):
    """Un texte en tracé : aucune police à charger, le même dessin partout."""
    g, m, e = police.getGlyphSet(), police.getBestCmap(), taille / police['head'].unitsPerEm
    noms = [m[ord(c)] for c in t]; larg = sum(g[n].width * e + serre for n in noms) - serre
    x -= {'start': 0, 'middle': larg / 2, 'end': larg}[ancre]; d = []
    for n in noms:
        p = SVGPathPen(g, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')); g[n].draw(TransformPen(p, (e, 0, 0, -e, x, y))); d.append(p.getCommands()); x += g[n].width * e + serre
    return ''.join(d), larg


ENCRE, JAUNE, CORAIL, CIEL, VERT = '#1b1e55', '#ffd95a', '#e8503a', '#2d8fd5', '#1d7a63'
DUREE, ARRIVEE = 4.2, 1010

# Les jambes : hanche, genou, pédale. Les angles sont calculés pour un tour, puis joués en boucle pendant le trajet.
HANCHE, PEDALIER, MANIV, CUISSE, TIBIA = (-40, -96), (-14, -34), 14, 41, 42


def jambe(a):
    px, py = PEDALIER[0] + MANIV * math.cos(a), PEDALIER[1] + MANIV * math.sin(a); dx, dy = px - HANCHE[0], py - HANCHE[1]; d = min(math.hypot(dx, dy), CUISSE + TIBIA - .5)
    c = math.atan2(dy, dx) - math.acos((CUISSE ** 2 + d ** 2 - TIBIA ** 2) / (2 * CUISSE * d)); gx, gy = HANCHE[0] + CUISSE * math.cos(c), HANCHE[1] + CUISSE * math.sin(c)
    return math.degrees(c), math.degrees(math.atan2(py - gy, px - gx) - c)


def tour(nom, k, decal):
    return f'@keyframes {nom}{{' + ''.join(f'{i * 100 / 12:.4g}%{{transform:rotate({jambe(decal + i * math.pi / 6)[k]:.1f}deg)}}' for i in range(13)) + '}'


def une_jambe(n, decal, couleur, pied):
    c, t = jambe(decal)
    return (f'<g transform="translate({HANCHE[0]} {HANCHE[1]})"><g class="roule cu{n}" style="transform:rotate({c:.1f}deg)"><path d="M0 0H{CUISSE}" stroke="{couleur}" stroke-width="15" stroke-linecap="round"/>'
            f'<g transform="translate({CUISSE} 0)"><g class="roule ti{n}" style="transform:rotate({t:.1f}deg)"><path d="M0 0H{TIBIA - 6}" stroke="{couleur}" stroke-width="12" stroke-linecap="round"/><path d="M{TIBIA - 3} 4v-17" stroke="{pied}" stroke-width="11" stroke-linecap="round"/></g></g></g></g>')


def roue(x, r):
    rais = ''.join(f'<path d="M0 0L{(r - 3) * math.cos(a):.1f} {(r - 3) * math.sin(a):.1f}"/>' for a in [i * math.pi / 4 for i in range(8)])
    return f'<g transform="translate({x} {-r})"><g class="tourne" stroke="#c9cde0" stroke-width="2">{rais}</g><circle r="{r - 3}" fill="none" stroke="{ENCRE}" stroke-width="7"/><circle r="5" fill="{ENCRE}"/></g>'


def triporteur():
    s = une_jambe(2, math.pi, '#12143c', '#8f2c1c')
    s += roue(-84, 32)
    # la bobine, sur le porte-bagages
    s += f'<path d="M-120-74h54M-84-34l-14-38" stroke="{ENCRE}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-120-84c-30 22-36 80-46 122" fill="none" stroke="{CORAIL}" stroke-width="5.500" stroke-linecap="round"/><g transform="translate(-96 -100)"><path d="M-24-22h48v44h-48z" fill="{CORAIL}"/><path d="M-24-12h48M-24-2h48M-24 8h48" stroke="#b93522" stroke-width="3"/><rect x="-31" y="-31" width="62" height="11" rx="4" fill="#fff3d6"/><rect x="-31" y="20" width="62" height="11" rx="4" fill="#fff3d6"/></g>'
    # le cadre
    s += f'<path d="M-84-32L-14-34-40-86M-14-34L36-60M-40-80L30-74" fill="none" stroke="{VERT}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M-56-90h30" stroke="{ENCRE}" stroke-width="10" stroke-linecap="round"/><circle cx="-14" cy="-34" r="8" fill="{ENCRE}"/>'
    # ce qui dépasse de la caisse : plan roulé, règle, clé, ciseaux, crayon
    s += ('<g class="saute"><g transform="rotate(-14 52 -100)"><rect x="44" y="-172" width="17" height="86" rx="8" fill="#fff"/><path d="M44-160h17M44-150h17" stroke="#8fb4cf" stroke-width="3"/></g>'
          f'<g transform="rotate(9 84 -100)"><rect x="74" y="-186" width="16" height="100" rx="3" fill="{VERT}"/><path d="M74-176h7M74-164h7M74-152h7M74-140h7M74-128h7" stroke="#fff" stroke-width="2.5"/></g>'
          f'<g transform="rotate(26 108 -100)" fill="none" stroke="{ENCRE}" stroke-width="7" stroke-linecap="round"><path d="M108-92v-34"/><circle cx="99" cy="-139" r="10"/><circle cx="118" cy="-139" r="10"/></g>'
          f'<g transform="rotate(-4 66 -100)"><path d="M64-90v-40" stroke="{CIEL}" stroke-width="13"/><path d="M57.500-130h13l-6.500-15z" fill="#f0c39c"/></g></g>')
    s += roue(82, 27)
    s += (f'<path d="M18-100h122l-12 62H34z" fill="{CORAIL}"/><path d="M18-100h122l-2.700 14H22z" fill="#b93522"/><path d="M80-46l-13-13a8 8 0 0 1 13-10 8 8 0 0 1 13 10z" fill="#fff"/>'
          f'<path d="M14-74l-6-44M-2-120h20" stroke="{ENCRE}" stroke-width="7" stroke-linecap="round"/>')
    s += une_jambe(1, 0, ENCRE, CORAIL)
    # la personne, penchée vers l'avant
    s += (f'<g class="corps"><path d="M-40-96L-12-148" stroke="{CIEL}" stroke-width="34" stroke-linecap="round"/><path d="M-55-112l31 16M-47-127l31 16M-38-142l31 16" stroke="#fff" stroke-width="5"/>'
          f'<path class="echarpe" d="M-8-164c-20-10-34 6-54-4s-30 2-44-6c6 14 2 16 6 24 14 4 26-6 44 2s34-6 48 2z" fill="{CORAIL}"/>'
          '<g class="cheveux"><path d="M-8-186c-14-8-24 2-36-4s-20 0-28-4c2 10 8 14 16 15-4 2-8 2-12 1 10 12 24 8 34 4 12-4 20 0 28-2z" fill="#5a2f22"/></g><circle cx="8" cy="-184" r="20" fill="#e3a981"/><path d="M-12-188c-2 10 0 18 6 23 4-6 5-14 4-22z" fill="#5a2f22"/>'
          '<path d="M12-176c5 5 11 3 13-2" fill="none" stroke="#7a3b22" stroke-width="3" stroke-linecap="round"/><circle cx="18" cy="-187" r="2.600" fill="#1b1e55"/>'
          f'<path d="M-14-184a22 22 0 0 1 43-7c-14 1-29 3-43 7z" fill="#fff"/><path d="M-8-196l30-8" stroke="{CORAIL}" stroke-width="5" stroke-linecap="round"/>'
          f'<path d="M-14-146L8-128 10-120" fill="none" stroke="{CIEL}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="-119" r="7" fill="#e3a981"/></g>')
    return s


def bulle(x, y, t, fond, encre, cls, taille=31, pointe=0):
    d, l = trace(t, F, taille, x, y - 14, 'middle'); w = l / 2 + 22
    return f'<g class="{cls}"><path d="M{x - w:.0f} {y - 40}a14 14 0 0 1 14-14h{2 * w - 28:.0f}a14 14 0 0 1 14 14v30a14 14 0 0 1-14 14H{x + pointe + 14:.0f}l-14 18-8-18H{x - w + 14:.0f}a14 14 0 0 1-14-14z" fill="{fond}"/><path d="{d}" fill="{encre}"/></g>'


def fabriquer(tel=False):
    L, H, sol, arr = (620, 590, 508, 420) if tel else (1280, 500, 418, ARRIVEE)
    soleil, tb = (440, 26) if tel else (1060, 31)
    V = village('jour'); V = re.sub(r'^<svg[^>]*>|</svg>$', '', V)
    V = re.sub(r'<path class="(sol|trottoir)"[^>]*/>', '', V)
    V = re.sub(r'<text class="mot"([^>]*)>([^<]*)</text>', lambda m: (lambda a: f'<path fill="{ENCRE}" d="{trace(m[2], F, 10, float(a["x"]), float(a["y"]), "middle", .6)[0]}"/>')(dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m[1]))), V)
    css = (PAGE / 'outils/page.css').read_text('utf-8'); classes = set(' '.join(re.findall(r'class="([^"]+)"', V)).split())
    regles = []
    for sel, corps in re.findall(r'([^{}]+)\{([^{}]*)\}', css[css.index('/* Le village */'):css.index('/* Les objets */')]):
        bons = [q.strip() for q in sel.split('*/')[-1].split(',') if 'nuitee' not in q and 'objet' not in q and set(re.findall(r'\.([\w-]+)', q)) <= classes | {'village'}]
        if bons and 'font:' not in corps: regles.append(','.join(bons) + '{' + corps.strip() + '}')

    demande, _ = trace('Quelqu’un a dit « il faudrait » ?', F, *((37, 30, 58) if tel else (36, 62, 62)))
    titre, _ = trace('J’arrive !', B, 170 if tel else 158, 0, 0, serre=-3)
    BULLES = [(724, 126, 'Le toit fuit !', 'Ouf !', .30), (900, 70, 'Et le budget ?', 'Il tient !', .42), (1108, 132, 'La salle, libre ?', 'Merci !', .54)]
    if tel: BULLES = [(116, 286, 'Le toit fuit !', 'Ouf !', .34), (220, 356, 'Et le budget ?', 'Il tient !', .44), (498, 290, 'La salle, libre ?', 'Merci !', .56)]
    qs = ''.join(bulle(x, y, q, '#fff', ENCRE, f'q q{i}', tb) + bulle(x, y, r, VERT, '#fff', f'r r{i}', 31) for i, (x, y, q, r, _) in enumerate(BULLES))
    conf = ''.join(f'<g class="conf c{i}" transform="translate({x} {y + 46})">' + ''.join(f'<path d="M-5-4h10v8H-5z" fill="{[CORAIL, "#fff", CIEL, VERT, "#ff9d3c"][k % 5]}" style="--dx:{(k - 4) * 21}px;--dy:{-34 - (k * 37 % 50)}px;--r:{k * 70}deg"/>' for k in range(9)) + '</g>' for i, (x, y, *_) in enumerate(BULLES))
    anim = ''.join(f'.q{i}{{animation:poser {DUREE}s both;--a:{.05 + i * .06:.2f}}}' for i in range(3))


    def fenetre(nom, avant, t):   # la question s'en va, la réponse arrive, quand le triporteur passe
        a, b = 100 * t, 100 * t + 5
        return (f'@keyframes q{nom}{{0%{{opacity:0;transform:scale(.4)}}{4 + nom * 5}%{{opacity:0;transform:scale(.4)}}{9 + nom * 5}%{{opacity:1;transform:scale(1.08)}}{12 + nom * 5}%,{a:.0f}%{{opacity:1;transform:scale(1)}}{b:.0f}%,100%{{opacity:0;transform:scale(.6)}}}}'
                f'@keyframes r{nom}{{0%,{a:.0f}%{{opacity:0;transform:scale(.4)}}{b + 1:.0f}%{{opacity:1;transform:scale(1.18)}}{b + 6:.0f}%,100%{{opacity:1;transform:scale(1)}}}}'
                f'.q{nom}{{animation:q{nom} {DUREE}s both}}.r{nom}{{animation:r{nom} {DUREE}s both}}.c{nom} path{{animation:conf .9s {DUREE * t:.2f}s both cubic-bezier(.2,.7,.4,1)}}')


    style = ''.join(regles) + f'''
    .q{{opacity:0}}.q,.r{{transform-box:fill-box;transform-origin:50% 100%}}.conf path{{opacity:0}}.trait{{opacity:0}}
    .tourne,.roule{{transform-origin:0 0}}
    {tour('cu1', 0, 0)}{tour('ti1', 1, 0)}{tour('cu2', 0, math.pi)}{tour('ti2', 1, math.pi)}
    @keyframes route{{0%,8%{{transform:translateX(-300px);animation-timing-function:cubic-bezier(.25,.2,.5,1)}}72%{{transform:translateX({arr + 46}px);animation-timing-function:ease-in-out}}84%{{transform:translateX({arr - 8}px)}}92%,100%{{transform:translateX({arr}px)}}}}
    @keyframes freine{{0%,60%{{transform:rotate(0)}}70%{{transform:rotate(9deg)}}80%{{transform:rotate(-3deg)}}88%,100%{{transform:rotate(0)}}}}
    @keyframes saute{{0%,64%{{transform:translateY(0)}}72%{{transform:translateY(-30px) rotate(5deg)}}82%{{transform:translateY(5px)}}88%,100%{{transform:translateY(0)}}}}
    @keyframes tourne{{to{{transform:rotate(360deg)}}}}
    @keyframes vent{{from{{transform:skewY(-7deg)}}to{{transform:skewY(9deg)}}}}
    @keyframes conf{{0%{{opacity:0;transform:none}}6%{{opacity:1}}100%{{opacity:0;transform:translate(var(--dx),calc(var(--dy) + 60px)) rotate(var(--r))}}}}
    @keyframes elan{{0%{{transform:rotate(-4deg) scale(.7);opacity:0}}12%{{transform:rotate(-7deg) scale(1.06);opacity:1}}20%,100%{{transform:rotate(-4deg);opacity:1}}}}
    @keyframes trait{{0%,10%{{opacity:0}}18%,58%{{opacity:.8}}68%,100%{{opacity:0}}}}
    .velo{{transform:translateX({arr}px)}}.titre{{transform:rotate(-4deg);transform-origin:{'300px 170px' if tel else '320px 150px'}}}
    @media (prefers-reduced-motion:no-preference){{
    .velo{{animation:route {DUREE}s both}}.assiette{{animation:freine {DUREE}s both;transform-origin:82px 0}}.saute{{animation:saute {DUREE}s both;transform-origin:80px -90px}}.titre{{animation:elan {DUREE}s both}}
    .tourne{{animation:tourne .42s 7 linear}}{''.join(f'.{c}{{animation:{c} .5s 6 linear}}' for c in ('cu1', 'ti1', 'cu2', 'ti2'))}
    .cheveux{{animation:vent .26s 12 alternate ease-in-out;transform-box:fill-box;transform-origin:100% 50%}}.echarpe{{animation:vent .22s 14 alternate ease-in-out;transform-box:fill-box;transform-origin:100% 50%}}.trait{{animation:trait {DUREE}s both}}
    {''.join(fenetre(i, 0, t) for i, (*_, t) in enumerate(BULLES))}
    }}'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}" role="img" aria-label="Quelqu’un a dit « il faudrait » ? J’arrive ! Un triporteur chargé d’outils file de mairie en mairie, et son fil coud la route derrière lui.">
    <style>{style}</style>
    <clipPath id="bord"><rect width="{L}" height="{H}" rx="26"/></clipPath>
    <g clip-path="url(#bord)"><rect width="{L}" height="{H}" fill="{JAUNE}"/>
    <g fill="#ffcb3d"><circle cx="{soleil}" cy="{sol - 168}" r="210"/></g><circle cx="{soleil}" cy="{sol - 168}" r="150" fill="#ff9d3c"/>
    <g class="village" transform="translate({-430 if tel else 0} {sol - 372 * .8:.1f}) scale(.8)">{V}</g>
    <rect y="{sol}" width="1280" height="90" fill="{ENCRE}"/><rect y="{sol}" width="1280" height="7" fill="#fff3d6"/>
    <path d="M-10 {sol + 50}H1300" stroke="{CORAIL}" stroke-width="7" stroke-linecap="round" stroke-dasharray="30 21"/>
    <path d="{demande}" fill="{ENCRE}"/><g class="titre"><path transform="translate({"22 208" if tel else "54 196"})" d="{titre}" fill="{ENCRE}"/></g>
    {qs}{conf}
    <g class="velo"><rect x="-180" y="{sol + 42}" width="1700" height="16" fill="{ENCRE}"/><g transform="translate(0 {sol + 9}) scale(1.08)"><g class="trait" stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M-190-150h-70M-176-104h-110M-196-58h-60"/></g><g class="assiette">{triporteur()}</g></g></g>
    </g></svg>'''
    sortie = ICI.parent / f'images/j-arrive{"-tel" if tel else ""}.svg'; sortie.write_text(svg, 'utf-8'); print(sortie.name, len(svg.encode()) // 1024, 'Ko')


if __name__ == '__main__':
    fabriquer(); fabriquer(tel=True)
