# bodiesbali
Madero &amp; Massage

Le site statique se trouve dans `dist/`. Le dossier contient le HTML, le CSS, le JavaScript et les médias. Il ne faut installer aucune dépendance pour le lancer.

## Prévisualiser en local

Passe le dossier `dist` à un serveur statique local.

```sh
python3 -m http.server 8000 --directory dist
```

Ouvre ensuite http://localhost:8000/. Le serveur Python affiche sa propre page d’erreur pour les chemins inconnus.

## Importer dans GitHub et publier sur Cloudflare Pages

1. Décompresse l’archive puis ajoute `README.md` et le dossier `dist/` à la racine du dépôt GitHub.
2. Dans Cloudflare Pages, connecte le dépôt. Utilise les réglages suivants.
   - Framework preset — None
   - Build command — laisser vide
   - Build output directory — `dist`
3. Teste d’abord l’accueil et une URL inexistante sur l’adresse `pages.dev`. La page `dist/404.html` doit s’afficher avec le statut 404.
4. Si tu migres le domaine de production, configure `bodiesbali.com` dans les domaines personnalisés du projet Pages après ces tests. Les réglages du domaine et les éventuelles routes Workers du site en production se gèrent séparément.
