# Design des applis

À lire avant de modifier ce qui se voit : écrans, widgets, icônes, couleurs, textes. Décisions du propriétaire du 2026-12-25, prises pour click2play 1.5.0 et étendues à toutes les applis. But : une ambiance chaleureuse et simple, reconnaissable d'une appli à l'autre.

Règles du 2026-12-26 (ombres, boutons, stylo, barre du bas, dates) : pour tout écran nouveau ou modifié. Les écrans existants de click2play ne sont repris qu'à la demande du propriétaire.

Règles du 2026-12-29 (« Pages homogènes », « Relire un écran ») : pour tout écran nouveau ou modifié, dans toutes les applis. Les autres écrans ne sont pas repris.

## 12. Design

### Ambiance et couleurs

- Fond : la couleur principale de l'appli, très pâle (click2play : `#F2F4FE` ; papayo-reloaded : `#F0F8F3` ; skyjobar : `#F8F5F8` ; tableur-plus : `#EEF7FA`) ; brun très foncé en affichage sombre (`#1B1718`) ; jamais de gris. Cartes blanches et arrondies, posées sur ce fond.
- Pas d'ombre : une carte, une barre ou un bouton se détache par sa couleur, au besoin par un contour.
- Une couleur principale par appli, accordée à son logo, pour les commandes (click2play : bleu-violet `#3949AB` ; papayo-reloaded : vert `#1F5C4A` ; skyjobar : violet `#5B2A6E` ; tableur-plus : bleu canard `#0B5568`). Une seconde couleur, vive, réservée à l'action principale de l'écran : orange `#C4420E`.
- Couleurs fixes : l'appli ne suit pas les couleurs du fond d'écran.
- Affichage clair ou sombre : suit le téléphone, avec un choix manuel.
- Contraste d'au moins 4,5 entre un texte et son fond, dans les deux affichages, vérifié par un test.

### Titres, icônes et emojis

- Titres en Space Grotesk (licence OFL).
- Icônes aux angles arrondis, y compris le triangle de lecture, le même dans l'appli, les widgets, le logo et les notifications.
- Emojis **Fluent Emoji** (Microsoft, licence MIT), style Flat, fournis dans l'appli : même dessin sur tous les téléphones, sans Internet. Les générer avec un outil du repo (`tools/emojis` de click2play), jamais à la main.
- L'identifiant d'un emoji est enregistré avec les données : ne jamais le renommer ni le retirer.
- Choix d'un emoji : recherche en français et en anglais. Tirage au hasard : sans doublon tant que possible, et sans emoji déplaisant (cercueil, seringue).

### Boutons

Définis dans un seul fichier par appli (`Buttons.kt`) ; un écran n'utilise pas directement les boutons pleins ou à contour de Material.

| Bouton | Usage | Apparence |
|---|---|---|
| Principal | Action principale, une seule par écran | Orange, 56 dp de haut au moins, arrondi 16 dp, toute la largeur |
| Action | Action la plus utile d'une carte, d'un volet ou d'un message | Couleur principale, 48 dp, arrondi 12 dp |
| Secondaire | Autre action possible | Contour, 48 dp, arrondi 12 dp |
| Suppression | Efface des données pour de bon | Texte rouge |
| Texte | Autre bouton d'une fenêtre, action facultative d'une carte | Texte de la couleur principale |

- Emplacement : dans un formulaire, à la fin, l'un sous l'autre ; dans une carte, en bas, le plus utile à gauche ; dans une fenêtre ou un volet, « Annuler » avant l'action. Exception (bouton toujours visible en bas de l'écran, par exemple) : décidée par le propriétaire et notée dans l'ADR de l'appli.
- Une action qui efface des données demande toujours une confirmation.
- Modifier : un stylo dans un rond de 40 dp, d'une teinte pâle de la couleur principale.

Détails et exemples : [ADR 0003 de tableur-plus](https://github.com/Apps-505/tableur-plus/blob/main/docs/adr/0003-boutons-communs.md).

### Pages homogènes

Le même élément a partout la même place, le même aspect et le même comportement : un seul composant par élément. Modèles dans tableur-plus, dossier [`ui/components`](https://github.com/Apps-505/tableur-plus/tree/main/shared/src/commonMain/kotlin/com/leclaude/tableurplus/ui/components).

| Élément | Règle | Non | Oui | Modèle |
|---|---|---|---|---|
| En-tête de page | Retour aligné sur le bord des cartes, icône éventuelle, titre de même taille partout, ligne d'information, un seul bouton à droite | Trois icônes à côté du titre | Retour, titre, stylo | `ScreenHeader` |
| Choix sélectionné | Couleur principale de l'appli : fond pâle et contour | Choix en orange | Choix en bleu canard | `ChoiceColors` |
| Choisir une personne | Une case avec son icône et son nom | Nom seul | Icône et « Camille » | `PlayerTile` |
| Bouton bloqué | Un message juste au-dessus dit ce qui manque (gris) ou ce qui est faux (rouge) | Bouton grisé sans explication | « Il manque le score de Sam. » | `EntryIssue` |
| Fenêtre à une seule case | Clavier ouvert, contenu sélectionné, Entrée fait comme le bouton | Toucher la case, puis le bouton | Taper, puis Entrée | `SoleNumberField` |
| Zone d'appui | 48 dp de haut au moins, même si le dessin est plus petit | Ligne à cocher de 40 dp | Ligne de 48 dp | `ChoiceLine` |
| Carte d'une page | Arrondi 18 dp, marge 16 dp | Un arrondi par écran | – | `SectionTitle` pour le titre |
| Ligne d'une liste | Arrondi 14 dp, marge 14 dp | Même arrondi que la page | – | – |
| Corriger, supprimer | « Corriger » près de l'action principale ; « Supprimer » en rouge, sur la page de correction | Flèche d'annulation en haut de la page | « Manche 4 / Corriger » | `RoundButtons` (`feature/game`) |

### Barre du bas

Dans une appli à onglets : coins supérieurs arrondis, sans ombre ; l'onglet ouvert est sur un fond plein de la couleur principale.

### Dates

Le format dépend de ce que cherche l'utilisateur, pas seulement de l'appli.

- **Souvenir d'un moment** (partie jouée, événement) : en toutes lettres, relatif si c'est récent.

  | Ancienneté | Affichage |
  |---|---|
  | Le jour même, la veille | « Aujourd'hui à 14 h 05 », « Hier à 22 h 40 » |
  | Moins de 7 jours | « Mardi à 21 h 15 » |
  | 7 jours ou plus | « Samedi 12 décembre », avec l'année si elle est passée |

- **Information technique** (fichier, sauvegarde, journal, version ; interfaces de click2play) : cette règle ne s'applique pas. Date exacte et courte, pour comparer et trier.
- Doute sur le cas : demander au propriétaire.

### Écrans et textes

- Écran vide : une illustration, un titre, une phrase d'explication et le bouton de l'action à faire.
- Montrer plutôt que décrire : un widget s'affiche dans l'appli comme sur l'écran d'accueil.
- Mots simples, du point de vue de l'utilisateur : « Ajouter un son » plutôt que « Importer un fichier ».
- Textes de l'appli neutres, sans « tu » ni « vous ».
- Dans les textes français vus par l'utilisateur (écrans, guide, confidentialité) : « app », jamais « appli » ni « application ».

### Widgets

- Forme ronde, comme le logo.
- Progression : cercle blanc et fin (4 % de la largeur du widget), sur un anneau sombre à peine plus large (6,5 %) qui le garde visible sur un fond clair.
- Mouvement continu : ni à-coup ni saut, même quand le contenu change (passage d'un fichier au suivant).

## Proposer plusieurs designs

À la création d'une appli ou d'un écran, et à chaque évolution qui change nettement l'apparence (fond, couleurs, disposition, icône, logo) :

- Avant de coder, proposer au propriétaire **au moins trois fonds ou designs**, plus l'existant s'il y en a un, avec une recommandation. Attendre son choix.
- Les montrer côte à côte, en images numérotées lisibles sur un téléphone, de préférence sur les vrais écrans de l'appli (thème modifié dans une copie de travail, rendu par les tests d'écran).
- Un fond ou une couleur qui touche la règle commune : le montrer sur toutes les applis concernées, et demander s'il vaut pour toutes.
- Correction ou retouche qui ne change pas l'apparence générale : les images avant et après suffisent.

## Vérifier

- Montrer au propriétaire les images avant et après, en clair et en sombre.
- Relire les captures en français : textes plus longs, boutons côte à côte.

### Relire un écran

Avant d'envoyer un écran nouveau ou modifié, répondre à chaque question ; un « non » se corrige, ou se signale au propriétaire.

1. L'écran dit-il où l'on est et ce qui vient de se passer ?
2. L'action principale se voit-elle au premier regard, et est-elle la seule action en orange ?
3. Un même mot, une même icône et une même couleur ont-ils le même sens que sur les autres écrans ?
4. Peut-on revenir en arrière ou annuler sans perdre sa saisie ?
5. Une erreur est-elle empêchée avant d'arriver, et une suppression confirmée ?
6. Un message d'erreur dit-il ce qui ne va pas et quoi faire, sans terme technique ?
7. Les choix possibles sont-ils visibles, sans devoir s'en souvenir d'un autre écran ?
8. Chaque texte et chaque élément sont-ils utiles ici ?
9. Contraste de 4,5 pour les textes, 48 dp pour les zones d'appui, information jamais donnée par la couleur seule ?
10. Avec un lecteur d'écran, chaque icône et chaque case à toucher ont-elles un nom ?

Questions tirées de guides reconnus, à consulter en cas de doute. **Nos règles passent avant eux** ; contradiction utile à trancher : la signaler au propriétaire.

| Guide | Pour |
|---|---|
| [10 principes de Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/) | Ergonomie générale (questions 1 à 8) |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Accessibilité (questions 9 et 10) |
| [Material 3](https://m3.material.io/foundations) | Composants et disposition |
| [Qualité des applis Android](https://developer.android.com/docs/quality-guidelines/core-app-quality) | Avant une publication |
| [Règles d'Apple](https://developer.apple.com/design/human-interface-guidelines) | Version web sur iPhone |
