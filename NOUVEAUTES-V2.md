# AMMGROUP Signature — version V2 (25 novembre 2026)

## Ajouts de cette version

- **Le Monde d’Arielle** : nouvelle réalisation numérique dans le portfolio, avec visuel du jeu et deux photographies de démonstration ; mention dans la biographie d'Arielle Mulobe Manga Manga.
- **AMMGROUP Digital** : description élargie des services proposés (sites vitrines, invitations numériques, QR codes, identité visuelle, supports publicitaires, contenus, applications, jeux).
- **Wadoria** : page `/partenariats/` et lien public vers `https://wadoria.com`. **AMMGROUP n'est pas propriétaire de Wadoria.** Le partenariat doit être présenté conformément aux accords réels.
- **AMMGROUP Makala** : photographie supplémentaire de sacs de braise, trois vidéos compressées avec lecteurs manuels et affichettes ; emplacement réservé aux futures photos de livraison.
- **Optimisations** : versions WebP des images, MP4 compressés, cache PWA V2, filtres de portfolio mis à jour.

## Mise à jour locale et déploiement

Dans le dossier du projet :

```powershell
py -m pip install -r requirements.txt
py build.py
py -m http.server 8080 --directory dist
```

Visiter `http://localhost:8080`.

**Pour publier sur Netlify :** déposer le contenu de `dist/`, ou l'archive `AMMGROUP-Signature-V2-PRET-A-HEBERGER.zip` qui contient directement ces fichiers.

## Vérifications nécessaires avant publication

- Confirmer le nom complet officiel et la biographie d'Arielle, ainsi que son rôle exact dans la création du jeu ; les photos du stand montrent une démonstration mais ne prouvent pas à elles seules l'identité des personnes.
- Obtenir les autorisations d'utilisation des portraits, captures et photographies de présentation du jeu.
- Vérifier que la formulation du partenariat Wadoria reflète fidèlement l'accord entre les entités ; ne pas employer « filiale », « propriété » ou « création d'AMMGROUP ».
- Les vidéos concernent les sacs de braise, le conditionnement et le stockage ; ne pas les présenter comme des livraisons documentées.
- Renseigner `site_url`, coordonnées et réseaux officiels dans `config.json` puis régénérer pour activer canonical, OpenGraph et sitemap.
- Activer et tester Netlify Forms. La page de remerciement ne signifie pas qu'un formulaire est opérationnel tant que le service n'est pas configuré.
- Ne pas publier les photos des élèves sans autorisations adaptées.
