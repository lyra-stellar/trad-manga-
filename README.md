# MangaTrad

Outil web de traduction assistée de pages de manga.

## Utilisation
1. Importe une ou plusieurs images PNG, JPG ou WEBP.
2. Choisis la langue source et la langue cible.
3. Clique sur Détecter et traduire.
4. Corrige les textes reconnus puis télécharge les pages.

## Fonctionnement et limites
- Reconnaissance optique avec Tesseract.js chargé depuis jsDelivr.
- Traduction avec l'API publique MyMemory, soumise à des quotas et pouvant être indisponible.
- Les images sont traitées dans le navigateur ; le texte OCR est envoyé au service externe de traduction.
- Le regroupement des mots par ligne est approximatif. Les textes verticaux, effets sonores et bulles complexes peuvent nécessiter des corrections.
- Le texte détecté est masqué par un rectangle blanc ; l'arrière-plan n'est pas reconstruit automatiquement.
- Aucune licence n'est fournie dans ce dépôt.

## Publication avec GitHub Pages
Dans le dépôt : Settings → Pages → Build and deployment → Deploy from a branch. Choisis la branche main et le dossier /(root), puis enregistre. GitHub affichera l'adresse publique du site une fois le déploiement terminé.
