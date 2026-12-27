'''Le dessin « L'IA, c'est l'échafaudage » : images/echafaudage.webp, et echafaudage-tel.webp pour les petits écrans. python3 echafaudage.py (variable CHROME si besoin).'''
import asyncio, os, pathlib
from PIL import Image
from playwright.async_api import async_playwright
T={
 'claire':dict(bg='#c3e1fa',sol='#1b1e55',titre='#1b1e55',accent='#1b1e55',txt='#14305c',mur='#fffdf6',ombre='#eae3d0',pierre='#d6cbb0',toit='#3a4c73',toit2='#2d3c5e',vitre='#5f7f9b',porte='#0b6277',plan='#0b6277',orange='#e8503a',planche='#ff9d3c',bulle='#ffffff',peau='#c98d68',lum='#ffcf6b',cheveu='#3b2a24',blanc='#ffffff'),
}
ICI=pathlib.Path(__file__).resolve().parent
W,G=1680,470   # largeur, ligne de sol
def mairie(x,c,mode):
    """x = centre. mode: plan | chantier | finie"""
    s=[];g=G
    def r(a,b,w,h,f,ex=''): s.append(f'<rect x="{x+a}" y="{g+b}" width="{w}" height="{h}" fill="{f}" {ex}/>')
    def p(pts,f,ex=''): s.append('<polygon points="'+' '.join(f'{x+a},{g+b}' for a,b in pts)+f'" fill="{f}" {ex}/>')
    cols=[-140,-84,84,140]
    if mode=='plan':
        d=f'stroke="{c["plan"]}" stroke-width="4" stroke-dasharray="13 9" stroke-linecap="round" stroke-linejoin="round"'
        d2=f'stroke="{c["plan"]}" stroke-width="3" stroke-dasharray="8 7" stroke-linecap="round" opacity=".7"'
        r(-180,-200,360,200,'none',d); p([(-192,-200),(-150,-262),(150,-262),(192,-200)],'none',d)
        p([(-58,-200),(0,-262),(58,-200)],'none',d2)
        r(-22,-330,44,68,'none',d); p([(-28,-330),(0,-362),(28,-330)],'none',d)
        for k in cols:
            r(k-17,-176,34,54,'none',d2); r(k-17,-86,34,58,'none',d2)
        r(-26,-84,52,84,'none',d); r(-17,-176,34,54,'none',d2)
        return ''.join(s)
    fini=mode=='finie'
    v=c['lum'] if fini else c['vitre']
    haut=-200 if fini else -112
    r(-180,haut,360,-haut,c['mur']); r(100,haut,80,-haut,c['ombre'],'opacity=".55"')
    r(-186,-12,372,12,c['pierre'])
    r(-184,-112,368,9,c['pierre'])
    for k in cols:
        r(k-20,-90,40,62,c['pierre']); r(k-15,-85,30,52,v); r(k-1.5,-85,3,52,c['pierre'])
    r(-34,-92,68,92,c['pierre']); r(-26,-84,52,84,c['porte']); r(-1.5,-84,3,84,'#ffffff','opacity=".35"')
    s.append(f'<circle cx="{x+9}" cy="{g-40}" r="3.4" fill="{c["lum"]}"/>')
    if fini:
        p([(-196,-200),(-150,-264),(150,-264),(196,-200)],c['toit']); p([(100,-264),(150,-264),(196,-200),(120,-200)],c['toit2'],'opacity=".6"')
        r(-190,-206,380,10,c['pierre'])
        p([(-66,-200),(0,-268),(66,-200)],c['mur'],f'stroke="{c["pierre"]}" stroke-width="7" stroke-linejoin="round"')
        r(-24,-324,48,62,c['mur']); r(8,-324,16,62,c['ombre'],'opacity=".7"'); p([(-32,-322),(0,-362),(32,-322)],c['toit'])
        s.append(f'<circle cx="{x}" cy="{g-222}" r="17" fill="#fff" stroke="{c["porte"]}" stroke-width="4"/><path d="M{x} {g-222} V{g-233} M{x} {g-222} H{x+8}" stroke="#101336" stroke-width="3" stroke-linecap="round"/>')
        s.append(f'<path d="M{x-9} {g-292} a9 9 0 0 1 18 0 v16 h-18z" fill="{c["vitre"]}"/>')
        for k in cols+[0]:
            r(k-20,-180,40,58,c['pierre']); r(k-15,-175,30,48,v); r(k-1.5,-175,3,48,c['pierre'])
        s.append(f'<text x="{x}" y="{g-97}" text-anchor="middle" font-family="Figtree" font-weight="700" font-size="17" letter-spacing="4" fill="#101336">MAIRIE</text>'.replace(f'y="{g-97}"',f'y="{g-105}"') if False else '')
        s.append(f'<rect x="{x-1.5}" y="{g-414}" width="3.5" height="54" fill="{c["txt"]}"/>')
        for i,f in enumerate(('#2440a0','#ffffff','#e0313c')): s.append(f'<rect x="{x+2+i*17}" y="{g-413}" width="17" height="33" fill="{f}"/>')
    else:
        # etage en train de monter
        st=f'stroke="{c["plan"]}" stroke-width="3.5" stroke-dasharray="11 8" stroke-linecap="round" stroke-linejoin="round" opacity=".75"'
        p([(-180,-112),(-180,-190),(-120,-190),(-120,-172),(-60,-172),(-60,-150),(20,-150),(20,-132),(90,-132),(90,-112)],c['mur'])
        p([(-180,-112),(-180,-200),(180,-200),(180,-112)],'none',st); p([(-192,-200),(-150,-262),(150,-262),(192,-200)],'none',st)
        r(-22,-330,44,68,'none',st); p([(-28,-330),(0,-362),(28,-330)],'none',st)
        r(-160,-180,40,58,c['pierre']); r(-155,-175,30,48,c['bg']); 
        # echafaudage
        o=c['orange']
        for k in (-214,-108,0,108,214): r(k-4,-300,8,300,o)
        for y in (-100,-200,-292): r(-226,y,452,11,c['planche']); r(-226,y+9,452,3,o)
        for y in (-128,-228): r(-222,y,444,4.5,o,'opacity=".85"')
        for a,b in ((-214,-108),(108,214)):
            s.append(f'<path d="M{x+a} {g} L{x+b} {g-94} M{x+b} {g} L{x+a} {g-94} M{x+a} {g-194} L{x+b} {g-289}" stroke="{o}" stroke-width="4" opacity=".7"/>')
        # echelle
        s.append(f'<path d="M{x+128} {g-100} L{x+152} {g-200} M{x+150} {g-100} L{x+174} {g-200}" stroke="{c["titre"]}" stroke-width="4" stroke-linecap="round"/>')
        for i in range(1,6): s.append(f'<path d="M{x+128+4*i} {g-100-16.6*i} h22" stroke="{c["titre"]}" stroke-width="3.5"/>')
        # bache IA
        s.append(f'<g transform="translate({x-8},{g-284})"><path d="M-84 0 H84 V72 Q0 80 -84 72Z" fill="{o}"/><text x="0" y="55" text-anchor="middle" font-family="Bricolage" font-size="58" fill="#fff">IA</text></g>')
    return ''.join(s)
def agent(x,c,sac='#0b6277',bras='bas'):
    g=G
    b=f'<path d="M{x+15} {g-66} q18 -8 24 -34" stroke="{sac}" stroke-width="11" stroke-linecap="round" fill="none"/><circle cx="{x+40}" cy="{g-104}" r="6.5" fill="{c["peau"]}"/>' if bras=='haut' else f'<path d="M{x+15} {g-68} q10 16 6 34" stroke="{sac}" stroke-width="11" stroke-linecap="round" fill="none"/>'
    return f'''<g><path d="M{x-9} {g} V{g-36} M{x+9} {g} V{g-36}" stroke="#2b2f55" stroke-width="12" stroke-linecap="butt"/>
    <path d="M{x-21} {g-32} V{g-62} q0 -18 21 -18 t21 18 V{g-32}z" fill="{sac}"/>{b}
    <path d="M{x-15} {g-68} q-10 16 -6 34" stroke="{sac}" stroke-width="11" stroke-linecap="round" fill="none"/>
    <circle cx="{x}" cy="{g-98}" r="16" fill="{c["peau"]}"/><path d="M{x-17} {g-96} q-3 -24 17 -24 q20 0 17 22 q-10 -2 -15 -11 q-6 10 -19 13z" fill="{c["cheveu"]}"/></g>'''
def page(n,tel=False):
    c=T[n]; X=(330,850,1380); s=[]
    s.append(f'<rect x="0" y="{G}" width="{W}" height="5" fill="{c["sol"]}"/>')
    s.append(mairie(X[0]+40,c,'plan')); s.append(agent(92,c,'#0b6277','haut'))
    s.append(f'<path d="M44 258 h112 a16 16 0 0 1 16 16 v40 a16 16 0 0 1 -16 16 h-46 l-14 18 l-8 -18 h-44 a16 16 0 0 1 -16 -16 v-40 a16 16 0 0 1 16 -16z" fill="{c["bulle"]}" stroke="{c["plan"]}" stroke-width="3"/><text x="100" y="303" text-anchor="middle" font-family="Figtree" font-weight="600" font-size="23" fill="#101336">Il manque…</text>')
    s.append(mairie(X[1],c,'chantier'))
    s.append(mairie(X[2],c,'finie')); 
    # echafaudage range
    q=1604
    for i in range(3): s.append(f'<rect x="{q-14}" y="{G-10-i*11}" width="78" height="8" rx="3" fill="{c["orange"] if i%2==0 else c["planche"]}"/>')
    s.append(f'<rect x="{q+21}" y="{G-78}" width="7" height="46" fill="{c["orange"]}"/><rect x="{q-7}" y="{G-112}" width="64" height="44" rx="6" fill="{c["orange"]}"/><text x="{q+25}" y="{G-80}" text-anchor="middle" font-family="Bricolage" font-size="30" fill="#fff">IA</text>')
    s.append(agent(1156,c,'#0b6277'))
    bx,by=1156,G-68
    s.append(f'<rect x="{bx-25}" y="{by}" width="50" height="38" rx="5" fill="{c["lum"]}" stroke="#101336" stroke-width="2.5"/><path d="M{bx-6} {by+18} v-5 a6 6 0 0 1 12 0 v5" fill="none" stroke="#101336" stroke-width="3"/><rect x="{bx-10}" y="{by+17}" width="20" height="14" rx="3" fill="#101336"/><circle cx="{bx-25}" cy="{by+22}" r="6.5" fill="{c["peau"]}"/><circle cx="{bx+25}" cy="{by+22}" r="6.5" fill="{c["peau"]}"/>')
    for a in (592,1100): s.append(f'<path d="M{a-16} {G-116} h30 m-12 -12 l12 12 l-12 12" stroke="{c["accent"]}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    blocs=[('Le besoin','Un agent connaît son métier : il dit ce qui manque.'),
           ('L’échafaudage','L’IA aide à construire, avec des données publiques ou inventées.'),
           ('La maison commune','On démonte. Les données de la commune y entrent, à l’abri.')]
    if tel:   # le même dessin, une étape par ligne, le texte à côté
        vues=((2,98,572,384),(612,98,470,384),(1118,46,556,436))
        lignes=''.join(f'<div class="l"><svg viewBox="{x} {y} {w} {hh}" xmlns="http://www.w3.org/2000/svg">{"".join(s)}</svg><div><b>{i+1}. {t}</b><p>{d}</p></div></div>' for i,((x,y,w,hh),(t,d)) in enumerate(zip(vues,blocs)))
        return f'''<!doctype html><meta charset=utf8><style>
@font-face{{font-family:"Bricolage";src:url(polices/bricolage-800.woff2)}}@font-face{{font-family:Figtree;src:url(polices/figtree.woff2);font-weight:300 900}}
*{{margin:0;box-sizing:border-box}}body{{background:transparent;width:412px}} #v{{width:412px;background:{c["bg"]};border-radius:20px;overflow:hidden;padding:20px 14px 22px 12px}}
.l{{display:grid;grid-template-columns:168px 1fr;gap:14px;align-items:center;font-family:Figtree;color:{c["txt"]}}} .l+.l{{margin-top:22px}} .l svg{{display:block;width:100%}}
b{{display:block;font-family:Bricolage;font-weight:400;font-size:23px;line-height:1.12;letter-spacing:-.01em;color:{c["accent"]}}} p{{margin-top:5px;font-size:19px;line-height:1.28;font-weight:500;text-wrap:pretty}}</style><div id=v>{lignes}</div>'''
    h=''.join(f'<div class="b" style="left:{x}px"><b>{i+1}. {t}</b><p>{d}</p></div>' for i,(x,(t,d)) in enumerate(zip((72,622,1156),blocs)))
    return f'''<!doctype html><meta charset=utf8><style>
@font-face{{font-family:"Bricolage";src:url(polices/bricolage-800.woff2)}}@font-face{{font-family:Figtree;src:url(polices/figtree.woff2);font-weight:300 900}}
*{{margin:0;box-sizing:border-box}}body{{background:transparent;width:{W}px}}
#v{{position:relative;width:{W}px;height:660px;background:{c["bg"]};border-radius:34px;overflow:hidden}}
svg{{position:absolute;inset:0}} .b{{position:absolute;top:506px;width:464px;font-family:Figtree;color:{c["txt"]}}}
.b b{{display:block;font-family:"Bricolage";font-weight:400;font-size:39px;letter-spacing:-.01em;line-height:1.15;white-space:nowrap;color:{c["accent"]};margin-bottom:8px}}
.b:nth-of-type(3) b{{}} .b p{{font-size:30px;line-height:1.3;font-weight:500}}</style>
<div id=v><svg width="{W}" height="700" viewBox="0 0 {W} 700" xmlns="http://www.w3.org/2000/svg">{''.join(s)}</svg>{h}</div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':os.environ['CHROME']} if os.environ.get('CHROME') else {}))
        for tel,nom in ((False,'echafaudage'),(True,'echafaudage-tel')):
            pg=await b.new_page(viewport=dict(width=W,height=720),device_scale_factor=2.4 if tel else 1)
            f=ICI/'.echafaudage.html'; f.write_text(page('claire',tel),'utf-8'); await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready')
            await pg.locator('#v').screenshot(path=ICI/'.e.png',omit_background=True); await pg.close(); f.unlink()
            Image.open(ICI/'.e.png').save(ICI.parent/f'images/{nom}.webp',quality=90,method=6); (ICI/'.e.png').unlink()
        await b.close()
asyncio.run(main())
