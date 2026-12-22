"""Trois designs (A, B, C) du site, en HTML/CSS propre, sans Divi.
Chaque design a sa propre composition : en-tête, bandeau d'accueil, forme
et ordre des sections, pied de page. Le contenu vient de contenu.py."""
import html
import os
import contenu as C

IMAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images')
LOGO = '/images/logo-jugla.webp'
FLECHE = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
COCHE = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M20 6 9 17l-5-5" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def e(t):
    return html.escape(t, quote=True)


def largeur_webp(chemin):
    """Largeur d'un WebP lue dans son en-tête (sans dépendance externe)."""
    with open(chemin, 'rb') as f:
        d = f.read(30)
    bloc = d[12:16]
    if bloc == b'VP8X':
        return int.from_bytes(d[24:27], 'little') + 1
    if bloc == b'VP8 ':
        return int.from_bytes(d[26:28], 'little') & 0x3FFF
    if bloc == b'VP8L':
        return (int.from_bytes(d[21:23], 'little') & 0x3FFF) + 1
    raise ValueError(chemin)


def image(nom, alt, classe='', taille='100vw', charger='lazy'):
    """<img> WebP avec les variantes de taille présentes dans images/."""
    tailles = []
    for f in sorted(os.listdir(IMAGES)):
        if f.startswith(nom + '-') and f.endswith('.webp') and 'x' in f[len(nom) + 1:]:
            w = f[len(nom) + 1:].split('x')[0]
            if w.isdigit():
                tailles.append((int(w), f))
    srcset = ''
    if tailles:
        wmax = largeur_webp(os.path.join(IMAGES, nom + '.webp'))
        srcset = ' srcset="' + ', '.join(f'/images/{f} {w}w' for w, f in tailles) + f', /images/{nom}.webp {wmax}w" sizes="{taille}"'
    prio = ' fetchpriority="high"' if charger == 'eager' else ''
    return (f'<img src="/images/{nom}.webp"{srcset} alt="{e(alt)}" loading="{charger}" decoding="async"{prio}'
            + (f' class="{classe}"' if classe else '') + '>')


class Base:
    cle = ''
    nom = ''

    def __init__(self, base, version=''):
        self.base = base  # préfixe des liens internes : '/b' en préproduction, '' en production
        self.v = f'?v={version}' if version else ''

    def lien(self, cle):
        return self.base + C.CHEMINS[cle]

    # --- blocs communs -------------------------------------------------
    def nav_liens(self, actif, classe=''):
        return ''.join(
            f'<a href="{self.lien(k)}"' + (' aria-current="page"' if k == actif else '') + (f' class="{classe}"' if classe else '') + f'>{e(t)}</a>'
            for k, _, t in C.NAV)

    def formulaire(self):
        return f'''<form class="jf-form" novalidate>
  <div class="jf-champ"><label for="jf-nom">Nom et prénom</label><input id="jf-nom" name="nom" autocomplete="name" required></div>
  <div class="jf-champ"><label for="jf-email">Adresse e-mail</label><input id="jf-email" name="email" type="email" autocomplete="email" required></div>
  <div class="jf-champ"><label for="jf-tel">Téléphone</label><input id="jf-tel" name="telephone" type="tel" autocomplete="tel" required></div>
  <div class="jf-champ"><label for="jf-comb">Combustible souhaité</label><select id="jf-comb" name="combustible" required><option value="">Choisir…</option><option>Bois</option><option>Fioul</option><option>Gazole</option></select></div>
  <div class="jf-champ jf-large"><label for="jf-msg">Votre message : commande, devis, question…</label><textarea id="jf-msg" name="message" rows="5" required></textarea></div>
  <div class="jf-piege" aria-hidden="true"><label>Ne pas remplir<input name="site_web" tabindex="-1" autocomplete="off"></label></div>
  <p class="jf-large jf-info">Tous les champs sont obligatoires. Jugla Combustibles utilise ces informations uniquement pour répondre à votre demande. Vos droits et les durées de conservation : <a href="{self.lien('confidentialite')}">politique de confidentialité</a>.</p>
  <button type="submit" class="bouton">Envoyer la demande</button>
  <div class="jf-message" role="status" aria-live="polite"></div>
</form>'''

    def faq_details(self, items):
        return ''.join(f'<details><summary>{e(q)}</summary><div class="reponse">{r}</div></details>' for q, r in items)

    def coordonnees(self):
        return (f'<p><strong>Adresse</strong><br>{"<br>".join(e(l) for l in C.ADRESSE)}<br><a href="{C.ITINERAIRE}" rel="noopener">Itinéraire</a></p>'
                f'<p><strong>Téléphone</strong><br><a href="{C.TEL_LIEN}">{C.TEL}</a></p>'
                f'<p><strong>E-mail</strong><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p>'
                f'<p><strong>Horaires</strong><br>{"<br>".join(e(l) for l in C.HORAIRES)}</p>')

    def legal(self, blocs):
        return '<article class="legal">' + ''.join(f'<{t}>{h}</{t}>' for t, h in blocs) + '</article>'

    def section(self, s, page, blocs_legaux):
        f = getattr(self, 's_' + s['type'])
        return f(s, page) if s['type'] != 'legal' else self.s_legal(blocs_legaux)

    def s_legal(self, blocs):
        return f'<div class="page-legale">{self.legal(blocs)}</div>'

    def ordre(self, page, sections):
        return sections

    def corps(self, page, blocs_legaux):
        secs = self.ordre(page, C.PAGES[page]['sections'])
        return ''.join(self.section(s, page, blocs_legaux) for s in secs)

    def page(self, cle_page, tete, blocs_legaux):
        return (f'<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
                f'<meta name="viewport" content="width=device-width, initial-scale=1">\n{tete}\n'
                f'<link rel="icon" href="/images/favicon-32.png" sizes="32x32">\n'
                f'<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">\n'
                f'<link rel="stylesheet" href="{self.base}/assets/style.css{self.v}">\n</head>\n'
                f'<body class="design-{self.cle} page-{cle_page}">\n'
                f'<a class="evitement" href="#contenu">Aller au contenu</a>\n'
                f'{self.entete(cle_page)}\n<main id="contenu">{self.corps(cle_page, blocs_legaux)}</main>\n'
                f'{self.pied()}\n<script src="{self.base}/assets/formulaire.js{self.v}" defer></script>\n</body>\n</html>\n')


# =====================================================================
# A — « Braise » : éditorial et chaleureux. Logo centré, bandeau coupé en
# deux (texte sur aplat sombre, photo à côté), sections en alternance.
# =====================================================================
class A(Base):
    cle, nom = 'a', 'Braise'

    def entete(self, actif):
        return f'''<header class="a-entete">
  <div class="a-bandeau"><span>{"<br>".join(C.ADRESSE[:1])} · Lesparre-Médoc</span><a href="{C.TEL_LIEN}">{C.TEL}</a></div>
  <div class="a-marque"><a href="{self.lien('accueil')}" class="a-logo"><img src="{LOGO}" alt="Jugla Combustibles" width="130" height="108"></a></div>
  <nav class="a-nav" aria-label="Menu principal">{self.nav_liens(actif)}</nav>
  <details class="menu-mobile"><summary>Menu</summary><nav aria-label="Menu mobile">{self.nav_liens(actif)}</nav></details>
</header>'''

    def pied(self):
        legaux = ''.join(f'<a href="{self.lien(k)}">{e(t)}</a>' for k, _, t in C.LEGAL)
        return f'''<footer class="a-pied">
  <div class="a-pied-grille">
    <div><p class="a-pied-titre">Jugla Combustibles</p><p>Bois de chauffage, fioul domestique et gazole non routier, livrés dans le Médoc depuis 1953.</p></div>
    <div><p class="a-pied-titre">Nous trouver</p><p>{"<br>".join(C.ADRESSE)}</p><p><a href="{C.TEL_LIEN}">{C.TEL}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p></div>
    <div><p class="a-pied-titre">Horaires</p><p>{"<br>".join(C.HORAIRES)}</p></div>
    <div><p class="a-pied-titre">Pages</p><nav>{self.nav_liens(None)}</nav></div>
  </div>
  <div class="a-pied-bas"><span>© 2026 Jugla Combustibles</span><nav>{legaux}</nav></div>
</footer>'''

    def s_hero(self, s, page):
        btn = (f'<p class="a-actions"><a class="bouton" href="{C.TEL_LIEN}">Appeler le {C.TEL}</a>'
               f'<a class="bouton bouton-clair" href="{self.lien("contact")}">Demander un devis</a></p>') if page != 'contact' else f'<p class="a-actions"><a class="bouton" href="{C.TEL_LIEN}">Appeler le {C.TEL}</a></p>'
        note = f'<p class="a-note">{e(s["note"])}</p>' if s.get('note') else ''
        return f'''<section class="a-hero"><div class="a-hero-texte"><p class="surtitre">{e(s["surtitre"])}</p><h1>{e(s["titre"])}</h1><p class="a-intro">{e(s["intro"])}</p>{btn}{note}</div>
<div class="a-hero-image">{image(s["image"], s["alt"], taille="50vw", charger="eager")}</div></section>'''

    def s_produits(self, s, page):
        cartes = ''.join(f'''<a class="a-produit" href="{self.lien(p["cle"])}"><span class="a-num">0{i + 1}</span><h3>{e(p["titre"])}</h3><p>{e(p["texte"])}</p><span class="a-lire">Découvrir {FLECHE}</span></a>'''
                         for i, p in enumerate(C.PRODUITS))
        return f'<section class="a-produits conteneur"><header class="a-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></header><div class="a-produits-grille">{cartes}</div></section>'

    def s_chiffres(self, s, page):
        return '<section class="a-chiffres"><div class="conteneur">' + ''.join(f'<p><span>{e(v)}</span>{e(l)}</p>' for v, l in C.CHIFFRES) + '</div></section>'

    def s_atouts(self, s, page):
        items = ''.join(f'<li><span class="a-grand-num">{i + 1}</span><div><h3>{e(it["titre"])}</h3><p>{e(it["texte"])}</p><blockquote>{e(it["citation"])}</blockquote></div></li>'
                        for i, it in enumerate(s['items']))
        return f'<section class="a-atouts conteneur-etroit"><h2>{e(s["titre"])}</h2><ol>{items}</ol></section>'

    def s_texte_image(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        pts = ''.join(f'<li>{e(p)}</li>' for p in s.get('points', []))
        pts = f'<ul class="a-tirets">{pts}</ul>' if pts else ''
        lst = ''.join(f'<li><strong>{e(t)}</strong> : {e(d)}</li>' for t, d in s.get('liste', []))
        lst = f'<ul class="a-tirets">{lst}</ul>' if lst else ''
        cit = f'<blockquote>{e(s["citation"])}</blockquote>' if s.get('citation') else ''
        lien = f'<p><a class="a-lien" href="{self.lien(s["lien"])}">Tout savoir sur ce produit {FLECHE}</a></p>' if s.get('lien') else ''
        sur = f'<p class="surtitre">{e(s["surtitre"])}</p>' if s.get('surtitre') else ''
        return f'''<section class="a-bloc" id="{s["id"]}"><div class="a-bloc-image">{image(s["image"], s["alt"], taille="(min-width: 900px) 50vw, 100vw")}</div>
<div class="a-bloc-texte">{sur}<h2>{e(s["titre"])}</h2>{paras}{lst}{pts}{cit}{lien}</div></section>'''

    def s_infos(self, s, page):
        return f'''<section class="a-infos conteneur-etroit"><h2>{e(s["titre"])}</h2><div class="a-infos-grille">
<p><strong>Adresse</strong>{"<br>".join(C.ADRESSE)}</p><p><strong>Téléphone</strong><a href="{C.TEL_LIEN}">{C.TEL}</a></p><p><strong>Ouverture</strong>{"<br>".join(s["horaires"])}</p></div></section>'''

    def s_cta(self, s, page):
        return f'''<section class="a-cta"><div class="conteneur-etroit"><h2>Une livraison à prévoir, une question sur nos produits ?</h2><p>Écrivez-nous ou appelez-nous : nous vous répondons du lundi au vendredi.</p>
<p class="a-actions"><a class="bouton" href="{C.TEL_LIEN}">{C.TEL}</a><a class="bouton bouton-clair" href="{self.lien("contact")}">Nous écrire</a></p></div></section>'''

    def s_points(self, s, page):
        return '<section class="a-points conteneur"><ul>' + ''.join(f'<li>{e(p)}</li>' for p in s['items']) + '</ul></section>'

    def s_essences(self, s, page):
        ess = ''.join(f'<div class="a-essence"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in s['essences'])
        lg = ''.join(f'<span>{e(l)}</span>' for l in s['longueurs'])
        return f'''<section class="a-essences conteneur"><header class="a-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></header>
<div class="a-essences-grille">{ess}</div><div class="a-longueurs"><p>{e(s["longueurs_intro"])}</p><div>{lg}</div></div></section>'''

    def s_encadre(self, s, page):
        return f'<section class="a-encadre conteneur-etroit"><h2>{e(s["titre"])}</h2>' + ''.join(f'<p>{p}</p>' for p in s['paragraphes']) + '</section>'

    def s_faq(self, s, page):
        items = ''.join(f'<div class="a-question"><h3>{e(q)}</h3>{r}</div>' for q, r in s['items'])
        return f'<section class="a-faq conteneur"><h2>{e(s["titre"])}</h2><div class="a-faq-grille">{items}</div></section>'

    def s_avantages(self, s, page):
        items = ''.join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in s['items'])
        return f'<section class="a-avantages conteneur"><h2>{e(s["titre"])}</h2><div class="a-avantages-grille">{items}</div></section>'

    def s_comparaison(self, s, page):
        cols = ''
        for c in s['colonnes']:
            it = ''.join(f'<li><strong>{e(t)}</strong> : {e(d)}</li>' for t, d in c['items'])
            cols += f'<div class="a-colonne"><h3>{e(c["titre"])}</h3><p>{e(c["intro"])}</p><ul class="a-tirets">{it}</ul><p class="a-conclusion">{e(c["conclusion"])}</p></div>'
        return f'<section class="a-comparaison conteneur"><header class="a-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></header><div class="a-comparaison-grille">{cols}</div></section>'

    def s_article(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        gal = ''.join(f'<figure>{image(n, a, taille="(min-width: 900px) 33vw, 100vw")}</figure>' for n, a in s['galerie'])
        return f'<section class="a-article conteneur-etroit"><h2>{e(s["titre"])}</h2>{paras}</section><section class="a-galerie conteneur">{gal}</section>'

    def s_raisons(self, s, page):
        gr = ''.join(f'<div><h3>{e(t)}</h3><ul class="a-tirets">' + ''.join(f'<li>{e(x)}</li>' for x in l) + '</ul></div>' for t, l in s['groupes'])
        return f'<section class="a-raisons conteneur"><h2>{e(s["titre"])}</h2><div class="a-raisons-grille">{gr}</div></section>'

    def s_contact(self, s, page):
        return f'<section class="a-contact conteneur"><div class="a-contact-coord"><h2>Nos coordonnées</h2>{self.coordonnees()}</div><div class="a-contact-form"><h2>Écrivez-nous</h2>{self.formulaire()}</div></section>'

    def ordre(self, page, secs):
        if page == 'accueil':  # infos pratiques remontées juste après les chiffres
            t = {s['type']: s for s in secs}
            reste = [s for s in secs if s['type'] not in ('infos',)]
            i = [s['type'] for s in reste].index('chiffres') + 1
            return reste[:i] + [t['infos']] + reste[i:]
        return secs


# =====================================================================
# B — « Estuaire » : moderne et arrondi. Barre fixe, grande photo dans un
# cadre arrondi et carte de texte posée dessous, tuiles de chiffres,
# cartes produits, FAQ dépliable.
# =====================================================================
class B(Base):
    cle, nom = 'b', 'Estuaire'

    def entete(self, actif):
        return f'''<header class="b-entete"><div class="b-barre">
  <a href="{self.lien('accueil')}" class="b-logo"><img src="{LOGO}" alt="Jugla Combustibles" width="74" height="62"></a>
  <nav class="b-nav" aria-label="Menu principal">{self.nav_liens(actif)}</nav>
  <a class="bouton b-appel" href="{C.TEL_LIEN}">{C.TEL}</a>
  <details class="menu-mobile"><summary>Menu</summary><nav aria-label="Menu mobile">{self.nav_liens(actif)}</nav></details>
</div></header>'''

    def pied(self):
        legaux = ''.join(f'<a href="{self.lien(k)}">{e(t)}</a>' for k, _, t in C.LEGAL)
        return f'''<footer class="b-pied"><div class="conteneur b-pied-grille">
  <div><img src="{LOGO}" alt="" width="90" height="75" class="b-pied-logo"><p>Votre fournisseur de bois, de fioul et de GNR dans le Médoc, de père en fils depuis 1953.</p></div>
  <div><h2>Contact</h2><p>{"<br>".join(C.ADRESSE)}<br><a href="{C.TEL_LIEN}">{C.TEL}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p></div>
  <div><h2>Horaires</h2><p>{"<br>".join(C.HORAIRES)}</p></div>
</div><div class="conteneur b-pied-bas"><span>© 2026 Jugla Combustibles</span><nav>{legaux}</nav></div></footer>'''

    def s_hero(self, s, page):
        return f'''<section class="b-hero conteneur"><div class="b-hero-image">{image(s["image"], s["alt"], charger="eager")}</div>
<div class="b-hero-carte"><p class="surtitre">{e(s["surtitre"])}</p><h1>{e(s["titre"])}</h1><p>{e(s["intro"])}</p>
<p class="b-actions"><a class="bouton" href="{self.lien("contact") if page != "contact" else C.TEL_LIEN}">{"Demander un devis" if page != "contact" else "Appeler le " + C.TEL}</a>{"" if page == "contact" else f'<a class="bouton bouton-contour" href="{C.TEL_LIEN}">{C.TEL}</a>'}</p></div></section>'''

    def s_chiffres(self, s, page):
        return '<section class="b-chiffres conteneur">' + ''.join(f'<div class="b-tuile"><span>{e(v)}</span><p>{e(l)}</p></div>' for v, l in C.CHIFFRES) + '</section>'

    def s_produits(self, s, page):
        cartes = ''.join(f'''<article class="b-carte"><span class="b-pastille"><img src="/images/{p["icone"]}" alt="" width="28" height="28"></span><h3>{e(p["titre"])}</h3><p>{e(p["texte"])}</p><a href="{self.lien(p["cle"])}" class="b-lien">En savoir plus {FLECHE}</a></article>'''
                         for p in C.PRODUITS)
        return f'<section class="b-section conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></div><div class="b-cartes">{cartes}</div></section>'

    def s_atouts(self, s, page):
        t = ''.join(f'<article class="b-atout">{image(it["image"], it["alt"], taille="(min-width: 900px) 33vw, 100vw")}<div><h3>{e(it["titre"])}</h3><p>{e(it["texte"])}</p><p class="b-citation">« {e(it["citation"])} »</p></div></article>' for it in s['items'])
        return f'<section class="b-section b-fond-sable"><div class="conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2></div><div class="b-atouts">{t}</div></div></section>'

    def s_texte_image(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        pts = ''.join(f'<li>{COCHE}<span>{e(p)}</span></li>' for p in s.get('points', []))
        pts += ''.join(f'<li>{COCHE}<span><strong>{e(t)}</strong> : {e(d)}</span></li>' for t, d in s.get('liste', []))
        pts = f'<ul class="b-coches">{pts}</ul>' if pts else ''
        cit = f'<p class="b-citation">« {e(s["citation"])} »</p>' if s.get('citation') else ''
        lien = f'<p><a class="bouton" href="{self.lien(s["lien"])}">Voir la page {e(s.get("surtitre", "")).lower()}</a></p>' if s.get('lien') else ''
        sur = f'<p class="surtitre">{e(s["surtitre"])}</p>' if s.get('surtitre') else ''
        return f'''<section class="b-duo conteneur" id="{s["id"]}"><div class="b-duo-image">{image(s["image"], s["alt"], taille="(min-width: 900px) 45vw, 100vw")}</div>
<div class="b-duo-texte">{sur}<h2>{e(s["titre"])}</h2>{paras}{pts}{cit}{lien}</div></section>'''

    def s_infos(self, s, page):
        return f'''<section class="b-section conteneur"><div class="b-infos"><div><h2>{e(s["titre"])}</h2><p>Le dépôt vous accueille du lundi au vendredi, de {s["horaires"][1].replace(" à ", " à ")} et de {s["horaires"][2]}.</p></div>
<ul><li><span>Adresse</span>{" ".join(C.ADRESSE)}</li><li><span>Téléphone</span><a href="{C.TEL_LIEN}">{C.TEL}</a></li><li><span>E-mail</span><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></li></ul></div></section>'''

    def s_cta(self, s, page):
        return f'''<section class="conteneur"><div class="b-cta"><div><h2>Une livraison à prévoir ?</h2><p>Une question sur nos produits, un devis : écrivez-nous ou appelez-nous.</p></div>
<p class="b-actions"><a class="bouton bouton-blanc" href="{self.lien("contact")}">Nous écrire</a><a class="bouton bouton-contour-blanc" href="{C.TEL_LIEN}">{C.TEL}</a></p></div></section>'''

    def s_points(self, s, page):
        return '<section class="conteneur"><ul class="b-pilules">' + ''.join(f'<li>{COCHE}{e(p)}</li>' for p in s['items']) + '</ul></section>'

    def s_essences(self, s, page):
        ess = ''.join(f'<article class="b-carte"><h3>{e(n)}</h3><p>{e(d)}</p></article>' for n, d in s['essences'])
        lg = ''.join(f'<li>{e(l)}</li>' for l in s['longueurs'])
        return f'''<section class="b-section conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></div><div class="b-cartes">{ess}</div>
<div class="b-longueurs"><p>{e(s["longueurs_intro"])}</p><ul>{lg}</ul></div></section>'''

    def s_encadre(self, s, page):
        return f'<section class="conteneur"><div class="b-encadre"><h2>{e(s["titre"])}</h2>' + ''.join(f'<p>{p}</p>' for p in s['paragraphes']) + '</div></section>'

    def s_faq(self, s, page):
        return f'<section class="b-section conteneur b-faq"><div class="b-tete"><h2>{e(s["titre"])}</h2></div>{self.faq_details(s["items"])}</section>'

    def s_avantages(self, s, page):
        items = ''.join(f'<article class="b-carte"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in s['items'])
        return f'<section class="b-section conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2></div><div class="b-cartes">{items}</div></section>'

    def s_comparaison(self, s, page):
        cols = ''
        for c in s['colonnes']:
            it = ''.join(f'<li>{COCHE}<span><strong>{e(t)}</strong> : {e(d)}</span></li>' for t, d in c['items'])
            cols += f'<article class="b-carte"><h3>{e(c["titre"])}</h3><p>{e(c["intro"])}</p><ul class="b-coches">{it}</ul><p class="b-citation">{e(c["conclusion"])}</p></article>'
        return f'<section class="b-section b-fond-sable"><div class="conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2><p>{e(s["intro"])}</p></div><div class="b-cartes b-deux">{cols}</div></div></section>'

    def s_article(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        gal = ''.join(f'<figure>{image(n, a, taille="(min-width: 900px) 30vw, 100vw")}<figcaption>{e(a)}</figcaption></figure>' for n, a in s['galerie'])
        return f'<section class="b-section conteneur b-article"><div class="b-article-texte"><h2>{e(s["titre"])}</h2>{paras}</div><div class="b-galerie">{gal}</div></section>'

    def s_raisons(self, s, page):
        gr = ''.join(f'<article class="b-carte"><h3>{e(t)}</h3><ul class="b-coches">' + ''.join(f'<li>{COCHE}<span>{e(x)}</span></li>' for x in l) + '</ul></article>' for t, l in s['groupes'])
        return f'<section class="b-section b-fond-sable"><div class="conteneur"><div class="b-tete"><h2>{e(s["titre"])}</h2></div><div class="b-cartes">{gr}</div></div></section>'

    def s_contact(self, s, page):
        return f'<section class="b-section conteneur b-contact"><div class="b-carte b-contact-coord"><h2>Nos coordonnées</h2>{self.coordonnees()}</div><div class="b-carte"><h2>Écrivez-nous</h2>{self.formulaire()}</div></section>'

    def ordre(self, page, secs):
        if page == 'accueil':  # produits, puis les trois produits détaillés, puis atouts et infos
            ty = lambda t: [s for s in secs if s['type'] == t]
            return ty('hero') + ty('chiffres') + ty('produits') + ty('texte_image') + ty('atouts') + ty('infos') + ty('cta')
        return secs


# =====================================================================
# C — « Atelier » : imprimé et graphique. Colonne de navigation fixe à
# gauche, titre géant sans photo, bande photo, sections numérotées,
# tableaux, traits épais.
# =====================================================================
class Cc(Base):
    cle, nom = 'c', 'Atelier'

    def entete(self, actif):
        return f'''<header class="c-cote">
  <a href="{self.lien('accueil')}" class="c-logo"><img src="{LOGO}" alt="Jugla Combustibles" width="110" height="92"></a>
  <nav class="c-nav" aria-label="Menu principal">{self.nav_liens(actif)}</nav>
  <details class="menu-mobile"><summary>Menu</summary><nav aria-label="Menu mobile">{self.nav_liens(actif)}</nav></details>
  <div class="c-cote-infos"><a class="c-tel" href="{C.TEL_LIEN}">{C.TEL}</a><p>{"<br>".join(C.HORAIRES)}</p></div>
</header>'''

    def pied(self):
        legaux = ''.join(f'<a href="{self.lien(k)}">{e(t)}</a>' for k, _, t in C.LEGAL)
        return f'''<footer class="c-pied"><p class="c-pied-geant">Jugla Combustibles — depuis 1953</p>
<div class="c-pied-grille"><p>{"<br>".join(C.ADRESSE)}</p><p><a href="{C.TEL_LIEN}">{C.TEL}</a><br><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></p><p>{"<br>".join(C.HORAIRES)}</p><nav>{legaux}</nav></div>
<p class="c-copy">© 2026 Jugla Combustibles</p></footer>'''

    def __init__(self, base, version=''):
        super().__init__(base, version)
        self.n = 0

    def num(self):
        self.n += 1
        return f'<span class="c-num">{self.n:02d}</span>'

    def corps(self, page, blocs_legaux):
        self.n = 0
        return super().corps(page, blocs_legaux)

    def s_hero(self, s, page):
        return f'''<section class="c-hero"><p class="c-surtitre">{e(s["surtitre"])}</p><h1>{e(s["titre"])}</h1>
<div class="c-hero-bas"><p>{e(s["intro"])}</p><p class="c-actions"><a class="bouton" href="{C.TEL_LIEN}">Appeler</a>{"" if page == "contact" else f'<a class="bouton bouton-contour" href="{self.lien("contact")}">Écrire</a>'}</p></div>
<figure class="c-bande">{image(s["image"], s["alt"], charger="eager")}</figure></section>'''

    def s_chiffres(self, s, page):
        return '<section class="c-chiffres">' + ''.join(f'<p><span>{e(v)}</span>{e(l)}</p>' for v, l in C.CHIFFRES) + '</section>'

    def s_produits(self, s, page):
        lignes = ''.join(f'<a class="c-ligne" href="{self.lien(p["cle"])}"><span class="c-ligne-titre">{e(p["titre"])}</span><span class="c-ligne-texte">{e(p["texte"])}</span><span class="c-ligne-fleche">{FLECHE}</span></a>' for p in C.PRODUITS)
        return f'<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><p class="c-chapo">{e(s["intro"])}</p><div class="c-lignes">{lignes}</div></section>'

    def s_atouts(self, s, page):
        t = ''.join(f'<div class="c-atout"><h3>{e(it["titre"])}</h3><p>{e(it["texte"])}</p><p class="c-exergue">{e(it["citation"])}</p></div>' for it in s['items'])
        return f'<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><div class="c-trois">{t}</div></section>'

    def s_texte_image(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        pts = ''.join(f'<li>{e(p)}</li>' for p in s.get('points', []))
        pts += ''.join(f'<li><strong>{e(t)}</strong> — {e(d)}</li>' for t, d in s.get('liste', []))
        pts = f'<ul class="c-liste">{pts}</ul>' if pts else ''
        cit = f'<p class="c-exergue">{e(s["citation"])}</p>' if s.get('citation') else ''
        lien = f'<p><a class="bouton" href="{self.lien(s["lien"])}">{e(s.get("surtitre", "Voir"))} {FLECHE}</a></p>' if s.get('lien') else ''
        return f'''<section class="c-section c-texte-image" id="{s["id"]}">{self.num()}<h2>{e(s["titre"])}</h2>
<figure class="c-photo">{image(s["image"], s["alt"], taille="(min-width: 1000px) 70vw, 100vw")}<figcaption>{e(s["alt"])}</figcaption></figure>
<div class="c-colonnes">{paras}</div>{pts}{cit}{lien}</section>'''

    def s_infos(self, s, page):
        return f'''<section class="c-section c-noir">{self.num()}<h2>{e(s["titre"])}</h2><table class="c-table"><tr><th>Adresse</th><td>{" ".join(C.ADRESSE)}</td></tr>
<tr><th>Téléphone</th><td><a href="{C.TEL_LIEN}">{C.TEL}</a></td></tr><tr><th>Ouverture</th><td>{" · ".join(s["horaires"])}</td></tr></table></section>'''

    def s_cta(self, s, page):
        return f'''<section class="c-cta"><h2>Une livraison à prévoir&nbsp;? Une question&nbsp;?</h2><p class="c-actions"><a class="bouton" href="{C.TEL_LIEN}">{C.TEL}</a><a class="bouton bouton-contour" href="{self.lien("contact")}">Nous écrire</a></p></section>'''

    def s_points(self, s, page):
        return '<section class="c-points">' + ''.join(f'<span>{e(p)}</span>' for p in s['items']) + '</section>'

    def s_essences(self, s, page):
        rows = ''.join(f'<tr><th>{e(n)}</th><td>{e(d)}</td></tr>' for n, d in s['essences'])
        return f'''<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><p class="c-chapo">{e(s["intro"])}</p>
<table class="c-table"><thead><tr><th>Essence</th><th>Usage</th></tr></thead><tbody>{rows}</tbody></table>
<p>{e(s["longueurs_intro"])}</p><p class="c-longueurs">{" ".join(f"<span>{e(l)}</span>" for l in s["longueurs"])}</p></section>'''

    def s_encadre(self, s, page):
        return f'<section class="c-section c-encadre">{self.num()}<h2>{e(s["titre"])}</h2>' + ''.join(f'<p>{p}</p>' for p in s['paragraphes']) + '</section>'

    def s_faq(self, s, page):
        items = ''.join(f'<li><h3>{e(q)}</h3>{r}</li>' for q, r in s['items'])
        return f'<section class="c-section c-faq">{self.num()}<h2>{e(s["titre"])}</h2><ol>{items}</ol></section>'

    def s_avantages(self, s, page):
        t = ''.join(f'<div class="c-atout"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in s['items'])
        return f'<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><div class="c-trois">{t}</div></section>'

    def s_comparaison(self, s, page):
        f, b = s['colonnes']
        rows = ''
        for i in range(max(len(f['items']), len(b['items']))):
            cf = f'<strong>{e(f["items"][i][0])}</strong> — {e(f["items"][i][1])}' if i < len(f['items']) else ''
            cb = f'<strong>{e(b["items"][i][0])}</strong> — {e(b["items"][i][1])}' if i < len(b['items']) else ''
            rows += f'<tr><td>{cf}</td><td>{cb}</td></tr>'
        return f'''<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><p class="c-chapo">{e(s["intro"])}</p>
<div class="c-defile"><table class="c-table c-comparatif"><thead><tr><th>{e(f["titre"])}</th><th>{e(b["titre"])}</th></tr></thead>
<tbody><tr><td>{e(f["intro"])}</td><td>{e(b["intro"])}</td></tr>{rows}<tr class="c-verdict"><td>{e(f["conclusion"])}</td><td>{e(b["conclusion"])}</td></tr></tbody></table></div></section>'''

    def s_article(self, s, page):
        paras = ''.join(f'<p>{p}</p>' for p in s['paragraphes'])
        gal = ''.join(f'<figure>{image(n, a, taille="(min-width: 1000px) 25vw, 100vw")}</figure>' for n, a in s['galerie'])
        return f'<section class="c-section">{self.num()}<h2>{e(s["titre"])}</h2><div class="c-colonnes">{paras}</div><div class="c-galerie">{gal}</div></section>'

    def s_raisons(self, s, page):
        gr = ''.join(f'<div class="c-atout"><h3>{e(t)}</h3><ul class="c-liste">' + ''.join(f'<li>{e(x)}</li>' for x in l) + '</ul></div>' for t, l in s['groupes'])
        return f'<section class="c-section c-noir">{self.num()}<h2>{e(s["titre"])}</h2><div class="c-trois">{gr}</div></section>'

    def s_contact(self, s, page):
        return f'<section class="c-section c-contact">{self.num()}<h2>Nous joindre</h2><div class="c-contact-grille"><div class="c-coord">{self.coordonnees()}</div><div>{self.formulaire()}</div></div></section>'

    def ordre(self, page, secs):
        if page == 'accueil':  # atouts en dernier, avant l'appel à l'action
            ty = lambda t: [s for s in secs if s['type'] == t]
            return ty('hero') + ty('produits') + ty('texte_image') + ty('chiffres') + ty('atouts') + ty('infos') + ty('cta')
        if page == 'contact':  # coordonnées et formulaire avant le titre
            return secs
        return secs


DESIGNS = [A, B, Cc]
