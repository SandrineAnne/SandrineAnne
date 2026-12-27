#!/usr/bin/env python3
"""Les cartes du profil, à partir de cartes.json : une phrase entendue en mairie, l'outil qui répond, et ce qu'il connaît déjà.
Ajouter un outil : une ligne dans cartes.json, une image de son écran, puis : python3 cartes.py ../../SandrineAnne.github.io
Il faut Playwright et Pillow. Chrome : variable CHROME, sinon celui de Playwright."""
import asyncio, html, io, json, os, pathlib, re, sys
from PIL import Image
from playwright.async_api import async_playwright

ICI = pathlib.Path(__file__).resolve().parent; SORTIE = ICI.parent / 'images'
PAGE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ICI.parent.parent / 'SandrineAnne.github.io').resolve()
sys.path.insert(0, str(PAGE / 'outils'))
from dessins import objet, village
from banniere import triporteur
E = lambda t: html.escape(t).replace(' ?', '\u00a0?').replace(' !', '\u00a0!').replace(' :', '\u00a0:').replace('« ', '«\u00a0').replace(' »', '\u00a0»')
E = (lambda f: lambda t: re.sub(r'(?<=\d) (?=\d{3})', '\u202f', f(t)))(E)
css = (PAGE / 'outils/page.css').read_text('utf-8'); DESSINS = css[css.index('/* Le village */'):css.index('@media (max-width:900px)')]
BOBINE = ('<svg class="objet" viewBox="0 -16 312 240"><ellipse cx="150" cy="218" rx="130" ry="8" fill="#000" opacity=".18"/><path d="M96 40h108v140H96z" fill="#ffd95a"/><path d="M96 62h108M96 84h108M96 106h108M96 128h108M96 150h108" stroke="#e0a52e" stroke-width="7"/>'
          '<rect x="78" y="18" width="144" height="26" rx="9" fill="#fff3d6"/><rect x="78" y="176" width="144" height="26" rx="9" fill="#fff3d6"/><path d="M204 150c60-10 74 40 30 52s-60-30-10-46" fill="none" stroke="#ffd95a" stroke-width="7" stroke-linecap="round"/><path d="M226 156 284 20" stroke="#1b1e55" stroke-width="9" stroke-linecap="round"/><path d="M276 40l5-13" stroke="#e8503a" stroke-width="3.500" stroke-linecap="round"/></svg>')
BASE = f'''@font-face{{font-family:Bricolage;src:url("{(ICI / 'polices/bricolage-800.woff2').as_uri()}")}}@font-face{{font-family:Figtree;src:url("{(ICI / 'polices/figtree.woff2').as_uri()}");font-weight:300 900}}
*{{margin:0;box-sizing:border-box}}body{{background:transparent;font-family:Figtree}}{DESSINS}'''


def ecran(f):
    q = ICI.parent / 'images' / f
    return (q if not (PAGE / 'images' / f).exists() else PAGE / 'images' / f).as_uri()


def carte(o, i):
    if o['objet'] == 'triporteur': return prochain(o)
    long = len(o['phrase']) > 31
    dessin = BOBINE if o['objet'] == 'bobine' else objet(o['objet'])
    return f'''<style>{BASE}
#v{{position:relative;width:412px;height:330px;border-radius:20px;overflow:hidden;background:{o["fond"]};color:{o["encre"]}}}
h1{{position:absolute;left:20px;right:14px;top:16px;font:800 27px/1.08 Bricolage;letter-spacing:-.01em;text-wrap:balance}}
.ecran{{position:absolute;left:138px;top:{92 if long else 74}px;width:300px;transform:rotate({(-3.500, 3, -2.500, 2.500)[i % 4]}deg);border:6px solid #1b1e55;border-radius:12px;overflow:hidden;background:#1b1e55;box-shadow:0 14px 26px -8px rgb(10 12 40/.5)}}.ecran img{{display:block;width:100%;height:{172 if long else 190}px;object-fit:cover;object-position:{o.get("cadre", "0 0")};border-radius:6px}}
.objet{{position:absolute;left:6px;top:{124 if long else 106}px;width:168px;height:auto;filter:drop-shadow(0 8px 8px rgb(10 12 40/.28))}}
.bas{{position:absolute;left:0;right:0;bottom:0;padding:11px 20px 13px;background:{o["bande"]};color:{o["surbande"]}}}.bas b{{display:block;font-size:18.500px;line-height:1.2;font-weight:800}}.bas span{{font-size:14px;line-height:1.3;font-weight:550}}
</style><div id="v"><h1>{E(o["phrase"])}</h1><div class="ecran"><img src="{ecran(o["image"])}"></div>{dessin}<div class="bas"><b>{E(o["nom"])}</b><span>{E(o["sait"])}</span></div></div>'''


def prochain(o):
    """La dernière carte : la place du prochain outil."""
    return f'''<style>{BASE}
#v{{position:relative;width:412px;height:330px;border-radius:20px;overflow:hidden;background:{o["fond"]};color:{o["encre"]}}} h1{{position:absolute;left:20px;top:16px;font:800 40px/1.08 Bricolage;letter-spacing:-.01em}}
svg{{position:absolute;inset:0}} .bas{{position:absolute;left:0;right:0;bottom:0;padding:11px 20px 13px;background:{o["bande"]};color:{o["surbande"]}}}.bas b{{display:block;font-size:18.500px;line-height:1.2;font-weight:800}}.bas span{{font-size:14px;line-height:1.3;font-weight:550}}
</style><div id="v"><svg width="412" height="330" viewBox="0 0 412 330"><circle cx="318" cy="150" r="86" fill="#ffd95a"/><path d="M0 214c90-36 190-20 412-34v90H0z" fill="#93c6a6"/><path d="M-10 257H64" stroke="#e8503a" stroke-width="6" stroke-linecap="round" stroke-dasharray="20 14"/><g transform="translate(214 257) scale(.93)">{triporteur()}</g></svg><h1>{E(o["phrase"])}</h1><div class="bas"><b>{E(o["nom"])}</b><span>{E(o["sait"])}</span></div></div>'''


# L'affiche de l'IA choisie. Le drapeau est dessiné : une image, pas un emoji.
VEDETTE = '<div class="v"><i></i><span><small>★ Guest star</small><b>Mistral Vibe</b><em>l’IA française</em></span></div>'
CSS_VEDETTE = '.v{display:inline-flex;align-items:center;gap:14px;background:#fff;color:#1b1e55;border-radius:12px;transform:rotate(-1.5deg);box-shadow:0 10px 20px -10px rgb(0 0 0/.55);line-height:1.15}.v i{flex:none;border-radius:5px;background:linear-gradient(90deg,#000091 33.33%,#fff 33.33% 66.66%,#e1000f 66.66%);box-shadow:0 0 0 1px rgb(27 30 85/.25)}.v small{display:block;font-weight:800;color:#b8371f}.v b{display:block;font-family:Bricolage;font-weight:800;letter-spacing:-.01em;white-space:nowrap}.v em{display:block;font-style:normal;font-weight:600}'


def assistant():
    """L'assistant de mairie à part : il ne fait pas une chose, il répond à toutes."""
    Q = [('La convocation du conseil, je l’envoie quand ?', 30, 44, -2), ('Un arrêté pour le marché de Noël ?', 74, 114, 1.5), ('Un chien aboie toute la nuit…', 22, 184, -1), ('Un article pour le bulletin ?', 96, 252, 1.5), ('Des panneaux solaires près de l’église ?', 26, 320, -1.5), ('On manque de place au cimetière.', 82, 390, 1)]
    return f'''<style>{BASE}
{CSS_VEDETTE}.v{{margin-top:18px;padding:9px 20px 10px 11px}}.v i{{width:72px;height:48px}}.v small{{font-size:13.500px}}.v b{{font-size:25px}}.v em{{font-size:14.500px}}
#v{{position:relative;width:846px;height:560px;border-radius:26px;overflow:hidden;background:#1d7a63;color:#fff}}
.q{{position:absolute;background:#fff;color:#1b1e55;font-weight:650;font-size:17.500px;line-height:1.25;padding:10px 16px 11px;border-radius:16px 16px 16px 3px;box-shadow:0 8px 16px -8px rgb(0 0 0/.45);white-space:nowrap}}
.d{{position:absolute;left:440px;top:32px;width:376px}} h1{{font:800 38px/1.04 Bricolage;letter-spacing:-.015em;text-wrap:balance}} .d p{{margin-top:12px;font-size:17px;line-height:1.38;font-weight:500}}
.r{{margin-top:17px;background:#ffd95a;color:#1b1e55;padding:13px 17px 14px;border-radius:16px 16px 3px 16px;font-size:17.500px;line-height:1.32;font-weight:650}} .r small{{display:block;margin-top:5px;font-size:13.500px;font-weight:600;opacity:.82}}
.village{{position:absolute;left:0;bottom:0;width:846px;height:98px}} .village .sol,.village .trottoir{{fill:#ffd95a}} .loin{{display:none}} .c1{{fill:#2d8d74!important}}.c2{{fill:#3a9c82!important}}
</style><div id="v">{village("jour")}{"".join(f'<div class="q" style="left:{x}px;top:{y - 12}px;transform:rotate({a}deg)">{E(t)}</div>' for t, x, y, a in Q)}
<div class="d"><h1>Toutes ces questions, un seul assistant.</h1><p>L’assistant de mairie, pour les secrétaires générales et les DGS. Une IA qui connaît déjà la commune, donne le texte de loi et prépare le document. On relit, on signe.</p>{VEDETTE}
<div class="r">{E("« Au plus tard le dimanche 10. En pratique, envoyez-la le vendredi 8. »")}<small>{E("Conseil le jeudi 14 : trois jours francs, article L. 2121-11 du CGCT")}</small></div></div></div>'''


def assistant_tel():
    """La même carte pour un téléphone : moins de questions, tout en plus gros. GitHub la réduit d'un quart."""
    Q = [('La convocation, je l’envoie quand ?', 0, -1.5), ('Un arrêté pour le marché de Noël ?', 14, 1), ('Un chien aboie toute la nuit…', 0, -1), ('Plus de place au cimetière.', 44, 1.5)]
    return f'''<style>{BASE}
{CSS_VEDETTE}.v{{margin-top:22px;padding:11px 22px 12px 13px}}.v i{{width:87px;height:58px}}.v small{{font-size:18px}}.v b{{font-size:31px}}.v em{{font-size:19px}}
#v{{position:relative;width:412px;border-radius:20px;overflow:hidden;background:#1d7a63;color:#fff;padding:26px 20px 104px}}
h1{{font:800 38px/1.05 Bricolage;letter-spacing:-.015em}} .qs{{margin-top:20px}}
.q{{width:max-content;max-width:100%;background:#fff;color:#1b1e55;font-weight:650;font-size:20px;line-height:1.25;padding:10px 15px 12px;border-radius:16px 16px 16px 3px;box-shadow:0 8px 16px -8px rgb(0 0 0/.45);margin-top:9px;white-space:nowrap}}
p{{margin-top:22px;font-size:20.500px;line-height:1.36;font-weight:500}} .r{{margin-top:20px;background:#ffd95a;color:#1b1e55;padding:15px 17px 16px;border-radius:16px 16px 3px 16px;font-size:21px;line-height:1.3;font-weight:700;text-wrap:balance}} .r small{{display:block;margin-top:7px;font-size:18px;font-weight:600}}
.village{{position:absolute;left:-190px;bottom:0;width:760px;height:88px}} .village .sol,.village .trottoir{{fill:#ffd95a}} .loin{{display:none}} .c1{{fill:#2d8d74!important}}.c2{{fill:#3a9c82!important}}
</style><div id="v">{village("jour")}<h1>Toutes ces questions, un seul assistant.</h1><div class="qs">{"".join(f'<div class="q" style="margin-left:{x}px;transform:rotate({a}deg)">{E(t)}</div>' for t, x, a in Q)}</div>
<p>Pour les secrétaires générales et les DGS. Une IA qui connaît déjà la commune, donne le texte de loi et prépare le document. On relit, on signe.</p>{VEDETTE}
<div class="r">{E("« Au plus tard le dimanche 10. En pratique, envoyez-la le vendredi\u00a08. »").replace("envoyez-la", "<span style=white-space:nowrap>envoyez-la</span>")}<small>{E("Conseil le jeudi 14 : trois jours francs, article L. 2121-11 du CGCT")}</small></div></div>'''


async def main():
    O = json.loads((ICI / 'cartes.json').read_text('utf-8'))
    pages = [(f'carte-{o["id"]}', carte(o, i), 2.4) for i, o in enumerate(O)] + [('carte-assistant', assistant(), 2), ('carte-assistant-tel', assistant_tel(), 2.4)]
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}))
        for nom, h, e in pages:
            c = await b.new_context(viewport={'width': 900, 'height': 1000}, device_scale_factor=e); g = await c.new_page(); f = ICI / f'.{nom}.html'; f.write_text('<!doctype html><meta charset=utf-8>' + h, 'utf-8')
            await g.goto(f.as_uri()); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(120); im = await g.locator('#v').screenshot(omit_background=True); f.unlink(); await c.close()
            Image.open(io.BytesIO(im)).save(SORTIE / f'{nom}.webp', quality=86, method=6); print(nom, (SORTIE / f'{nom}.webp').stat().st_size // 1024, 'Ko')
        await b.close()

asyncio.run(main())
