# Jugla Combustibles – copie statique

Copie statique à l'identique du site https://jugla-combustibles-medoc.fr/
(WordPress / Divi), réalisée le 17/11/2026 avec l'accord du client.

- Toutes les pages, images, CSS, JS et polices sont en local.
- Les liens internes sont relatifs ou en chemin racine (`/...`) :
  à servir à la racine d'un domaine (Vercel, Netlify, GitHub Pages avec domaine).
- Non fonctionnel en statique : formulaire de contact (admin-ajax.php),
  anti-bot Shield, API WordPress (wp-json).

Test local :

    python3 -m http.server 8000
