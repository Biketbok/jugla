"""Construit la préproduction : le site v2 à la racine de dist/, et trois
variantes graphiques (a, b, c) dans dist/a, dist/b, dist/c.
Chaque variante : couleurs remplacées dans le HTML et le CSS, polices
auto-hébergées, feuille de style propre, sélecteur de version flottant.
Lancé par Vercel (buildCommand). Ne touche pas aux fichiers du dépôt."""
import os, re, shutil, json

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SORTIE = os.path.join(RACINE, 'dist')
EXCLUS = {'.git', '.github', 'dist', 'variantes', 'node_modules', '.vercel'}

VARIANTES = {
    'a': {
        'nom': 'Braise',
        'couleurs': {'#0db864': '#c8501c', '#0ab964': '#c8501c', '#fcaf17': '#e0a458',
                     '#210b00': '#1c1714', '#000000': '#1c1714', '#2ea3f2': '#c8501c',
                     'rgba(33,25,21,': 'rgba(28,23,20,'},
        'titres': "'Fraunces', Georgia, serif",
        'texte': "'Source Sans 3', Helvetica, Arial, sans-serif",
    },
    'b': {
        'nom': 'Estuaire',
        'couleurs': {'#0db864': '#1f6f99', '#0ab964': '#1f6f99', '#fcaf17': '#e8d9bd',
                     '#210b00': '#0f2a44', '#000000': '#0f2a44', '#2ea3f2': '#1f6f99',
                     'rgba(33,25,21,': 'rgba(15,42,68,'},
        'titres': "'Manrope', Helvetica, Arial, sans-serif",
        'texte': "'Manrope', Helvetica, Arial, sans-serif",
    },
    'c': {
        'nom': 'Atelier',
        'couleurs': {'#0db864': '#b3261e', '#0ab964': '#b3261e', '#fcaf17': '#d9c9a3',
                     '#210b00': '#151515', '#000000': '#151515', '#2ea3f2': '#b3261e',
                     'rgba(33,25,21,': 'rgba(21,21,21,'},
        'titres': "'Oswald', 'Arial Narrow', sans-serif",
        'texte': "'IBM Plex Sans', Helvetica, Arial, sans-serif",
    },
}

PAGES = ['/', '/bois-chauffage-qualite-vente-gironde/', '/fioul-domestique-livraison-gironde/',
         '/gazole-non-routier-gnr-achat-livraison/', '/contactez-jugla-combustibles-energie/',
         '/conditions-generales-de-vente/', '/mention-legales/', '/politique-de-confidentialite/']


def copier(dest):
    for nom in os.listdir(RACINE):
        if nom in EXCLUS:
            continue
        src = os.path.join(RACINE, nom)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dest, nom))
        else:
            shutil.copy2(src, os.path.join(dest, nom))


def selecteur(cle, chemin):
    liens = [('', 'Actuelle')] + [(k, k.upper() + ' · ' + v['nom']) for k, v in VARIANTES.items()]
    items = ''.join(
        f'<a href="{("/" + k) if k else ""}{chemin}" style="padding:6px 10px;border-radius:4px;'
        f'text-decoration:none;color:#fff;{"background:#fff;color:#111;font-weight:700;" if k == cle else ""}">{t}</a>'
        for k, t in liens)
    return ('<div id="jugla-versions" style="position:fixed;left:50%;bottom:14px;transform:translateX(-50%);'
            'z-index:100000;display:flex;gap:4px;padding:6px;background:rgba(17,17,17,.88);border-radius:8px;'
            'font:600 13px/1.2 Helvetica,Arial,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.35)">'
            f'<span style="color:#aaa;padding:6px 8px">Préproduction</span>{items}</div>')


def traiter_html(s, cle, v, chemin):
    if cle:
        for a, b in v['couleurs'].items():
            s = re.sub(re.escape(a), b, s, flags=re.I)
        s = s.replace("'Outfit'", v['titres']).replace("'Cairo'", v['texte'])
        s = re.sub(r"<link rel='stylesheet' id='et-builder-googlefonts-cached-css'[^>]*>", '', s)
        s = re.sub(r'(=["\'])/(?!/)', r'\1/' + cle + '/', s)
        s = s.replace('</head>', f'<link rel="stylesheet" href="/{cle}/variante.css" />\n</head>', 1)
    return s.replace('</body>', selecteur(cle, chemin) + '\n</body>', 1)


def construire():
    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    for cle in [''] + list(VARIANTES):
        dest = os.path.join(SORTIE, cle) if cle else SORTIE
        os.makedirs(dest, exist_ok=True)
        copier(dest)
        v = VARIANTES.get(cle)
        for chemin in PAGES:
            p = os.path.join(dest, chemin.strip('/'), 'index.html')
            s = open(p, encoding='utf-8').read()
            open(p, 'w', encoding='utf-8').write(traiter_html(s, cle, v, chemin))
        if not cle:
            continue
        for dossier, _, fichiers in os.walk(os.path.join(dest, 'wp-content')):
            for f in fichiers:
                if '.css' in f:
                    p = os.path.join(dossier, f)
                    s = open(p, encoding='utf-8', errors='surrogateescape').read()
                    n = s
                    for a, b in v['couleurs'].items():
                        n = re.sub(re.escape(a), b, n, flags=re.I)
                    n = n.replace("'Outfit'", v['titres']).replace("'Cairo'", v['texte'])
                    if n != s:
                        open(p, 'w', encoding='utf-8', errors='surrogateescape').write(n)
        os.makedirs(os.path.join(dest, 'polices'))
        for f in os.listdir(os.path.join(RACINE, 'variantes', 'polices')):
            shutil.copy2(os.path.join(RACINE, 'variantes', 'polices', f), os.path.join(dest, 'polices', f))
        shutil.copy2(os.path.join(RACINE, 'variantes', cle + '.css'), os.path.join(dest, 'variante.css'))
    print('préproduction construite :', ', '.join(['racine'] + list(VARIANTES)))


if __name__ == '__main__':
    construire()
