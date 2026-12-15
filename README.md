# BODIES Bali

Le site statique se trouve dans `dist/`. Il ne demande aucune dépendance pour fonctionner. Les pages sont générées par un petit script Python (`tools/`), mais le résultat est du HTML classique, prêt à publier.

## Ce qui a changé (refonte SEO)

La page d'accueil garde exactement son design et toutes ses sections. Chaque section existe maintenant aussi comme page dédiée, en anglais et en français.

| Section de l'accueil | Page EN | Page FR |
|---|---|---|
| Accueil | `/` | `/fr/` |
| Treatments | `/treatments/` | `/fr/soins/` |
| Lymphatic Slimming | `/treatments/lymphatic-slimming/` | `/fr/soins/lymphatic-slimming/` |
| Lymphatic Harmony | `/treatments/lymphatic-harmony/` | `/fr/soins/lymphatic-harmony/` |
| Madero Therapy | `/treatments/madero-therapy/` | `/fr/soins/madero-therapy/` |
| Glute Sculpt | `/treatments/glute-sculpt/` | `/fr/soins/glute-sculpt/` |
| Packages | `/packages/` | `/fr/forfaits/` |
| FAQ | `/faq/` | `/fr/faq/` |
| The studio + Reviews | `/studio/` | `/fr/studio/` |
| Visit us | `/visit/` | `/fr/nous-trouver/` |

Autres changements :

- Le contenu (textes, prix, FAQ) est écrit en HTML dans chaque page, donc lisible par Google sans JavaScript.
- Chaque page a son title, sa meta description, son canonical, ses balises hreflang EN/FR et ses données structurées (entreprise, services, fil d'Ariane, FAQ).
- La navigation de l'accueil pointe vers les pages dédiées. Le sélecteur EN/FR de l'accueil change d'URL (`/` ↔ `/fr/`). L'indonésien et le russe restent disponibles sur l'accueil, en JavaScript.
- Nouveaux fichiers : `sitemap.xml`, `robots.txt`, `llms.txt`, `pages.css`, `nav.js`, `assets/og-bodies.jpg` (image de partage 1200×630 hébergée sur ton domaine).
- `app.js` a été modifié à quelques endroits (langue de départ, chemin des images, changement EN/FR, entrée « Packages » du menu, questions FAQ ajoutées en EN ou en FR).

## Prévisualiser en local

```sh
python3 -m http.server 8000 --directory dist
```

Ouvre http://localhost:8000/. Le serveur Python affiche sa propre page d'erreur pour les URLs inconnues.

## Modifier un texte, un prix ou les horaires

`dist/app.js` et toutes les pages `index.html` sont **générés**. Si tu les modifies à la main, la prochaine génération écrasera tes changements. Les sources sont ici :

- Textes et prix des soins, FAQ, traductions : `tools/src/app.original.js`
- Prix des forfaits : `tools/lib.py` (`PACKAGE_PRICES`) **et** `tools/src/app.original.js` (fonction des forfaits)
- Horaires : `tools/src/index.original.html` (EN), `tools/src/app.original.js` (FR) et `tools/lib.py` (données structurées)
- Contenu des pages dédiées : `tools/pages.py`

Pour régénérer après une modification (Node.js et Python 3 requis) :

```sh
node tools/extract.js && python3 tools/build_pages.py
```

## Publier

Il faut que l'hébergeur serve de vrais fichiers `robots.txt`, `sitemap.xml` et `llms.txt`, une vraie page 404 (code HTTP 404) pour les URLs inconnues, et un dossier = une URL (`/faq/` sert `faq/index.html`).

**Cloudflare Pages** : Framework preset « None », build command vide, output directory `dist`. Teste d'abord sur l'adresse `pages.dev` : `/faq/` doit afficher la FAQ, `/nimportequoi` doit afficher `404.html` avec le statut 404.

**ChatGPT Sites** : je n'ai pas pu vérifier s'il accepte un dossier complet. Si c'est le cas, demande-lui de remplacer le site par le contenu de `dist/` en gardant l'arborescence, de servir `robots.txt`, `sitemap.xml` et `llms.txt` tels quels, de renvoyer un vrai 404 pour les URLs inconnues, et de rediriger l'ancienne adresse `*.chatgpt.site` vers `https://bodiesbali.com` en 301. Sinon, Cloudflare Pages donne le contrôle nécessaire.

## Après la mise en ligne

1. Vérifie `https://bodiesbali.com/robots.txt`, `/sitemap.xml` et une URL inexistante (404 attendu).
2. Dans Google Search Console, envoie `https://bodiesbali.com/sitemap.xml` et demande l'indexation des pages principales.
3. Teste une page avec l'outil « Test des résultats enrichis » de Google pour valider les données structurées.
4. Vérifie que la fiche Google Business Profile affiche la même adresse, les mêmes horaires et un lien vers la page d'accueil.
