# AMMGROUP Signature — site institutionnel + PWA

## Contenu inclus

- 9 pages HTML réellement générées : accueil, groupe, PDG, activités, réalisations, partenariats, engagements, contact, merci.
- Responsive ordinateur/tablette/mobile, navigation mobile, animations accessibles, portfolio avec filtres.
- Logo et photos réels fournis, optimisés en WebP. **Aucune image de groupe scolaire montrant des mineurs n'est incluse dans le dossier public.**
- PWA installable sur Android/iOS compatible via navigateur (pas un APK natif), cache hors connexion pour pages déjà consultées.
- SEO : titres et descriptions propres à chaque page, données structurées Organization/Person, sitemap automatique quand un domaine public est défini.
- Formulaire HTML statique compatible **Netlify Forms** après activation de la détection de formulaire dans le tableau de bord Netlify.
- Aucune dépendance JavaScript à installer, aucun backend à mettre en place pour l'affichage du site.

## Publier immédiatement

Le dossier `dist/` est déjà compilé. Cette version inclut trois vidéos légères de braise et une réalisation « Le Monde d’Arielle ». Voir `DEPLOIEMENT_DEMAIN.md` et `NOUVEAUTES-V2.md`.

## Modifier le site

1. Éditer `config.json` (nom officiel, URL, e-mail, téléphone, réseaux). Ne pas renseigner de faux contacts.
2. Éditer `src/templates/*.html` pour les textes et les pages.
3. Changer ou ajouter des photos sous `src/assets/img/`.
4. Installer `pip install -r requirements.txt` si nécessaire.
5. Exécuter `python build.py`. Le dossier `dist/` est régénéré intégralement.
6. Re-publier le contenu de `dist/`.

## Prévisualiser localement

Depuis la racine du projet :

```sh
python -m http.server 8080 --directory dist
```

Puis ouvrir `http://localhost:8080`.

**Ne pas ouvrir `index.html` directement via file://** : les chemins du site sont prévus pour un serveur web.

## Important sur le formulaire

Pour que le formulaire fonctionne, mettre en ligne sur Netlify, activer `Forms > Enable form detection` et redéployer si nécessaire. Vérifier le formulaire de test dans le tableau de bord Netlify. Sur Apache, Firebase Hosting ou tout autre hébergeur statique, prévoir une API de formulaire ou un service externe : le formulaire HTML seul n'enverra aucun message.

## Important sur le domaine et Google

Tant que `site_url` est vide, aucun domaine n'est supposé : `sitemap.xml` et les balises canonical/og:url ne sont donc pas générés. Dès que le domaine HTTPS définitif est connu, renseigner `site_url` puis relancer `python build.py` avant de mettre à jour le site.

## Confidentialité / droits

Vérifier le droit d'utilisation des photographies de la PDG et des supports de projets; confirmer les autorisations avant publication de photos d'élèves. Ajouter une politique de confidentialité adaptée au traitement réel des messages et au prestataire choisi avant un lancement commercial complet. Pas de trackers publicitaires intégrés par défaut.
