#!/usr/bin/env python3
"""Construit le site à partir de contenu.py et gabarits.py.

  python3 refonte/construire.py               -> dist/ (préproduction : /a/, /b/, /c/)
  python3 refonte/construire.py --production b -> design B à la racine du dépôt (OVH)

Les métadonnées (titre, description, canonique, Open Graph, JSON-LD) et le
texte des pages légales sont dans donnees/pages.json, extraits le 22/12/2026
des anciennes pages (fonctions source, tete et legal, gardées pour mémoire)."""
import hashlib
import html
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
DIST = os.path.join(RACINE, 'dist')
sys.path.insert(0, ICI)
import contenu as C  # noqa: E402
import gabarits as G  # noqa: E402

POLICES = {
    'a': [('Fraunces', 'fraunces-latin-600-normal', 600), ('Fraunces', 'fraunces-latin-700-normal', 700),
          ('Source Sans 3', 'source-sans-3-latin-400-normal', 400), ('Source Sans 3', 'source-sans-3-latin-600-normal', 600),
          ('Source Sans 3', 'source-sans-3-latin-700-normal', 700)],
    'b': [('Manrope', 'manrope-latin-400-normal', 400), ('Manrope', 'manrope-latin-600-normal', 600),
          ('Manrope', 'manrope-latin-800-normal', 800)],
    'c': [('Oswald', 'oswald-latin-500-normal', 500), ('Oswald', 'oswald-latin-700-normal', 700),
          ('IBM Plex Sans', 'ibm-plex-sans-latin-400-normal', 400), ('IBM Plex Sans', 'ibm-plex-sans-latin-600-normal', 600)],
}

META = re.compile(r'<(?:title>[\s\S]*?</title>|meta\s+(?:name|property)="(?:description|robots|og:[^"]+|twitter:[^"]+|article:[^"]+|google-site-verification)"[^>]*>|link\s+rel="canonical"[^>]*>|script\s+type="application/ld\+json"[^>]*>[\s\S]*?</script>)')


def source(cle):
    with open(os.path.join(RACINE, C.CHEMINS[cle].strip('/'), 'index.html') if cle != 'accueil'
              else os.path.join(RACINE, 'index.html'), encoding='utf-8') as f:
        return f.read()


def tete(cle, s):
    blocs = META.findall(s)
    # le texte alternatif d'image hérité n'a pas de sens : on reprend celui du bandeau
    hero = next((x for x in C.PAGES[cle]['sections'] if x['type'] == 'hero'), None)
    out = []
    for b in blocs:
        if 'og:image:alt' in b and hero:
            b = f'<meta property="og:image:alt" content="{html.escape(hero["alt"])}" />'
        out.append(b)
    return '\n'.join(out)


LEGAL_BLOC = re.compile(r'<(h[1-4]|p|li)\b[^>]*>((?:(?!<(?:p|h[1-6]|li|div|ul)\b)[\s\S])*?)</\1>')


def legal(s):
    a = s.index('id="main-content"')
    b = s.index('<footer class="et-l et-l--footer">')
    m = re.sub(r'<(script|style)[\s\S]*?</\1>', '', s[a:b])
    blocs = []
    for t, h in LEGAL_BLOC.findall(m):
        h = re.sub(r'<(?!/?(?:a|strong|em|b|i|br)\b)[^>]+>', '', h).strip()
        h = re.sub(r'\s(?:class|style|id|data-[\w-]+)="[^"]*"', '', h)
        if h:
            blocs.append(('h2' if t in ('h1', 'h2') else 'h3' if t in ('h3', 'h4') else t, h))
    if blocs and blocs[0][0] == 'h2':  # premier titre = titre de la page
        blocs[0] = ('h1', blocs[0][1])
    return blocs


def selecteur(cle_design, chemin):
    liens = ''.join(
        f'<a href="/{D.cle}{chemin}"' + (' aria-current="true"' if D.cle == cle_design else '') + f'>{D.cle.upper()} · {D.nom}</a>'
        for D in G.DESIGNS)
    return ('<nav id="jugla-versions" aria-label="Versions de la préproduction"><span>Préproduction</span>' + liens + '</nav>'
            '<style>#jugla-versions{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);z-index:9999;display:flex;gap:4px;align-items:center;'
            'background:#111;color:#fff;font:600 13px/1 system-ui,sans-serif;padding:6px;border-radius:999px;box-shadow:0 6px 20px rgba(0,0,0,.35)}'
            '#jugla-versions span{padding:0 8px;opacity:.7}#jugla-versions a{color:#fff;text-decoration:none;padding:8px 12px;border-radius:999px;white-space:nowrap}'
            '#jugla-versions a[aria-current]{background:#fff;color:#111}@media(max-width:520px){#jugla-versions span{display:none}#jugla-versions a{padding:8px 9px;font-size:12px}}</style>')


def copier(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)


def assets(D, base_dir):
    """Polices, feuille de style et script du formulaire d'un design. Renvoie
    une empreinte courte du contenu (paramètre de version contre le cache)."""
    faces = ''.join(
        f'@font-face{{font-family:"{fam}";src:url(polices/{fic}.woff2) format("woff2");font-weight:{w};font-style:normal;font-display:swap}}\n'
        for fam, fic, w in POLICES[D.cle])
    for fam, fic, w in POLICES[D.cle]:
        copier(os.path.join(ICI, 'polices', fic + '.woff2'), os.path.join(base_dir, 'assets/polices', fic + '.woff2'))
    commun = open(os.path.join(ICI, 'commun.css'), encoding='utf-8').read()
    css = faces + commun + open(os.path.join(ICI, D.cle + '.css'), encoding='utf-8').read()
    js = open(os.path.join(ICI, 'formulaire.js'), encoding='utf-8').read()
    os.makedirs(os.path.join(base_dir, 'assets'), exist_ok=True)
    with open(os.path.join(base_dir, 'assets/style.css'), 'w', encoding='utf-8') as f:
        f.write(css)
    with open(os.path.join(base_dir, 'assets/formulaire.js'), 'w', encoding='utf-8') as f:
        f.write(js)
    return hashlib.sha256((css + js).encode()).hexdigest()[:8]


def ecrire_pages(d, base_dir, donnees, avec_selecteur):
    for cle in C.PAGES:
        page = d.page(cle, donnees['tetes'][cle], donnees['legaux'].get(cle))
        if avec_selecteur:
            page = page.replace('</body>', selecteur(d.cle, C.CHEMINS[cle]) + '\n</body>')
        dossier = os.path.join(base_dir, C.CHEMINS[cle].strip('/'))
        os.makedirs(dossier, exist_ok=True)
        with open(os.path.join(dossier, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(page)


def production(cle_design):
    """Écrit le design choisi à la racine du dépôt (site servi par OVH)."""
    donnees = json.load(open(os.path.join(ICI, 'donnees/pages.json'), encoding='utf-8'))
    D = next(x for x in G.DESIGNS if x.cle == cle_design)
    version = assets(D, RACINE)
    ecrire_pages(D('', version), RACINE, donnees, False)
    print(f'production : design {D.cle.upper()} « {D.nom} » écrit à la racine (version {version})')


def main():
    donnees = json.load(open(os.path.join(ICI, 'donnees/pages.json'), encoding='utf-8'))
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(RACINE, 'images'), os.path.join(DIST, 'images'),
                    ignore=shutil.ignore_patterns('*.md'))
    for f in ('logo-Jugla-Combustibles-.webp', 'logo-Jugla-Combustibles-.png', 'favicon.png'):
        copier(os.path.join(RACINE, 'wp-content/uploads/2025/01', f), os.path.join(DIST, 'wp-content/uploads/2025/01', f))
    for D in G.DESIGNS:
        base = os.path.join(DIST, D.cle)
        version = assets(D, base)
        ecrire_pages(D('/' + D.cle, version), base, donnees, True)
    cartes = ''.join(f'<li><a href="/{D.cle}/"><strong>{D.cle.upper()} · {D.nom}</strong></a></li>' for D in G.DESIGNS)
    with open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8') as f:
        f.write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                '<meta name="robots" content="noindex,nofollow"><title>Jugla Combustibles · préproduction</title>'
                '<style>body{font:18px/1.5 system-ui,sans-serif;max-width:640px;margin:10vh auto;padding:0 20px}a{display:block;padding:18px 22px;margin:10px 0;border:2px solid #111;border-radius:10px;color:#111;text-decoration:none}a:hover{background:#111;color:#fff}ul{list-style:none;padding:0}</style>'
                f'</head><body><h1>Jugla Combustibles : trois propositions de design</h1><p>Mêmes contenus, trois mises en page.</p><ul>{cartes}</ul></body></html>')
    print('dist/ construit :', ', '.join(f'/{D.cle}/' for D in G.DESIGNS))


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--production':
        production(sys.argv[2])
    else:
        main()
