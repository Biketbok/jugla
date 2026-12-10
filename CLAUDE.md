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

## État au 10/12/2026

### Fait

- Copie statique fidèle, liens rendus relatifs / racine (`/…`).
- Déployée sur Vercel : projet `jugla`, équipe LOCUS VERCEL,
  https://jugla.vercel.app (déploiement auto à chaque push sur `main`).
- Domaine `jugla-combustibles-medoc.fr` et hébergement web
  `juglacz.cluster129.hosting.ovh.net` récupérés dans le compte OVH de
  Jean (compte LOCUS, visibles par l'API OVH le 09/12/2026).

### Relevé DNS public du 09/12/2026

- NS : `dns17.ovh.net` / `ns17.ovh.net` → on agit côté OVH.
- A racine : `51.91.236.255` (hébergement OVH, ancien WordPress).
- `www` : présent (TXT `1|www…` de l'hébergement OVH).
- MX : `mx1/mx2/mx3.mail.ovh.net` → messagerie OVH active, des boîtes
  du client existent peut-être encore : ne rien couper sans inventaire.
- SPF : `v=spf1 include:mx.ovh.com -all`. DKIM : non relevée.
  DMARC : absent.

### Accès OVH au 10/12/2026 (relevé API)

- Domaine : contact technique = `lj16335-ovh` (Jean) — changement
  validé. Contacts admin et facturation : `js276443-ovh` (inchangés).
  Offre gold, renouvellement auto, expiration 20/12/2027.
- Hébergement `juglacz.cluster129.hosting.ovh.net` : visible et
  `READY` dans le compte de Jean.
- **Zone DNS : toujours absente du compte** (`/domain/zone` ne la
  liste pas, lecture des enregistrements en 404). Le service « zone
  DNS » est distinct du domaine : son contact technique reste à
  récupérer, ou une zone neuve est à créer dans le compte de Jean
  (copie à l'identique de l'existant relevé en public, puis bascule
  des NS). À trancher au début de l'étape 1.

### Non fonctionnel dans la copie statique

- Formulaire de contact (postait vers `/wp-admin/admin-ajax.php`).
- Anti-bot Shield, API WordPress (`wp-json`), préférences du bandeau
  cookies Complianz côté serveur.

## Plan — étapes à venir (une étape = une conversation)

### Étape 0 — Débloquer l'accès — fait le 10/12/2026, sauf la zone DNS

- Domaine et hébergement récupérés (contact technique Jean).
- Reste : la zone DNS (voir « Accès OVH » ci-dessus), traitée en
  ouverture de l'étape 1.

### Étape 1 — Site sur l'hébergement OVH + domaine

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
