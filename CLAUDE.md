# CLAUDE.md — Jugla Combustibles (site client)

Généré le 09/12/2026 — méthode : skill Linus (socle technique).
Ce fichier porte l'état du projet. Il se met à jour au fil des décisions.

## Le projet

- Client : Ets JUGLA (Jugla Combustibles, Lesparre-Médoc) — bois de
  chauffage, fioul domestique, gazole non routier.
- Site : copie statique à l'identique (HTML/CSS/JS/images) de l'ancien
  WordPress/Divi `jugla-combustibles-medoc.fr`, réalisée le 17/11/2026
  avec l'accord du client. 8 pages, 11 Mo, aucun build.
- Repo : `Biketbok/jugla` (privé), branche `main` = production.

## État au 10/12/2026 (étape 1 en cours)

### Fait

- Copie statique fidèle, liens rendus relatifs / racine (`/…`).
- Vercel : projet `jugla`, équipe LOCUS VERCEL, https://jugla.vercel.app,
  déploiement auto à chaque push. **Gardé comme préproduction**
  (décision de Jean du 10/12/2026). Il ne porte jamais le domaine.
- Domaine `jugla-combustibles-medoc.fr` et hébergement
  `juglacz.cluster129.hosting.ovh.net` dans le compte OVH de Jean
  (contact technique du domaine = `lj16335-ovh`, accès FTP de
  l'hébergement ouvert chez Jean, transfert validé par le client).
- Sauvegarde de l'hébergement avant toute écriture : 10/12/2026,
  artefact GitHub Actions privé `sauvegarde-ovh-juglacz-20261210-1626`
  (90 jours), exécution
  https://github.com/Biketbok/jugla/actions/runs/48592673231 .
  Contenu : 4 fichiers, 24 Ko — `.bash_*`, `.ovhconfig`,
  `www/index.html` (page OVH « Site en construction »).
  **Il n'y a plus de WordPress sur cet hébergement** : rien d'autre à
  sauvegarder, aucune base visible.
- Déploiement : `.github/workflows/deploiement-ovh.yml` (FTP simple vers
  `www/`, réel sur `main`, essai à blanc sur `claude/**` — essai vert le
  10/12/2026). Sauvegarde relançable : `sauvegarde-ovh.yml`
  (manuelle). Secrets GitHub posés : `FTP_SERVER`, `FTP_USERNAME`,
  `FTP_PASSWORD`.
- `.htaccess` : `www` → racine en 301, HTTP → HTTPS (méthode OVH par
  `SERVER_PORT`), `Options -Indexes`.

### À vérifier après le premier push sur `main`

- Les 8 pages, images et liens en HTTPS sur le domaine, sans 404.
- Redirections `http://` et `www` → `https://jugla-combustibles-medoc.fr/`.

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

**Hors périmètre, à traiter plus tard** : `jugla-combustibles.fr`
(mêmes NS, MX OVH, hébergement gratuit `juglacf.cluster129…`) — à
rediriger vers `-medoc.fr`.

### Non fonctionnel dans la copie statique

- Formulaire de contact (postait vers `/wp-admin/admin-ajax.php`).
- Anti-bot Shield, API WordPress (`wp-json`), préférences du bandeau
  cookies Complianz côté serveur.

## Plan — étapes à venir (une étape = une conversation)

### Étape 0 — Débloquer l'accès — fait le 10/12/2026, sauf la zone DNS

- Domaine et hébergement récupérés.
- Reste : contact technique de la zone DNS, à obtenir avant l'étape 2
  (procédure « Changer les contacts » OVH, validée par le client).

### Étape 1 — Site sur l'hébergement OVH + domaine — en cours (10/12/2026)

Points 1 à 4 faits (voir « État »), points 5 et 6 : vérification en
ligne après le push sur `main`.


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
6. Vercel : projet `jugla` gardé comme préproduction, ou supprimé
   (décision de Jean). Il ne porte jamais le domaine.

### Étape 2 — E-mails sur Google Workspace

1. Inventaire des boîtes OVH existantes et de leur usage réel.
2. Ajout du domaine dans le Google Workspace retenu (celui du client
   ou celui de Jean — à trancher), vérification TXT, création des
   boîtes et alias.
3. Migration des messages existants (outil de migration Google) avant
   la bascule des MX.
4. Bascule MX vers Google, SPF `v=spf1 include:_spf.google.com -all`,
   clé DKIM Google propre au domaine (`google._domainkey`),
   DMARC `p=quarantine` puis `reject` après contrôle.
5. Désactivation de la messagerie OVH une fois la bascule vérifiée.

### Étape 3 — Formulaire de contact

1. Recenser les champs du formulaire Divi de
   `/contactez-jugla-combustibles-energie/`.
2. Envoi par un script PHP sur l'hébergement OVH (`/contact.php`), via
   l'API Resend avec un domaine d'envoi vérifié pour Jugla
   (sous-domaine dédié, enregistrements DKIM/SPF Resend), ou à défaut
   via SMTP Google Workspace. Clé hors du repo (fichier de config
   déposé sur l'hébergement, ignoré par Git).
3. Anti-spam : champ piège + limitation par IP. Reply-To = visiteur.
4. Remplacer l'envoi Divi par un script JS qui poste vers
   `/contact.php` avec les mêmes messages succès / erreur.
5. Essai réel de bout en bout, mail reçu dans la boîte Google du client.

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
