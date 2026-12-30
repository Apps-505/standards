# Historique des règles

Évolutions de [`RULES.md`](RULES.md) et des outils de ce repo. Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

## [Non publié]

### Ajouté

- Pièges : signe moins perdu dans une case de saisie ; appui pendant un défilement et case remplie dans les essais de l'app Android simulée.
- Piège : cache incrémental de Kotlin.
- Hook de rappel : `variantes.md` donné aussi pour les réglages d'une partie, la liste des jeux et les succès, et liste `docs/AJOUTER.md` de l'appli citée en même temps. Un essai dans tableur-plus a montré qu'un agent pouvait ajouter un jeu, une variante ou un succès sans jamais voir cette liste. Décision du propriétaire du 2026-12-30.
- Variantes d'un jeu (§ 13) : catalogues, calcul de référence et paires déclarées sont en place dans tableur-plus, avec les noms des fichiers à prendre pour modèle. Piège : `in` sur une suite avec `step`.
- Pièges : champ de texte dans une fenêtre sous Robolectric, curseur d'une case ouverte par le code, hauteur d'appui dans un test.
- Hook de rappel : `design.md` et `pages.md` donnés aux agents quand ils touchent à un écran, un widget, un texte ou une image. « Pages homogènes » et « Relire un écran » passent dans leur propre fichier, `regles/pages.md` : `design.md` était devenu trop long pour un rappel. Demande du propriétaire du 2026-12-29.
- Règles de design : pages homogènes (en-tête, choix, choix d'une personne, bouton bloqué, fenêtre à une seule case, zones d'appui, cartes, correction et suppression), « app » dans les textes français, et liste « Relire un écran » tirée de guides reconnus (§ 12). Issues de l'étape « Homogénéité des pages » de tableur-plus. Décision du propriétaire du 2026-12-29.
- Variantes d'un jeu, `regles/variantes.md` (§ 13) : quoi vérifier avant d'ajouter une variante (doublons, effets avec chaque autre, ordre de comptage, vie d'une partie), tests écrits avant le code, où mettre quoi, contrôle de toutes les combinaisons. Le hook de rappel le donne aux agents quand ils touchent à une variante ou aux règles d'un jeu. Demande du propriétaire du 2026-12-29.
- Stratégie de test dans son propre fichier, `regles/tests.md` (§ 6) : quel test pour quel changement, commandes, niveaux, ce qui bloque une fusion et dans quelle appli. Règles nouvelles : test écrit d'abord pour les règles de jeu, raison du refus vérifiée, pannes simulées. Le hook de rappel le donne aux agents avec `code.md`. Demande du propriétaire du 2026-12-29.
- Règle : erreur volontaire pour vérifier qu'un test échoue, à chaque règle ou donnée nouvelle (§ 6). Au premier essai dans tableur-plus, 21 erreurs sur 70 passaient inaperçues. Décision du propriétaire du 2026-12-27.
- Piège : page qui échappe au service worker à la première visite. Piège des feuilles qui s'ouvrent corrigé : la durée dépend de l'animation, pas d'un délai de 100 ms.
- Piège : touche Entrée entre deux cases de saisie.
- Pièges : tests d'écran avec la vraie base, Koin gardé d'une classe de tests à l'autre.
- Pièges de la version web : mélange de deux versions, « Recharger » sans effet, fausse mise à jour dans Safari, symboles absents, boutons en mouvement et appuis ignorés à l'ouverture d'une feuille dans les essais simulés.
- Piège : widgets réinitialisés par Android peu après l'installation, dans les tests sur émulateur.
- Règles de robustesse (§ 5) : pas d'échec silencieux, un test par ViewModel, couches étanches, un test par bug corrigé, couverture minimale qui ne baisse pas. Contrôle automatique `verifier-robustesse`, en CI et en local, dans click2play et tableur-plus ; case « bug corrigé » dans le modèle de PR. Décision du propriétaire du 2026-12-27.
- Pièges du code dans leur propre fichier, `regles/pieges-code.md`. Le hook de rappel le donne aux agents juste après `code.md`, et répartit les règles trop longues sur plusieurs relances au lieu de n'en citer que les chemins. Décision du propriétaire du 2026-12-27.
- Règles de découpage et de noms explicites, en tableaux avec exemples (§ 4) ; nom du jeu étendu aux fonctions, propriétés et constantes publiques. Contrôle automatique `verifier-decoupage`, en CI et en local, qui donne le nom attendu. Demande du propriétaire du 2026-12-26.
- Règles de découpage du code (§ 4) : un sujet par fichier, 300 lignes visées, moins de 60 lignes par fonction et de 100 par fonction `@Composable`, nom du jeu dans les fichiers propres à un jeu et toutes leurs classes publiques. Limite des fonctions `@Composable` vérifiée par une seconde passe de detekt (`configs/detekt-compose.yml`), dans click2play et tableur-plus. Décisions du propriétaire du 2026-12-26.
- Règles de design : pas d'ombre, boutons communs, suppression en rouge et confirmée, stylo pour modifier, barre du bas arrondie, dates en toutes lettres pour les souvenirs et non pour les informations techniques (§ 12) ; couleurs de skyjobar et de tableur-plus. Décision du propriétaire du 2026-12-26.
- Piège : `NOCASE` de SQLite et lettres accentuées.
- Règle : proposer au moins trois fonds ou designs, en images, à chaque création ou évolution de l'apparence (§ 12). Décision du propriétaire du 2026-12-25.
- Règle : le fond des applis prend la teinte très pâle de leur couleur principale, à la place du crème ; papayo-reloaded s'aligne sur le design commun (§ 12). Décision du propriétaire du 2026-12-25.
- Règle : design commun des applis, d'après click2play 1.5.0 (§ 12, `regles/design.md`) : couleurs, titres, icônes, emojis, écrans, textes et widgets. Décision du propriétaire du 2026-12-25.
- Piège : saut de position de `MediaPlayer` entre deux fichiers.
- `LICENSE` : tous droits réservés, le repo restant public pour être consulté. Décision du propriétaire du 2026-12-24.
- Nettoyage hebdomadaire des branches terminées, commun à tous les repos (action `nettoyer-branches`), activé après validation de la première liste. Règle : les branches d'essai s'appellent `essai/<sujet>` (§ 8). Décisions du propriétaire du 2026-12-24.
- Règle : licence du SDK Android autorisée pour toutes les applis, afin que les agents compilent et testent avant d'envoyer (§ 1). Décision du propriétaire du 2026-12-24.
- Hook `maven-central.sh` et script Gradle `maven-central.gradle`, communs aux applis : dans une session cloud, les bibliothèques viennent d'un miroir de Maven Central, qui reste en secours. Règle ajoutée au § 9. Demande du propriétaire du 2026-12-24.
- Piège : compilation figée quand Room génère son code pour Android et le web en même temps.
- Pièges : Maven Central irrégulier dans les sessions cloud ; focus audio et service d'arrière-plan de click2play.
- Pièges : compilation des tests d'émulateur, barres du système avec un choix clair ou sombre, contour des icônes dans les captures.
- Pièges : constructeurs retirés par R8, widgets Glance en release, débordement de `Long.MAX_VALUE`, textes français plus longs.
- Règle : documentation fonctionnelle (`docs/REGLES.md`, `docs/GUIDE.md`) mise à jour avec chaque modification, comme la documentation technique (§ 11) ; cases du modèle de PR adaptées. Décision du propriétaire du 2026-12-24.
- Règle : `docs/REGLES.md` dans chaque appli, qui fait foi en cas d'écart avec le code (§ 11) ; proposition acceptée, reprise de papayo-reloaded. Décision du propriétaire du 2026-12-24.
- Règle : pièges et astuces trouvés en travaillant ajoutés aux sections « Pièges » de `regles/`, même s'ils viennent d'une seule appli (§ 11) ; ceux de papayo-reloaded déplacés dans `regles/code.md`. Décision du propriétaire du 2026-12-24.
- Règle : une clé de publication par appli, dans les secrets de son repo (§ 10). Décision du propriétaire du 2026-12-24. Création depuis un téléphone par le repo privé `cles`.
- Hook de rappel `rappel-regles.sh`, commun aux applis : la première fois qu'une action concerne un fichier de règles, l'agent le reçoit avant de la relancer. Décision du propriétaire du 2026-12-24.
- Hooks de démarrage et de rappel actifs aussi dans ce repo, par des liens vers `copies/`. Décision du propriétaire du 2026-12-24.
- `AGENTS.md` et `CLAUDE.md` de ce repo, et procédure `synchroniser-standards` disponible ici aussi. Décision du propriétaire du 2026-12-24.
- Règle : macOS autorisé, en machine standard, pour les essais sur simulateur d'iPhone (§ 8). Décision du propriétaire du 2026-12-24.
- Règle : une nouvelle appli s'appuie sur l'architecture des applis existantes (§ 4). Décision du propriétaire du 2026-12-24.
- Action partagée `portee-ci` : sur une PR, rien à compiler pour de la documentation seule, pas d'émulateur si rien ne touche la base. Reprise de papayo-reloaded, étendue à click2play. Décision du propriétaire du 2026-12-24.
- Fichiers communs aux applis dans `copies/` (hook de démarrage, réglages et procédures Claude Code, modèle de PR, formulaire d'évolution, modèle d'ADR), comparés par la CI (action `verifier-copies`, qui remplace `verifier-configs` et dont le script met aussi les copies à jour). Décisions du propriétaire du 2026-12-23.
- Procédures pour les agents : `preparer-version`, `captures-reference`, `migration-room`, `synchroniser-standards`. Règle : avant de répondre, l'agent compare la demande aux procédures ; si l'une est assez proche, il l'indique en première ligne de sa réponse et la déroule (§ 1). Décisions du propriétaire du 2026-12-23.
- Règle : documentation technique maintenue à jour en même temps que les évolutions (§ 11). Décision du propriétaire du 2026-12-23.
- Actions composites de CI partagées par les applis (`.github/actions/`) : préparation Java et Gradle (avec nouvelles tentatives de téléchargement), version Android, clé de signature de test, tests sur émulateur (cache de l'émulateur et disque réduit), fusion automatique des PR de Dependabot et relance de la CI après leur fusion. Décisions du propriétaire du 2026-12-22.
- Workflow réutilisable `release-android.yml` : déclenché par la publication d'une Release GitHub (faisable depuis un téléphone) ; contrôle de l'étiquette `vX.Y.Z` et de la section du CHANGELOG ; vérifications ; APK `<appli>-X.Y.Z.apk`, et `-release` seulement si la clé de publication existe ; avertissement dans la Release en cas d'échec ; essai à blanc hors publication. Procédure de publication dans le README. Décisions du propriétaire du 2026-12-23.
- Configurations communes `configs/.editorconfig` et `configs/detekt.yml`, copiées dans chaque appli et comparées par la CI. detekt : limites strictes, écrans Compose exemptés des limites de longueur, de complexité et de paramètres. Décisions du propriétaire du 2026-12-23.
- Proposition : plugin Gradle de conventions publié, à la place des copies.
- Workflow réutilisable `captures-reference.yml` (« Captures de référence », anciennement « Screenshot references » dans papayo-reloaded), ajouté à click2play : enregistre les captures et les schémas Room, commente la PR avec les images avant et après, refuse la branche principale ; après son commit, un agent vérifie les images et pousse un commit pour lancer la CI (la relance par `workflow_dispatch`, qui ne débloquait pas la PR, est retirée). Action `verifier-schema-room`, appelée par la CI des applis : schéma enregistré, et aucun schéma déjà publié modifié. Décisions du propriétaire du 2026-12-23.
- Règles issues d'une session papayo-reloaded, décisions du propriétaire du 2026-12-23 : compiler et tester avant d'envoyer le code ; n'accepter que les licences expressément autorisées ; machines GitHub Actions standard uniquement.
- Proposition : test de fumée web aussi dans WebKit.
- Règles déjà suivies par les deux applis, rendues communes : identifiants en anglais, textes en français et en anglais, avertissements du lint Android bloquants, câblage Koin testé, données lues par les ViewModels à travers des interfaces de dépôts. Nouvelle règle : dispatchers de coroutines injectés. Décisions du propriétaire du 2026-12-23.
- Règle : tout avertissement du compilateur Kotlin bloque la CI, pas la compilation locale. Décision du propriétaire du 2026-12-23.
- Types de commit `style` et `perf` dans les titres de PR (`titre-pr.yml`).
- Version du moteur ktlint figée dans le catalogue de versions ; piège « moteur ktlint non figé ».
- Hook de démarrage des sessions Claude Code dans les repos d'applis : charge `RULES.md`, avertit s'il est inaccessible.

### Modifié

- Règles relues : quand lire chaque fichier précisé dans `RULES.md` ; répétitions supprimées (PR dépendantes, Dependabot, captures) ; « jamais de secret » et règle des ADR déplacés dans `regles/travail.md`, lu à chaque demande ; compte rendu qui cite les règles lues.
- ViewModels : interfaces aussi pour l'audio et les services Android, pas seulement pour les données. Décision du propriétaire du 2026-12-23.
- `RULES.md` réduit à un sommaire (8 800 → 2 000 octets environ) ; règles réparties par sujet dans `regles/`, lues selon le travail. Numéros de sections inchangés, « Pièges connus » (§ 12) répartis dans les fichiers concernés, aucune règle retirée. Décision du propriétaire du 2026-12-23.
- ktlint 2.0.0 au lieu de 1.8.0 dans les applis. Décision du propriétaire du 2026-12-23.
- Clé de publication à créer avant la première version publiée, et non plus avant Google Play ; sauvegarde à deux endroits sûrs. Décision du propriétaire du 2026-12-23.
- `RULES.md` raccourci (12 200 → 6 800 octets ; numéros de sections inchangés) pour que le hook de démarrage l'injecte en entier : répétitions supprimées, détails techniques déplacés dans le README, section « Spécifique à un projet » retirée (déjà dans les `AGENTS.md`). Aucune règle retirée.
- `RULES.md` réorganisé pour les agents : liste « À chaque demande », règles en vigueur seulement, à l'impératif, sans historique ni état en cours ; nouvelle section « Pièges connus ».
- Propositions et questions ouvertes déplacées dans `PROPOSITIONS.md` ; historique dans ce fichier.
- Rendues communes, car déjà appliquées partout : s'arrêter et demander quand un point apparaît en cours de route ; reporter une réponse du propriétaire dans la doc ; travail terminé quand la CI est verte et la PR fusionnée.

## Version 1.2 (2026-12-22)

- Fusion automatique des PR des agents, `standards` compris, au lieu de l'accord du propriétaire PR par PR.
- Workflows réutilisables appelés sur `@main` au lieu de l'étiquette `v1`.
- Entrée facultative `titre` du workflow `titre-pr.yml`.

## Version 1.1 (2026-12-22)

- Protection de `main` par un ruleset, fusion en squash uniquement, vérification du titre des PR (workflow réutilisable `titre-pr.yml`).
- Dependabot : PR groupées, fusion automatique des seules mineures et correctifs, CI relancée après la fusion.
- `versionCode` = nombre de commits, `versionName` = étiquette de la release.
- Habitudes de travail avec les agents : plan d'abord, questions numérotées, suivi depuis un téléphone.

## Version 1 (2026-12-22)

- Règles communes issues de click2play et papayo-reloaded, avec les décisions du propriétaire.
- Workflow de génération de la clé de signature de test.
