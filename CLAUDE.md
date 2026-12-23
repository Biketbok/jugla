# CLAUDE.md — Jugla Combustibles (site client)

Généré le 09/12/2026 — méthode : skill Linus (socle technique).
Ce fichier porte l'état du projet. Il se met à jour au fil des décisions.

## Le projet

- Client : Ets JUGLA (Jugla Combustibles, Lesparre-Médoc) — bois de
  chauffage, fioul domestique, gazole non routier.
- Site : à l'origine copie statique de l'ancien WordPress/Divi
  `jugla-combustibles-medoc.fr` (17/11/2026). Depuis le 22/12/2026 :
  nouveau design « Estuaire », HTML/CSS propre généré par
  `refonte/construire.py` (voir plus bas). 8 pages.
- **Domaine principal : `jugla-combustibles.fr`** (décision de Jean du
  10/12/2026). `jugla-combustibles-medoc.fr` redirige en 301 vers lui,
  page par page.
- Repo : `Biketbok/jugla` (privé), branche `main` = production.

## État au 22/12/2026 (étape 1 et référencement faits — étape 2 terminée : `.fr` et medoc sur Google — étape 3 faite : formulaire en production, vérifié — optimisation : lot 1 en production — nouveau design B « Estuaire » en production)

### Fait

- Copie statique fidèle, liens rendus relatifs / racine (`/…`). Balises
  `<link>` mortes de WordPress retirées le 10/12/2026 (flux RSS,
  `wp-json`, oEmbed, `xmlrpc.php`) : 0 ressource interne en 404.
- Vercel : projet `jugla` (équipe LOCUS VERCEL) **supprimé** par Jean le
  11/12/2026 (décision qui remplace celle du 10/12, préproduction).
  Vérifié : projet absent de l'équipe, `https://jugla.vercel.app/` en
  404 (exécution https://github.com/Biketbok/jugla/actions/runs/48761042260 ).
  Vérifié avant : aucune variable d'environnement, aucun domaine
  personnalisé, code entièrement sur GitHub, site servi par OVH. Le
  `vercel.json` (noindex) est retiré avec lui. Plus de préproduction :
  le contrôle passe par l'essai à blanc FTP sur `claude/**` et la
  vérification en ligne après chaque déploiement.
- **Site principal en ligne sur `https://jugla-combustibles.fr`** depuis
  le 10/12/2026 (hébergement `juglacf.cluster129.hosting.ovh.net`,
  dossier `www/`). Vérifié en ligne : 8 pages sur 8 en 200, `http://`
  et `www` → `https://jugla-combustibles.fr/` en 301.
- Sauvegarde de `juglacf` avant écriture (10/12/2026) : artefact privé
  `sauvegarde-ovh-juglacz-20261210-1626` — **nom trompeur, c'est bien
  juglacf** —, exécution
  https://github.com/Biketbok/jugla/actions/runs/48592673231 .
  Contenu : 4 fichiers, 24 Ko (`.bash_*`, `.ovhconfig`, page OVH « Site
  en construction »). Aucun WordPress, aucune base.
- Workflows (`.github/workflows/`) :
  - `deploiement-ovh.yml` — FTP simple vers `juglacf` `www/`, réel sur
    `main`, essai à blanc sur `claude/**`. Secrets `FTP_SERVER`,
    `FTP_USERNAME`, `FTP_PASSWORD` (= compte FTP **juglacf**).
  - `sauvegarde-ovh.yml` — copie complète de `juglacf` en artefact.
  - `redirection-medoc.yml` — sauvegarde complète de `juglacz` puis dépôt
    du seul `www/.htaccess` de redirection (`.github/ovh/medoc.htaccess`).
    Secrets `FTP_MEDOC_USERNAME`, `FTP_MEDOC_PASSWORD` (compte FTP
    **juglacz**) ; refuse tout login qui ne commence pas par `juglacz`.
  - `verification-en-ligne.yml` — 8 pages et toutes les ressources,
    redirections, échéance des deux domaines (RDAP AFNIC). Lancée après
    chaque déploiement.
- `.htaccess` du site : `www` → racine en 301, HTTP → HTTPS (méthode OVH
  par `SERVER_PORT`), `Options -Indexes`.
- **Redirection medoc en production** (10/12/2026) : `www/.htaccess`
  sur `juglacz`, 301 page par page vers `https://jugla-combustibles.fr`.
  Sauvegarde de `juglacz` juste avant : 4 fichiers, 24 Ko (page OVH par
  défaut, aucun WordPress), artefact de l'exécution
  https://github.com/Biketbok/jugla/actions/runs/48602572617 .
- Vérification en ligne du 10/12/2026 (workflow) : 8 pages sur 8 en 200,
  105 ressources testées, 0 hors 200 ; `http://`, `www` et medoc (racine,
  `www`, pages) → `https://jugla-combustibles.fr/…` en 301. Échéances :
  `jugla-combustibles.fr` 10/12/2028, `jugla-combustibles-medoc.fr`
  20/12/2027.
- Leçon : `ftp.cluster129.hosting.ovh.net` sert tous les hébergements
  du cluster ; **seul le login FTP désigne l'hébergement**. Le premier
  déploiement, prévu sur medoc, est parti sur `juglacf` pour cette raison.

- **Adresse mail de contact du site** (demande de Jean du 14/12/2026,
  poussée directement sur `main` avec son accord, sans préproduction) :
  `societe-ets-jugla@orange.fr` → `contact@jugla-combustibles.fr`
  partout où elle était affichée — page contact (bloc « Email » et son
  `mailto:`, réponse de la FAQ « Comment passer commande ») et en-tête
  des CGV. Aucune autre occurrence (ni pied de page, ni JSON-LD).
  Même jour, demande de Jean : **plus aucune trace de Comeo Digital**.
  Seule occurrence, les mentions légales (« Propriété intellectuelle ») :
  lien `comeodigital.com` retiré, adresse webmaster
  `comeo.digital@gmail.com` remplacée par `contact@jugla-combustibles.fr`.
  Puis (« corrige tout », Jean, 14/12/2026) : **Poulpe Media retiré
  aussi** — crédit des mentions légales remplacé par « Le site web est
  édité par la Société des Établissements Jugla », nœud `Person` « POULPE »
  (avec avatar Gravatar) supprimé du JSON-LD des 8 pages, `author` des
  articles = `#organization`, méta `twitter:label1/data1` « Écrit par
  POULPE » retirées de l'accueil. **Hébergeur corrigé** dans les mentions :
  OVH SAS, 2 rue Kellermann, 59100 Roubaix (au lieu d'O2Switch) ; la
  phrase fausse sur GA4 « hébergé chez 02switch » est remplacée par
  « Google Analytics (GA4), service de Google ».
  `verifier-site.py` échoue désormais si `orange.fr`, « comeo »,
  « poulpe » ou « o2switch/02switch » est servi, si « OVH SAS » manque
  aux mentions, ou si la nouvelle adresse manque sur contact, CGV et
  mentions.

### Reste à faire

- Optionnel : renommer les noms d'affichage OVH des hébergements
  (`juglacf` « JUGLA - SITE PRINCIPAL », `juglacz` « JUGLA - REDIRECTION »).
- Optionnel : retirer les 3 variantes inutiles du TXT Google du `.fr`.
- Régénérer `GMAIL_REFRESH_TOKEN` (apparu sur une capture le
  12/12/2026), formulaire en production.
- Search Console : **branchée le 22/12/2026** (voir ci-dessous). **Décision de
  Jean du 16/12/2026 : tout est créé chez le client** (compte Google
  `contact@sarajugla.com`, Jean ajouté propriétaire). Propriétés
  « domaine » `.fr` et medoc, vérifiées par TXT DNS posé par Claude via
  l'API OVH (les deux zones sont dans le compte de Jean). En attente :
  la séance avec le client pour créer les propriétés (Google donne alors
  le jeton TXT). Ensuite : envoi du sitemap, outil de changement
  d'adresse, retrait de la balise `google-site-verification` héritée.
  **22/12/2026 (déclaré par Jean, avec la cliente, non vérifié par
  Claude)** : les deux propriétés « Domaine » (`.fr` et medoc) sont
  validées dans la Search Console du compte client, **sans nouveau TXT
  posé par Claude** (Google a reconnu une vérification existante,
  probablement les TXT Google posés pour le Workspace). Puis, même
  jour (déclaré par Jean, non vérifié) : **changement d'adresse medoc →
  `.fr` lancé** depuis le compte client, et **Jean ajouté en accès
  « Total »** sur les deux propriétés. La cliente reste seule
  propriétaire, et c'est elle qui détient le changement d'adresse et la
  gestion des utilisateurs. `sitemap.xml` envoyé sur la propriété `.fr`
  (Jean, 22/12/2026). Balise `google-site-verification` héritée du
  WordPress (propriétaire inconnu, peut-être l'ancien prestataire)
  **retirée des 8 pages le 22/12/2026** à la demande de Jean ;
  `verifier-site.py` échoue si elle revient. Reste : suivre l'indexation
  et le transfert medoc. Ne pas
  retirer le TXT Google valide de chaque zone (`.fr` : `QndegbzA…cnBY`,
  medoc : `5N4eP0IP…`) : il porte aussi la vérification Search Console
  (les 3 variantes inutiles du `.fr` restent supprimables).
- Optimisation, lots qui attendent le client (audit du 16/12/2026) :
  prix
  indicatifs, types de fioul (« Ordinaire & Premium » contre « un seul
  type »), rognures (« au m³ » contre « 25 kg »), sens de « bois
  certifié », zone réelle (40 km ou toute la Gironde), photos réelles,
  fiche Google Business Profile, GA4 `G-VKQ2EYQ6GJ` (propriétaire
  inconnu) à remplacer ou retirer, politique de confidentialité à
  réécrire (modèle WordPress : commentaires, comptes ; à valider par
  Robert).

### Relevé avant l'étape 2 — 11/12/2026 (lecture seule, API OVH)

**Domaine `jugla-combustibles.fr`** : visible dans le compte, état `ok`,
offre gold, verrou de transfert actif, **DNSSEC activé**, renouvellement
automatique, expiration 10/12/2028. Contacts : technique `lj16335-ovh`
(Jean), admin et facturation `js276443-ovh` (ancien titulaire).
**Zone DNS présente dans le compte** (24 enregistrements) :
- NS `dns17` / `ns17.ovh.net` ; A racine et `www` `51.91.236.255`,
  AAAA racine et `www` `2001:41d0:301::29` ; CNAME `ftp` → racine.
- SPF (champ typé `SPF`) `v=spf1 include:mx.ovh.com -all`.
- TXT racine `"1|www.jugla-combustibles.fr"`, TXT `www` `"3|welcome"`
  (marqueurs OVH, pas du mail).
- MX `1 mx1` / `5 mx2` / `100 mx3.mail.ovh.net`.
- Messagerie OVH : SRV `_imaps._tcp` (993), `_submission._tcp` (465),
  `_autodiscover._tcp` (443) ; CNAME `mail`, `smtp`, `pop3`, `imap` →
  `ssl0.ovh.net`, `autoconfig`, `autodiscover` → `mailconfig.ovh.net`.
- DKIM OVH activée : CNAME `ovhmo-selector-1._domainkey` et
  `ovhmo-selector-2._domainkey` (sélecteur actif : 1).
- **Aucun DMARC**, aucun enregistrement Google.

**Messagerie OVH `jugla-combustibles.fr`** : 0 boîte, 1 redirection
`postmaster@` → `contact@sarajugla.com`. Aucun message à migrer.

**Domaine `jugla-combustibles-medoc.fr`** : état `ok`, DNSSEC désactivé,
expiration 20/12/2027, mêmes contacts (technique Jean). **Zone absente
du compte** (404). Messagerie OVH : 0 boîte, 1 redirection (`postmaster@`).

### Bascule mail `jugla-combustibles.fr` — 12/12/2026 (écrit par l'API OVH)

Sur accord de Jean (12/12/2026), après ajout du domaine dans le
Workspace client en « domaine avec alias d'utilisateur » :
- TXT racine de vérification Google : le premier (`LcJe5FoZ…`, domaine mal orthographié côté Google) est retiré ; le bon jeton `QndegbzA…cnBY` est posé avec ses variantes l/I et 0/O (ids 5455475393 à 5455475396, capture ambiguë) : retirer les trois inutiles après validation.
- MX OVH `mx1/mx2/mx3` supprimés ; MX `1 smtp.google.com.` (id 5455473908).
- SPF (id 5454993763) : `v=spf1 include:mx.ovh.com -all` →
  `v=spf1 include:_spf.google.com -all`.
- DMARC `_dmarc` (id 5455473911) : `v=DMARC1; p=quarantine;
  sp=quarantine; adkim=r; aspf=r` (palier transitoire, sans rua).
- Conservés jusqu'à la bascule vérifiée : SRV et CNAME de messagerie
  OVH, CNAME DKIM OVH `ovhmo-selector-1/2`.
- Domaine validé dans Google par Jean (12/12/2026) : MX « Terminé » ;
  SPF en « Attention » parce que Google suggère `~all` (on garde `-all`).
- DKIM Google 2048 bits publiée : TXT `google._domainkey` (id 5455475628). Une première clé collée par erreur était celle de sarajugla.com, remplacée par la bonne (`…AzqvQNydG7…`) le 12/12/2026.
- DKIM active côté Google (Jean, 12/12/2026, clé de la console = clé
  publiée). « Envoyer en tant que » `contact@jugla-combustibles.fr`
  ajouté à `contact@sarajugla.com`.
- **Envoi réel vérifié** (mail de 10:16 vers une boîte Gmail externe) :
  `dkim=pass d=jugla-combustibles.fr s=google`, `spf=pass` (enveloppe
  `sarajugla.com`, non alignée, normal pour un alias), `dmarc=pass`
  par la DKIM.
- **Réception vérifiée** sur `contact@jugla-combustibles.fr` (Jean,
  12/12/2026), arrivée dans `contact@sarajugla.com`.
- **Bascule finalisée** (accord de Jean, 12/12/2026, écrit par l'API) :
  DMARC (id 5455473911) → `v=DMARC1; p=reject; sp=reject; adkim=r;
  aspf=r`. Supprimés : SRV `_imaps`, `_submission`, `_autodiscover`,
  CNAME `mail`, `smtp`, `pop3`, `imap`, `autoconfig`, `autodiscover`,
  CNAME DKIM OVH `ovhmo-selector-1/2`. Zone : 17 enregistrements.
- Reste dans la zone à nettoyer plus tard : les 3 variantes inutiles du
  TXT de vérification Google (une seule est la bonne).
- Messagerie OVH du `.fr` : plus aucun MX ne la sert ; la redirection
  `postmaster@` y reste inerte.

### Relevé medoc avant écriture — 15/12/2026 (lecture seule, API OVH)

**La zone `jugla-combustibles-medoc.fr` est désormais dans le compte de
Jean** (API en 200, elle était en 404 le 12/12). 24 enregistrements :
- NS `dns17`/`ns17` ; A racine et `www` `51.91.236.255`, AAAA racine et
  `www` `2001:41d0:301::29` ; CNAME `ftp` → racine.
- SPF (id 5452648544) `v=spf1 include:mx.ovh.com -all` ; TXT racine
  `"1|www.jugla-combustibles-medoc.fr"`, TXT `www` `"3|welcome"`.
- MX OVH (ids 5454728915 à 5454728917), SRV de messagerie
  (5454728918 à 5454728920), CNAME de messagerie (5454728922 à
  5454728929), DKIM OVH `ovhmo-selector-1/2` (5454729176, 5454729177).
- Aucun TXT Google, aucun DMARC.
Messagerie OVH medoc : 0 boîte, 1 redirection (`postmaster@`).

### Bascule mail medoc — 15/12/2026 (écrit par l'API OVH, accord de Jean)

- TXT de vérification Google `5N4eP0IP…` (id 5456193298), domaine validé
  par Jean dans la console (second domaine d'alias).
- MX OVH supprimés ; MX `1 smtp.google.com.` (id 5456195227).
- SPF (id 5452648544) → `v=spf1 include:_spf.google.com -all`.
- DMARC `_dmarc` (id 5456195229) `v=DMARC1; p=reject; sp=reject;
  adkim=r; aspf=r` directement (décision de Jean : aucun envoi depuis medoc).
- Supprimés : SRV de messagerie, CNAME `mail`, `smtp`, `pop3`, `imap`,
  `autoconfig`, `autodiscover`, DKIM OVH `ovhmo-selector-1/2`.
- DKIM Google publiée sur demande de Jean : TXT `google._domainkey`
  (id 5456195976, clé `…AxZ4341U…`).
- Vérifié en ligne chez `dns17`/`ns17` (15/12/2026) : MX, SPF, DMARC,
  TXT Google et DKIM servis.
- Déclaré par Jean le 15/12/2026 (non vérifié par Claude) : DKIM
  lancée côté Google et réception sur `contact@jugla-combustibles-medoc.fr`
  OK. Seule adresse medoc sur les supports : `contact@`.
- **Étape 2 terminée le 15/12/2026.** Page Notion « Domaines et
  messagerie » à jour.

### Incident DKIM `sarajugla.com` — 12/12/2026, résolu

En cherchant la clé du `.fr`, « Générer un nouvel enregistrement » a été
cliqué pour `sarajugla.com` : Gmail a cessé de signer en `d=sarajugla.com`
(mail de 09:51 signé `gappssmtp.com`, DMARC passé par le seul SPF).
Correctif : nouvelle clé (`…AwydHUiF…`) publiée par Jean dans la zone de
`sarajugla.com` (OVH `ns100`/`dns100`, **autre compte que celui de Jean**,
hors de portée de l'API), vue en ligne à 08:57 UTC, puis « Lancer
l'authentification ». Vérifié : mail de 09:59 `dkim=pass d=sarajugla.com
s=google`, `spf=pass`, `dmarc=pass` (p=quarantine). Leçon : dans
« Authentifier les e-mails », **vérifier le domaine sélectionné avant
tout clic** ; générer une clé sur un domaine déjà authentifié coupe sa
signature jusqu'à la publication de la nouvelle.

### Version 2 du 21/12/2026 — rupture avec l'ancienne agence (branche `claude/project-thread-jk3m4r`, en préproduction)

Demande de Jean : l'ancienne agence reproche la réutilisation de son
travail. Même architecture et mêmes sections, textes reformulés, photos
remplacées, livré en préproduction pour critique. Réponses de Jean
(21/12) : photos à trouver par Claude, **le logo appartient à la
cliente** (gardé), « fais juste une preview ».
- Relevé : les 13 photos de l'agence étaient des photos de banque
  d'images (aucune du client) ; le favicon portait « Canva, Artist :
  Poulpe Média » dans ses métadonnées (retirées).
- Hypothèses de Claude, non tranchées par Jean : design Divi conservé
  (seuls textes et photos changent) ; faits inchangés (horaires, zone,
  produits, incohérences connues comprises) ; **CGV, mentions légales et
  confidentialité non reformulées** (texte juridique propre au client ou
  modèle, à revoir avec Robert) ; medoc non concerné (redirection seule).
- Textes reformulés : accueil, bois, fioul, GNR, contact (titres,
  paragraphes, FAQ, listes, libellés du formulaire, titres et
  descriptions Google des pages accueil, fioul, contact).
- Photos : 13 photos Unsplash (licence Unsplash), icônes Lucide (ISC),
  cadre et motif redessinés ; registre dans `images/LICENCES.md`. Les
  anciennes images de `wp-content/uploads/2025/01/` sont supprimées
  (restent logo et favicon).
- Préproduction : projet Vercel `jugla-v2-preprod` (équipe LOCUS VERCEL,
  créé le 21/12/2026), protection Vercel Authentication sur **tous** les
  déploiements (production comprise), aperçu par branche ; `vercel.json`
  (noindex, type MIME des scripts `.js@ver=`). Éprouvé en local sous
  Apache : 8 pages en 200, 101 ressources, 0 hors 200, aucune erreur
  console.

### Trois nouveaux designs — 22/12/2026 (même branche, préproduction)

Retours de Jean (22/12) : la v2 et le site en ligne sont trop proches ;
trois habillages (couleurs, polices) sur la mise en page Divi ont été
faits le matin (A Braise, B Estuaire, C Atelier), puis jugés
insuffisants : « vu que tu as gardé la même arborescence et le même
design, ce n'est pas suffisant. Il faut que tu changes aussi le design.
Pareil, fais trois versions. » Les habillages sont retirés.
- Refonte en HTML/CSS propre, **sans Divi ni une ligne du code de
  l'agence**, dans `refonte/` :
  - `contenu.py` : textes de la v2 en sections typées (bandeau, produits,
    chiffres, atouts, texte + image, FAQ…), indépendants du design.
    Photos désignées par leur nom (`images/<nom>.webp`) : remplacer une
    photo = remplacer le fichier ou changer le nom ici.
  - `gabarits.py` : trois compositions différentes, chacune avec son
    en-tête, son bandeau, l'ordre et la forme de ses sections, son pied.
    A « Braise » (logo centré, bandeau coupé texte/photo, colonnes
    numérotées, alternance texte/photo, FAQ ouverte en deux colonnes) ;
    B « Estuaire » (barre fixe, photo arrondie et carte qui la chevauche,
    tuiles de chiffres, cartes, FAQ dépliable) ; C « Atelier » (menu en
    colonne fixe à gauche, titre géant sans photo, sections numérotées,
    tableaux, traits épais).
  - `commun.css`, `a.css`, `b.css`, `c.css`, `polices/` (OFL),
    `formulaire.js` (mêmes champs vers `/contact.php`, sans Divi).
  - `construire.py` : produit `dist/a/`, `dist/b/`, `dist/c/` (mêmes
    adresses de pages sous chaque préfixe), reprend des pages actuelles
    titres, descriptions, canoniques, Open Graph, JSON-LD et le texte des
    pages légales ; sélecteur de version en bas de page. Sans dépendance
    Python externe (build Vercel).
- Hypothèses de Claude, signalées à Jean : **adresses des pages
  conservées** (référencement) ; faits et pages légales inchangés ; le
  formulaire ne marche pas en préproduction (pas de PHP chez Vercel) ;
  GA4 et bandeau cookies non repris dans les maquettes.
- Jean cherche des photos réelles chez la cliente (22/12) ; en attendant,
  photos Unsplash.
- Vercel `jugla-v2-preprod` : `buildCommand` = `python3
  refonte/construire.py`, `outputDirectory` = `dist`.
- Éprouvé en local sous Apache (`dist/`) : 3 designs × 8 pages, bureau
  et mobile, aucune ressource en erreur, aucune erreur console, aucun
  débordement horizontal.

### Design B « Estuaire » en production — 22/12/2026

Décision de Jean (22/12/2026, 10:32) : « mets l'estuaire en ligne sur
ovh choix B ».
- Le site servi est désormais généré : `python3 refonte/construire.py
  --production b` écrit les 8 pages à la racine, plus `assets/`
  (`style.css`, `formulaire.js`, polices Manrope), avec un paramètre de
  version `?v=<empreinte>` contre le cache navigateur. **Toute
  modification de texte ou de style se fait dans `refonte/`, puis on
  régénère** ; ne pas éditer les `index.html` à la main.
- Métadonnées (titres, descriptions, canoniques, Open Graph, JSON-LD)
  et texte des pages légales :
  `refonte/donnees/pages.json`, extrait des anciennes pages le
  22/12/2026.
- Retirés : thème et extensions Divi/WordPress (`wp-content/themes`,
  `plugins`, `et-cache`, `wp-includes`), bandeau cookies Complianz,
  **GA4 `G-VKQ2EYQ6GJ`** (aucun cookie déposé, donc plus de bandeau ;
  hypothèse de Claude, à confirmer par Jean), ancien
  `formulaire-contact.js`, `images/cadre.png` et `motif-points.png`.
  Restaient dans `wp-content/uploads/2025/01/` (déplacés le 22/12, voir plus bas) : logo (png, webp) et
  favicon, aux mêmes adresses (JSON-LD).
- Conservés : `contact.php`, `.htaccess`, `robots.txt`, `sitemap.xml`
  (`lastmod` au 22/12/2026), adresses des 8 pages.
- `deploiement-ovh.yml` n'envoie pas `refonte/`, `vercel.json`, `dist/`.
  `verification-en-ligne.yml` contrôle `/assets/formulaire.js`.
  `verifier-site.py` échoue si une trace de Divi/WordPress, le
  sélecteur ou un `noindex` de la préproduction est servi.
- Éprouvé en local sous Apache avec le `.htaccess` : 8 pages en 200,
  41 ressources, 0 hors 200, aucune erreur console, aucun débordement
  (bureau et mobile) ; formulaire : champs vides signalés, envoi reçu
  par `contact.php` (serveur PHP local, sans configuration Gmail).
- Pages légales : reprises le 22/12/2026 (voir ci-dessous).

### Dernières reprises de l'ancien site retirées — 22/12/2026 (accord de Jean : « Go »)

Suite au relevé du 22/12 (ce qui reste en ligne que l'ancien prestataire
pourrait revendiquer) :
- FAQ bois et contact : six nouvelles questions chacune, autre angle
  (commande, livraison, paiement, rétractation, alignés sur les CGV),
  autre ordre. Aucune question de l'ancienne liste ne subsiste telle quelle.
- Pages produits : bande de « points forts » sous le bandeau retirée ;
  nouvel ordre — bois : atouts, livraison, FAQ, guide des essences,
  rognures ; fioul : atouts, comparaison bois/fioul, offre ; GNR : raisons,
  usages par métier (texte réécrit), encadré final retiré. Titres de
  section changés ; titres h1, title et descriptions conservés (SEO).
- Favicon : nouveau, créé par Claude (« J » Manrope sur fond marine) :
  `/images/favicon-32.png`, `/images/apple-touch-icon.png`, `/favicon.ico`.
- Logo déplacé dans `/images/logo-jugla.(png|webp)` ; plus aucun fichier
  sous `wp-content/`. Les anciennes adresses du logo et du favicon
  redirigent en 301 (`.htaccess`).
- Traces WordPress/Rank Math retirées des en-têtes (`pages.json`) :
  classe `rank-math-schema-pro`, dates de publication WordPress,
  `og:updated_time`, `article:*`, « Temps de lecture », robots Rank Math ;
  `og:type` = `website`. Règle `.js@ver=` du `.htaccess` retirée.
- `verifier-site.py` échoue si `wp-content`, `rank-math`, « Temps de
  lecture » ou `datePublished` est servi.

### Pages légales réécrites — 22/12/2026 (PR #11, mise en production demandée par Jean)

Demande de Jean (22/12/2026) : « modifie tout et utilise les coordonnées de
la page contact », après l'audit de Robert (skill robert-juridique).
- Mentions légales, confidentialité et CGV entièrement réécrites, dans
  `refonte/donnees/pages.json` (clé `legaux`, blocs `[balise, html]`),
  puis régénérées. Coordonnées = page contact ; le 05 56 41 01 34 est retiré.
- Accord de Jean (22/12/2026, 14:07) : « mets les nouvelles version en
  ligne dès maintenant. On corrgiera si nécessaire ». CGV comprises, sans
  attendre la validation de la cliente.
- Hypothèses de Claude, à valider : Sara Jugla directrice de la
  publication (gérante depuis le 06/08/2026 selon Pappers) ; demandes
  gardées 3 ans ; fioul et GNR annulables jusqu'au remplissage de la cuve ;
  bois rétractable 14 jours ; 20 % d'absence remplacés par le coût réel
  annoncé ; pénalités des professionnels à 3 fois le taux légal ; gasoil
  retiré (absent du site).
- **À compléter par la cliente** : coordonnées du médiateur de la
  consommation (obligatoires, L. 616-1), estimation du coût de retour du
  bois, accord sur les CGV.
- Formulaire de contact : mention d'information et lien vers la
  confidentialité. `contact.php` efface les empreintes d'IP de plus de
  24 h (durée annoncée dans la politique).
- `verifier-site.py` échoue si un ancien texte légal est servi.
- Téléphone d'OVH (09 72 10 10 07) relevé sur le forum OVHcloud, pas sur
  une page officielle.
- Le projet Vercel `jugla-v2-preprod` est supprimé ; les prochaines
  préproductions se feront sur OVH (décision de Jean du 22/12/2026).

### Réponses de la cliente reportées — 23/12/2026 (accord de Jean : « mets en ligne »)

Réponses de Sara Jugla par mail (22/12/2026) :
- Validés : annulation du fioul et du GNR jusqu'au remplissage, bois
  rétractable 14 jours avec retour aux frais du client, coût réel du second
  passage, pénalités des professionnels à 3 fois le taux légal, directrice de
  la publication, coordonnées, conservation de 3 ans.
- CGV : gasoil réintroduit (ventes occasionnelles) ; second passage = coût
  d'une livraison identique + manutention ; retour du bois = transport +
  temps de chargement, **montant estimé communiqué avant la commande** (Sara
  n'a donné aucun montant).
- Confidentialité : la gérante est seule à lire `contact@`.
- Horaires justes : lundi-vendredi, 8h30-12h et 14h-17h30. Page contact
  corrigée (elle affichait 14h30-17h00), horaires ajoutés au JSON-LD.
- FAQ bois : « formulaire » retiré des commandes à distance (les CGV disent
  que ce n'est pas une commande), frais de retour ajoutés.
- 05 56 41 01 34 : encore actif, mais non affiché (coordonnées = page contact).
- **Médiateur : adhésion en cours auprès de la Société de médiation
  professionnelle, à ne pas citer pour le moment.** Les CGV rappellent
  seulement le droit à la médiation et la liste officielle. À compléter dès
  l'adhésion.
- Demandes du formulaire : conservées dans la boîte Google Workspace de la
  cliente, rien sur OVH. Suppression à 3 ans **manuelle** (recherche Gmail
  `subject:"Demande site" older_than:3y`).

### Lot optimisation 1 du 16/12/2026 — sans le client — en production, vérifié en ligne

Demande de Jean (« lance tout ce que tu peux faire en attendant le
client »), après l'audit du 16/12/2026.
- SEO : titres réécrits (bois, GNR — 120 → 56 caractères —, mentions,
  confidentialité) ; descriptions réécrites là où elles étaient du texte
  coupé (bois, GNR, CGV, mentions, confidentialité), y compris `og:` et
  `twitter:` ; fautes corrigées (« optiimale », « Meilleur durabilité »,
  « il garantie », « Qualité supérieur », « médoc ») ; titres vides
  retirés (h3 GNR, h2 confidentialité) ; téléphone balisé en `<p
  class="jugla-tel">` au lieu d'un h2 (même rendu, style `#jugla-tel`).
- Données structurées : LocalBusiness complété (adresse, téléphone,
  e-mail, coordonnées, zone de 40 km, fondation 1953) ; horaires faux
  (7j/7 9h–17h) retirés en attendant les vrais ; nœuds `Article` et
  `SearchAction` (recherche inexistante) retirés.
- Accessibilité : zoom mobile autorisé (`user-scalable=0` retiré).
- Performance : scripts morts retirés (anti-bot Shield, qui postait
  vers `admin-ajax.php` à chaque page, aide de formulaire Divi, hooks
  et i18n WordPress, jQuery Migrate) ; 26 images en WebP (les JPEG
  restent pour `og:image` et le JSON-LD) ; image du haut préchargée sur
  5 pages ; `.htaccess` : compression, cache navigateur (HTML revalidé,
  ressources 1 mois, polices 1 an), scripts `.js@ver=…` servis en
  `application/javascript`.
- Éprouvé en local sous Apache avec le même `.htaccess` : 8 pages en
  200, 101 ressources, 0 hors 200 ; rendu identique avant/après
  (captures mobile et bureau) ; aucune erreur console ; menu mobile et
  formulaire de contact fonctionnels. Accueil mobile : 36 → 30
  requêtes, 1 957 → 1 626 Ko décompressés, avant compression gzip.
- `verifier-site.py` échoue désormais si `user-scalable=0` ou le script
  anti-bot est servi.
- **En production le 16/12/2026** (PR #8, accord de Jean). Vérification
  en ligne après déploiement (exécution
  https://github.com/Biketbok/jugla/actions/runs/49857618015 ) : 8 pages
  en 200, 101 ressources, 0 hors 200, redirections et formulaire OK,
  nouvelles règles passées. En-têtes vérifiés en ligne (exécution
  https://github.com/Biketbok/jugla/actions/runs/49858127775 ) : HTML
  et JS compressés en gzip, HTML `max-age=0`, JS et images
  `max-age=2592000`, scripts `.js@ver=…` en `application/javascript`,
  WebP en `image/webp`. `verification-en-ligne.yml` contrôle désormais
  compression et cache.

### Lot référencement du 11/12/2026 — en production, vérifié en ligne

Décision de Jean du 11/12/2026 : lancer le référencement technique ; la
Search Console attend son accès à celle du client.
- `robots.txt` (tout autorisé + adresse du sitemap) et `sitemap.xml`
  (8 pages, `lastmod` = `og:updated_time` de chaque page).
- Canonique absolue sur les 8 pages (`https://jugla-combustibles.fr/<page>/`),
  `og:url`, `og:image`, `twitter:image` et données structurées
  (JSON-LD Rank Math) passées en adresses absolues.
- Vérification en ligne du 11/12/2026 après fusion (exécution
  https://github.com/Biketbok/jugla/actions/runs/48760448440 ) :
  `robots.txt` et `sitemap.xml` en 200, canoniques absolues servies,
  8 pages sur 8 en 200, 105 ressources, 0 hors 200.

### Audit du 11/12/2026 (lecture seule) — écarts avant l'étape 2

Comparaison avec un ancien plan, et vérification en ligne par le
workflow élargi (exécution
https://github.com/Biketbok/jugla/actions/runs/48758763008 ).

- **Fait et vérifié** : `http://` et `www` des deux domaines →
  `https://jugla-combustibles.fr/…` en 301, page par page (16 cas sur
  16) ; 8 pages sur 8 en 200, 105 ressources, 0 hors 200.
- **SSL** : Let's Encrypt valide sur les 4 noms. Échéances 10/03/2027
  (`.fr`, `www`) et 09/03/2027 (medoc, `www`), renouvellement auto OVH.
- **Vercel** : `https://jugla.vercel.app/` était public (200), copie
  intégrale indexable. Neutralisé le jour même (noindex), puis projet
  supprimé sur décision de Jean.
- **Sitemap / robots** : absents (`/robots.txt`, `/sitemap.xml` en 404).
- **Canoniques** : les 8 pages portent `<link rel="canonical"
  href="index.html">` (relatif, hérité de la copie) au lieu de l'adresse
  absolue `https://jugla-combustibles.fr/<page>/`. `og:url` relatif.
- **Search Console** : rien au plan. Les pages portent une balise
  `google-site-verification` héritée du WordPress (propriétaire du
  compte Google inconnu) et un GA4 `G-VKQ2EYQ6GJ` (propriétaire
  inconnu). Changement d'adresse medoc → `.fr` : exige les deux
  propriétés vérifiées dans le même compte ; pour medoc, une exception
  au `.htaccess` de `juglacz` (fichier de vérification) ou la zone DNS.
- **SEO de contenu** : descriptions des CGV et mentions légales
  tronquées depuis le texte de page ; reste à juger page par page.

### Relevé de l'existant du 10/12/2026 (lecture seule)

**DNS public** (la zone n'est pas lisible par l'API, voir plus bas)
- NS : `dns17.ovh.net` / `ns17.ovh.net`.
- A racine et `www` : `51.91.236.255` (= `cluster129.hosting.ovh.net`).
  AAAA racine : `2001:41d0:301::29`.
- TXT racine : `v=spf1 include:mx.ovh.com -all`,
  `1|www.jugla-combustibles-medoc.fr`. TXT `www` : `3|welcome`.
- MX : `mx1` (1), `mx2` (5), `mx3` (100) `.mail.ovh.net`.
  DMARC : absent. DKIM : non relevée.
- Avant la mise en ligne, le domaine servait la page OVH « Site en
  construction » : le site était **hors ligne**.

**Hébergement** `juglacz.cluster129.hosting.ovh.net`
- Offre `hosting-free-100m` (gratuite, 100 Mo ; le site fait ~10 Mo).
  FTP simple uniquement : le serveur refuse `AUTH TLS`.
- Un site : dossier `www`. Domaines rattachés : racine et `www`
  (SSL Let's Encrypt `ACTIVE`, sans CDN ni pare-feu), plus le nom
  technique `juglacz.cluster129…`.
- PHP, bases, login FTP : non exposés par le connecteur OVH_JEAN
  (pas d'accès `/hosting/web` ni `/services`).

**Messagerie OVH** `jugla-combustibles-medoc.fr`
- 0 boîte, 0 liste, 0 répondeur.
- 1 redirection : `postmaster@` → `contact@sarajugla.com`.

**Zone DNS** : toujours absente du compte de Jean (`/domain/zone` ne la
liste pas, enregistrements en 404). Décision du 10/12/2026 : ne pas y
toucher pour l'étape 1 (aucune écriture DNS nécessaire) ; récupérer son
contact technique avant l'étape 2 (MX).

**`jugla-combustibles.fr`** (relevé du 10/12/2026)
- NS `dns17` / `ns17.ovh.net` ; A racine et `www` `51.91.236.255`,
  AAAA `2001:41d0:301::29` ; TXT `v=spf1 include:mx.ovh.com -all` ;
  MX `mx1/mx2/mx3.mail.ovh.net` ; DMARC absent.
- Hébergement `juglacf.cluster129.hosting.ovh.net`, offre
  `hosting-free-100m`, racine et `www` rattachés, SSL `ACTIVE`.
- Messagerie OVH : 0 boîte, 1 redirection `postmaster@` →
  `contact@sarajugla.com`.
- Domaine (bureau d'enregistrement) hors du compte de Jean ; zone DNS
  absente du compte.

### Non fonctionnel dans la copie statique

- Formulaire de contact (postait vers `/wp-admin/admin-ajax.php`) :
  remplacé à l'étape 3 par `/contact.php`.
- Anti-bot Shield, API WordPress (`wp-json`), préférences du bandeau
  cookies Complianz côté serveur.

## Plan — étapes à venir (une étape = une conversation)

### Étape 0 — Débloquer l'accès — fait le 10/12/2026, sauf la zone DNS

- Domaine et hébergement récupérés.
- Reste : contact technique de la zone DNS, à obtenir avant l'étape 2
  (procédure « Changer les contacts » OVH, validée par le client).

### Étape 1 — Site sur l'hébergement OVH + domaine — faite le 10/12/2026

Site principal en ligne et vérifié sur `jugla-combustibles.fr`, medoc
redirigé en 301. Points 2 à 5
ci-dessous valent désormais pour `jugla-combustibles.fr` (hébergement
`juglacf`), medoc n'étant plus qu'une redirection.


1. Inventaire de l'hébergement (FTP, PHP, SSL, multisite, bases) et de
   la messagerie OVH existante (boîtes, redirections) — lecture seule.
2. Sauvegarde complète de l'ancien WordPress (fichiers + base SQL)
   avant toute écriture, rangée hors du repo.
3. Déploiement de la copie statique dans le dossier racine de
   l'hébergement, par une GitHub Action SFTP/FTP déclenchée sur `main`
   (identifiants en secrets GitHub, jamais dans le code).
4. Domaine : `jugla-combustibles-medoc.fr` et `www` pointés sur
   l'hébergement, redirection `www` → racine (ou l'inverse, au choix
   de l'ancien site), certificat SSL Let's Encrypt actif, HTTPS forcé.
5. Vérification : les 8 pages, images, liens, en HTTPS, sans 404.
6. Vercel : projet `jugla` supprimé (décision de Jean du 11/12/2026). Il ne porte jamais le domaine.

### Étape 2 — E-mails sur Google Workspace

1. Inventaire des boîtes OVH existantes et de leur usage réel.
2. Ajout de `jugla-combustibles.fr` comme **domaine d'alias** dans le
   Google Workspace du client, administré par `contact@sarajugla.com`
   (décision de Jean du 12/12/2026), vérification TXT. Chaque
   utilisateur reçoit l'adresse `@jugla-combustibles.fr` ;
   `contact@jugla-combustibles.fr` arrive dans `contact@sarajugla.com`.
3. Migration des messages existants (outil de migration Google) avant
   la bascule des MX.
4. Bascule MX vers Google, SPF `v=spf1 include:_spf.google.com -all`,
   clé DKIM Google propre au domaine (`google._domainkey`),
   DMARC `p=quarantine` puis `reject` après contrôle.
5. Désactivation de la messagerie OVH une fois la bascule vérifiée.
6. **Medoc en second domaine d'alias** (décision de Jean du 12/12/2026 :
   aucune adresse medoc utilisée à l'envoi, mais des documents pub la
   citent, donc elle doit recevoir). MX Google, SPF
   `v=spf1 include:_spf.google.com -all`, DMARC ; aucun envoi depuis
   medoc. **Bloqué** : la zone medoc est servie par OVH
   (`dns17`/`ns17`, SOA série 2096807361, MX et SPF OVH, relevé public
   du 12/12/2026 par le workflow de vérification) mais appartient à un
   autre compte OVH ; elle est absente de celui de Jean (404), alors que
   le domaine y est. Ne jamais créer une zone de remplacement.
   **Débloqué le 15/12/2026** : zone visible dans le compte de Jean ; bascule faite le même jour (voir plus haut).

### Étape 3 — Formulaire de contact

1. Recenser les champs du formulaire Divi de
   `/contactez-jugla-combustibles-energie/`.
2. Envoi par un script PHP sur l'hébergement OVH (`/contact.php`), via
   **l'API Gmail du Workspace client** (décision de Jean du 12/12/2026,
   Resend écarté) : expéditeur `contact@jugla-combustibles.fr`, alias
   « Envoyer en tant que » de `contact@sarajugla.com`. Authentification
   recommandée : client OAuth d'une app Google Cloud « interne », jeton
   d'actualisation de `contact@sarajugla.com`, portée `gmail.send`
   seule (pas de délégation au niveau du domaine : sa clé permettrait
   d'écrire au nom de tout le Workspace). Jeton hors du repo (fichier
   de config déposé sur l'hébergement, ignoré par Git). Le jeton saute
   si le mot de passe de la boîte change : prévoir la détection.
   **Prérequis vérifié le 12/12/2026** (accord de Jean, fichier PHP
   temporaire au nom aléatoire déposé dans `juglacf` `www/`, appelé puis
   supprimé, exécution
   https://github.com/Biketbok/jugla/actions/runs/48952181089 ) :
   PHP 8.4.28, curl et openssl présents, appels HTTPS sortants vers
   `oauth2.googleapis.com` (400 attendu) et `gmail.googleapis.com`
   (404) aboutis. Le workflow de test est retiré.
   Fait côté Google (Jean, 12/12/2026) : projet Cloud
   `jugla-formulaire`, API Gmail, app interne « Formulaire Jugla »,
   client OAuth Web (redirection OAuth Playground). Secrets GitHub
   `GMAIL_CLIENT_ID`, `GMAIL_CLIENT_SECRET`, puis `GMAIL_REFRESH_TOKEN`
   (portée `gmail.send`).
   **Jeton vérifié le 12/12/2026** par `.github/workflows/test-jeton-gmail.yml`
   (échange du jeton d'actualisation, aucun envoi, rien d'affiché) :
   accès obtenu, portée `gmail.send` seule (exécution
   https://github.com/Biketbok/jugla/actions/runs/48956404563 ).
   Secret client attendu en `GOCSPX-…` : le contrôle le vérifie.
3. Anti-spam : champ piège + limitation par IP. Reply-To = visiteur.
4. Remplacer l'envoi Divi par un script JS qui poste vers
   `/contact.php` avec les mêmes messages succès / erreur.
5. Essai réel de bout en bout, mail reçu dans la boîte Google du client.

**Fait le 12/12/2026.** **Réalisé le 12/12/2026 (branche `claude/project-thread-nxh687`)** —
demande de Jean : les messages partent de `contact@jugla-combustibles.fr`
et arrivent sur `contact@jugla-combustibles.fr`.
- Champs Divi recensés : nom et prénom, e-mail, combustible (Bois,
  Fioul, Gazole), téléphone, message — tous obligatoires.
- `contact.php` (racine de `www/`) : validation, envoi par l'API Gmail
  (`users/me/messages/send`, jeton d'accès mis en cache ~55 min dans
  `formulaire/jeton.json`). From « Site Jugla Combustibles »
  `<contact@jugla-combustibles.fr>`, To `contact@jugla-combustibles.fr`,
  Reply-To = visiteur (en-têtes nettoyés, adresse validée). Objet
  « Demande site — <combustible> — <nom> ». Réponse JSON.
- Anti-spam : champ piège `site_web` hors écran, délai minimal de 3 s
  depuis le chargement de la page (horodatage posé par le JS ; sans JS
  = robot), 5 envois par IP et par heure (empreinte SHA-256 de l'IP dans
  `formulaire/limites/`). Un robot reçoit un faux succès.
- Échec technique (config absente, jeton refusé, Gmail en erreur) : le
  visiteur voit « appelez-nous au 06 37 44 78 03 », et une ligne sans
  donnée personnelle part dans `formulaire/erreurs.log`.
- `formulaire-contact.js` (chargé par la seule page contact) : écoute
  `submit` en phase de capture, ce qui court-circuite le gestionnaire
  Divi ; mêmes messages et même mise en forme que Divi.
- **Secrets** : le déploiement (`deploiement-ovh.yml`, sur `main`) écrit
  `formulaire/config.php` à partir des secrets `GMAIL_*`, dans
  `juglacf` **hors de `www/`** (jamais servi), après contrôle que le login
  FTP est bien `juglacf`. Sur `claude/**` : fichier généré et contrôlé,
  non envoyé. `formulaire/` et `config.php` sont dans `.gitignore`.
- **Alerte** : `surveillance-formulaire.yml`, chaque jour à 06:17 UTC —
  échange du jeton Gmail, présence de `formulaire/config.php`, et lecture
  de `formulaire/erreurs.log` (rouge s'il y a un échec en 26 h). Une
  exécution rouge déclenche le mail d'échec de GitHub à Jean (auteur
  des exécutions : `Biketbok`). L'échange quotidien garde aussi le jeton
  actif (un jeton inutilisé six mois expire).
- `verification-en-ligne.yml` contrôle en plus : `contact.php` exécuté
  (GET → 405 JSON), script présent sur la page contact, `config.php`
  jamais servi.
- Éprouvé en local (PHP 8.3, faux serveur Google) : envoi, MIME et
  en-têtes encodés, champ piège, e-mail invalide, échec du jeton →
  journal + message avec le téléphone ; dans Chromium : champs vides
  signalés à la manière de Divi, envoi, formulaire remplacé par le
  message de succès.
- **Mis en production le 12/12/2026** (PR #4, accord de Jean). Vérifié
  en ligne : `contact.php` exécuté, `formulaire/config.php` déposé hors
  `www/` et non servi. **Mais premier essai réel en échec** (Jean à
  10:29, essai automatique `essai-formulaire.yml`) : Gmail répond
  `403 PERMISSION_DENIED — Gmail API has not been used in project
  94212487209 before or it is disabled`. Le jeton s'échange (portée
  `gmail.send`), mais l'API Gmail n'est pas activée dans le projet
  Cloud qui porte le client OAuth. Correctif côté Google (Jean) :
  activer l'API Gmail dans ce projet. Détecté par le journal
  `formulaire/erreurs.log`, lu par la surveillance : la chaîne d'alerte
  a fonctionné dès le premier échec.
- Retour de Jean (10:29) : texte saisi illisible (blanc sur blanc
  translucide, gris foncé au focus, sur photo). Correctif : champs sur
  fond sombre, texte blanc aussi au focus (`<style id="jugla-formulaire">`
  de la page contact) ; champ piège sans libellé visible au copier-coller.
- API Gmail activée par Jean (12/12/2026, 10:34). PR #5 en production.
  **Essai réel en ligne réussi** à 10:35 (`essai-formulaire.yml`) :
  `contact.php` → Gmail 200, `{"ok":true}`.
- **Réception confirmée par Jean** (12/12/2026, 11:13) : les messages
  du formulaire arrivent en boîte de réception de
  `contact@jugla-combustibles.fr`. **Étape 3 terminée.**
- Reste : **Jean régénère le jeton d'actualisation** (passé en clair
  dans une conversation le 12/12/2026) et remplace le secret
  `GMAIL_REFRESH_TOKEN` ; ensuite un push sur `main` (ou une relance du
  déploiement) réécrit `formulaire/config.php`, puis essai réel par
  `essai-formulaire.yml` (push de ce fichier sur une branche `claude/**`).

### Étape 4 — Clôture

- Inventaire Linus « Domaines et messagerie » mis à jour (domaine,
  messagerie Google, expéditeur Resend).
- Ce fichier passé à l'état « en production ».

## Socle — règles de conduite

- Push libre sur toute branche autre que `main`.
- Push sur `main` : jamais sans accord explicite de Jean (production).
- `git push --force` : jamais.
- Aucun secret dans le repo (FTP, Resend, SMTP) : secrets GitHub,
  fichier serveur ignoré par Git, ou formulaire de saisie sécurisé.
- Toute écriture DNS / hébergement / messagerie est précédée d'un
  relevé de l'existant, consigné ici.
- Jean ne lance aucune commande : Claude agit, ou décrit un geste dans
  un tableau de bord (lien direct + une phrase).
- Ne jamais annoncer « ça marche » sans l'avoir vérifié en ligne.
