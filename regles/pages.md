# Pages homogènes

À lire avec [`design.md`](design.md) (§ 12), avant de modifier un écran. Sommaire : [`RULES.md`](../RULES.md). Décision du propriétaire du 2026-12-29 : pour tout écran nouveau ou modifié, dans toutes les applis. Les autres écrans ne sont pas repris.

## Éléments communs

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

## Relire un écran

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
