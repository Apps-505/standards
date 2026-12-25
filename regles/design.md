# Design des applis

À lire avant de modifier ce qui se voit : écrans, widgets, icônes, couleurs, textes. Décisions du propriétaire du 2026-12-25, prises pour click2play 1.5.0 et étendues à toutes les applis. But : une ambiance chaleureuse et simple, reconnaissable d'une appli à l'autre.

## 12. Design

### Ambiance et couleurs

- Fond crème (`#FFF9F3`), brun très foncé en affichage sombre (`#1B1718`) ; jamais de gris froid. Cartes arrondies, posées sur ce fond.
- Une couleur principale par appli, accordée à son logo, pour les commandes (click2play : bleu-violet `#3949AB`). Une seconde couleur, vive, réservée à l'action principale de l'écran (click2play : orange `#C4420E`).
- Couleurs fixes : l'appli ne suit pas les couleurs du fond d'écran.
- Affichage clair ou sombre : suit le téléphone, avec un choix manuel.
- Contraste d'au moins 4,5 entre un texte et son fond, dans les deux affichages, vérifié par un test.

### Titres, icônes et emojis

- Titres en Space Grotesk (licence OFL).
- Icônes aux angles arrondis, y compris le triangle de lecture, le même dans l'appli, les widgets, le logo et les notifications.
- Emojis **Fluent Emoji** (Microsoft, licence MIT), style Flat, fournis dans l'appli : même dessin sur tous les téléphones, sans Internet. Les générer avec un outil du repo (`tools/emojis` de click2play), jamais à la main.
- L'identifiant d'un emoji est enregistré avec les données : ne jamais le renommer ni le retirer.
- Choix d'un emoji : recherche en français et en anglais. Tirage au hasard : sans doublon tant que possible, et sans emoji déplaisant (cercueil, seringue).

### Écrans et textes

- Écran vide : une illustration, un titre, une phrase d'explication et le bouton de l'action à faire.
- Montrer plutôt que décrire : un widget s'affiche dans l'appli comme sur l'écran d'accueil.
- Mots simples, du point de vue de l'utilisateur : « Ajouter un son » plutôt que « Importer un fichier ».
- Textes de l'appli neutres, sans « tu » ni « vous ».

### Widgets

- Forme ronde, comme le logo.
- Progression : cercle blanc et fin (4 % de la largeur du widget), sur un anneau sombre à peine plus large (6,5 %) qui le garde visible sur un fond clair.
- Mouvement continu : ni à-coup ni saut, même quand le contenu change (passage d'un fichier au suivant).

## Vérifier

- Montrer au propriétaire les images avant et après, en clair et en sombre.
- Relire les captures en français : textes plus longs, boutons côte à côte.
