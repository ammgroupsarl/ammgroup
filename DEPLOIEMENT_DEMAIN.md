# Mise en ligne d'AMMGROUP Signature — 26 novembre 2026

## Option A : Netlify Drop (publication immédiate)

1. Vérifier les derniers textes, l'orthographe officielle de la PDG et les droits sur les photos.
2. Sur ordinateur, extraire l'archive du site. Repérer le dossier `dist/`.
3. Ouvrir https://app.netlify.com/drop et déposer **le dossier `dist/` ou son ZIP de déploiement**.
4. Tester les pages `/`, `/notre-pdg/`, `/nos-activites/`, `/realisations/`, `/partenariats/`, `/engagements/` et `/contact/`. Vérifier les trois vidéos Makala et le filtre « Jeux ».
5. Dans Netlify, activer **Forms > Enable form detection** pour recevoir les demandes et redéployer `dist/` si le formulaire n'est pas détecté. Tester un envoi et activer les notifications e-mail sous Configuration > Notifications.
6. Lorsque le domaine officiel est connu, le connecter dans la configuration du site Netlify, activer/vérifier le HTTPS, puis renseigner `site_url` dans `config.json`.
7. Régénérer `dist/` avec `python build.py` pour obtenir les canonical, Open Graph et le sitemap ; republier `dist/`.
8. Ajouter le site à Google Search Console, vérifier le domaine et envoyer `/sitemap.xml`.

## Option B : VPS Apache (si l'hébergement existe déjà)

- Transférer tout le contenu de `dist/` vers le DocumentRoot du nouveau site (ex. `/var/www/ammgroup-site/`).
- Configurer un VirtualHost HTTP/HTTPS avec `DirectoryIndex index.html` et `AllowOverride None` ; activer SSL (Certbot) et les règles HTTPS appropriées.
- Pour la navigation des sous-pages, les répertoires contiennent déjà leur propre `index.html`, aucune SPA rewrite n'est nécessaire.
- Le formulaire `data-netlify` **ne fonctionne pas sous Apache** : ajouter une API (Node, PHP, etc.) ou utiliser un prestataire de formulaires avant d'activer l'envoi.

## Option C : essai local

```sh
cd AMMGROUP-Signature-2026
python -m http.server 8080 --directory dist
```

Ouvrir `http://localhost:8080`.

## Prévol publication

- [ ] Formulation du partenariat Wadoria validée
- [ ] Attribution du jeu Le Monde d’Arielle validée
- [ ] Nom exact de la PDG validé
- [ ] Dénomination du collège validée
- [ ] Domaine et contact officiels ajoutés
- [ ] Autorisation de publier les photos approuvée
- [ ] Test réel du formulaire effectué après déploiement Netlify
- [ ] Application liée aux déchets correctement décrite
- [ ] Liens sociaux authentiques renseignés
- [ ] Test smartphone et tablette effectué
- [ ] SEO et Search Console configurés une fois le domaine défini

**PWA :** installation possible depuis les navigateurs compatibles après publication HTTPS, ce n'est pas une application mobile native distribuée sur le Play Store.
