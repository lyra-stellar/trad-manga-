# Lyra Manga Engine

Serveur optionnel pour le site Lyra : reconnaissance Manga OCR des extraits japonais, restauration des zones effacées et traduction.

## Fonctions

- `POST /ocr` : reconnaît un extrait japonais avec Manga OCR (texte horizontal ou vertical, furigana et polices de manga).
- `POST /inpaint` : restaure les pixels masqués avec OpenCV Telea. C'est une restauration algorithmique, pas une IA générative : les motifs complexes peuvent rester imparfaits.
- `POST /translate` : traduction via MyMemory, soumise à ses quotas.

## Déploiement

Le site statique GitHub Pages ne peut pas exécuter PyTorch/Manga OCR. Il faut héberger ce serveur séparément.

1. Crée un Space Hugging Face de type **Docker**.
2. Envoie `app.py`, `requirements.txt` et `Dockerfile` dans le Space.
3. Attends la construction et le démarrage du conteneur. Le premier démarrage télécharge le modèle Manga OCR et peut être long.
4. Copie l'URL publique du Space, par exemple `https://<nom-du-space>.hf.space`.
5. Dans Lyra, colle cette adresse dans « Serveur Lyra ».

Le matériel CPU gratuit peut être lent ou limité. Le modèle Manga OCR est volumineux et le serveur peut s'endormir selon l'hébergement.

## Sécurité et limites

- Les images envoyées au serveur sont traitées par ce serveur ; ne lui envoie que des images que tu as le droit d'utiliser.
- Configure des origines CORS plus strictes avant une utilisation publique à grande échelle.
- La détection des zones de texte de la page repose encore sur le moteur local ; Manga OCR améliore la lecture de chaque zone détectée, mais ne détecte pas encore automatiquement toutes les bulles.
- L'inpainting Telea fonctionne surtout sur de petites zones. Il ne garantit pas de reconstruire parfaitement les détails complexes.
