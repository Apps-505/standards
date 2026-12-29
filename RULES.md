# Règles communes des projets Apps-505

Règles **en vigueur** pour tous les repos d'Apps-505 et tous les agents. Le propriétaire ne modifie pas le code : des agents le développent à sa demande, et il suit le travail depuis son téléphone. En cas de contradiction avec le `AGENTS.md` d'un repo, demander au propriétaire quelle règle suivre.

## Quoi lire

| Fichier | Quand | § |
|---|---|---|
| [`regles/travail.md`](regles/travail.md) | **À chaque demande** | 1, 2, 11 |
| [`regles/code.md`](regles/code.md) | Avant de modifier du Kotlin, des ressources, des tests, un schéma Room ou un fichier Gradle | 3 à 5, 7 |
| [`regles/tests.md`](regles/tests.md) | Avec `code.md`, à chaque fois : quel test pour quel changement ; aussi pour le test du site (`web/smoke`) | 6 |
| [`regles/variantes.md`](regles/variantes.md) | Appli de jeux : avant d'ajouter, de modifier ou de retirer une variante, ou de toucher au calcul d'un score | 13 |
| [`regles/pieges-code.md`](regles/pieges-code.md) | Avec `code.md`, à chaque fois : pièges déjà rencontrés dans le code | – |
| [`regles/design.md`](regles/design.md) | Avant de modifier ce qui se voit : écran, widget, icône, couleur, texte | 12 |
| [`regles/pages.md`](regles/pages.md) | Avec `design.md`, pour un écran : éléments communs, questions pour le relire | 12 |
| [`regles/git-pr.md`](regles/git-pr.md) | Avant de créer une branche, d'ouvrir ou de fusionner une PR | 8 |
| [`regles/ci.md`](regles/ci.md) | Avant de toucher à `.github/`, `.claude/`, aux fichiers communs ou aux versions des dépendances ; CI rouge ; PR de Dependabot | 8, 9 |
| [`regles/publication.md`](regles/publication.md) | Avant de préparer ou de publier une version, ou de toucher à la signature | 10 |

Texte brut : `https://raw.githubusercontent.com/Apps-505/standards/main/` suivi du chemin. Plusieurs lignes peuvent s'appliquer. Dès que le travail aborde un sujet, lire le fichier correspondant en entier, même en cours de route.

## À chaque demande

1. Lire ce fichier, `regles/travail.md`, puis le `AGENTS.md` du repo. Fichier inaccessible : commencer la réponse par un avertissement au propriétaire, sans deviner son contenu.
2. Comparer la demande aux procédures (§ 1) : si l'une est assez proche, commencer la réponse par « Procédure suivie : `<nom>` » et la dérouler.
3. Lister les ambiguïtés, poser les questions (§ 1) et attendre les réponses.
4. Travail en plusieurs étapes : proposer les étapes et les faire valider.
5. Une branche et une PR par repo et par sujet : titre Conventional Commits (§ 2), template rempli, documentation fonctionnelle et technique dans le même commit (§ 11).
6. Activer la fusion automatique (§ 8), vérifier la CI, corriger si elle est rouge.
7. Piège ou astuce trouvé en travaillant : l'ajouter dans le repo standards : `regles/pieges-code.md` pour le code, sinon section « Pièges » du fichier de `regles/` concerné (§ 11).
8. Compte rendu : signaler les décisions techniques prises seul, citer les fichiers de règles lus, finir par les actions attendues du propriétaire, dans l'ordre.

Ce fichier reste un sommaire : une nouvelle règle va dans `regles/`, jamais ici. Propositions non tranchées, qui ne s'appliquent pas : [`PROPOSITIONS.md`](PROPOSITIONS.md). Historique : [`CHANGELOG.md`](CHANGELOG.md). Détails techniques : [`README.md`](README.md).
