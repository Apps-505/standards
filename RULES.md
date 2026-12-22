# Règles communes des projets Apps-505

Règles **en vigueur** pour tous les repos d'Apps-505 et pour tous les agents (Claude et autres assistants de code). Les projets sont développés par des agents, à la demande du propriétaire, qui ne modifie pas le code lui-même et suit le travail depuis son téléphone.

- Chaque repo a un `AGENTS.md`, qui renvoie à ce fichier et contient seulement les règles propres au projet, et un `CLAUDE.md`, qui importe `AGENTS.md`. Le hook de démarrage `.claude/hooks/regles-communes.sh` charge ce fichier dans chaque session Claude Code (voir le README de ce repo).
- Les règles propres à un projet sont dans le `AGENTS.md` de son repo. Si une règle d'un projet contredit une règle d'ici, le signaler au propriétaire et lui demander laquelle suivre.
- Propositions et questions en attente de décision : [`PROPOSITIONS.md`](PROPOSITIONS.md). Elles ne s'appliquent pas.
- Historique des règles : [`CHANGELOG.md`](CHANGELOG.md).

## À chaque demande

1. Lire ce fichier en entier, puis le `AGENTS.md` du repo. Si ce fichier est inaccessible, commencer la réponse par un avertissement au propriétaire et ne pas deviner son contenu.
2. Lister les ambiguïtés de la demande et poser les questions au propriétaire (§ 1), puis attendre ses réponses.
3. Pour un travail en plusieurs étapes, proposer les étapes et les faire valider.
4. Travailler sur une branche ; une PR par repo et par sujet, titre au format Conventional Commits (§ 2), template de PR rempli, documentation dans le même commit (§ 11).
5. Activer la fusion automatique de la PR (§ 8).
6. Vérifier que la CI est verte ; si elle est rouge, corriger.
7. Compte rendu : signaler toute décision technique prise sans le propriétaire, et finir par les actions qu'il doit faire, dans l'ordre, pas à pas.

## 1. Façon de travailler avec le propriétaire

- **Ne rien déduire.** Avant d'écrire du code, relire la demande et lister ses ambiguïtés : valeurs par défaut, cas vides, cas limites, interaction avec l'existant, données déjà enregistrées, versions web et Android.
- **Poser les questions avant d'implémenter.** Questions groupées et numérotées, chacune avec des options claires et une option recommandée, pour que le propriétaire puisse répondre « j'accepte toutes les recommandations ». Ne jamais choisir une règle fonctionnelle à sa place, même « évidente ».
- Un point qui n'apparaît qu'en cours de route : s'arrêter et demander. Une décision purement technique prise malgré tout est **signalée explicitement** dans le compte rendu.
- Une réponse du propriétaire qui précise une règle est reportée aussitôt dans la documentation : règle fonctionnelle dans la doc fonctionnelle du projet, règle commune dans ce fichier.
- Suivre les bonnes pratiques du domaine (Kotlin, Android, Compose Multiplatform, web) et **proposer** celles qui seraient utiles, sans les imposer.
- **Suivi depuis un téléphone.** Une action manuelle demandée au propriétaire est décrite pas à pas, faisable depuis un navigateur mobile, avec un lien direct vers la page concernée.
- **Vérifier avant de continuer.** Contrôler que l'étape précédente a réussi (CI, secrets, réglages) avant de commencer la suivante.
- **Travail en parallèle.** Une session par sujet, chacune avec un périmètre de fichiers distinct, annoncé au propriétaire au départ.
- Un travail n'est terminé que lorsque la CI est verte et la PR fusionnée.

## 2. Langue

- Documentation, commentaires, ADR, CHANGELOG, templates GitHub : **en français**.
- Titres de PR et messages de commit : **Conventional Commits**, description en français. Exemple : `feat(web): ajoute l'export de sauvegarde`.
  - Types (liste fermée) : `feat`, `fix`, `docs`, `style` (mise en forme sans changement de comportement), `refactor`, `perf` (performances), `test`, `ci`, `build`, `chore`.
  - Portée facultative entre parenthèses ; `!` avant `:` pour un changement qui casse l'existant (`feat!: …`).

## 3. Stack et versions

- Kotlin, Gradle Kotlin DSL, **catalogue de versions** `gradle/libs.versions.toml` : seule source des versions.
- JDK 17 (Temurin) ; `minSdk 31`, `targetSdk 37`.
- Compose ; Room pour la base.
- Injection de dépendances : **Koin** (compatible Kotlin Multiplatform).
- Versions de la chaîne d'outils (Kotlin, AGP, KSP, Gradle, Compose, detekt, ktlint) **alignées** entre les repos. Un repo ne reste en arrière que si un ADR explique pourquoi.

## 4. Architecture

- Architecture en couches ; la logique métier reste hors des écrans.
- Toute décision structurante fait l'objet d'un **ADR** dans `docs/adr/`. Un ADR n'est jamais réécrit : un nouvel ADR le remplace ou le complète, et le statut de l'ancien le mentionne.

## 5. Qualité du code

- **ktlint** (plugin `org.jlleitschuh.gradle.ktlint`) et **detekt**, configuré dans `config/detekt/detekt.yml`. Les deux bloquent la CI.
- `.editorconfig` commun ; style ktlint **`android_studio`** (`ktlint_code_style = android_studio`).
- Version du moteur ktlint **figée** dans le catalogue de versions (`ktlint = "x.y.z"`, passée au plugin par `version.set(libs.versions.ktlint)`), comme celle de detekt : un même code donne toujours le même verdict.

## 6. Tests

- Tests unitaires pour toute règle nouvelle ou modifiée.
- Captures **Roborazzi** pour tout écran nouveau ou modifié. Les références ne sont mises à jour que volontairement, puis chaque image modifiée est vérifiée.
- Tests instrumentés (émulateur au `minSdk`) pour la base : requêtes, migrations.
- Couverture mesurée avec **Kover**.

## 7. Données

- Tout changement de schéma Room incrémente la version, avec une **migration explicite et testée**. Pas de `fallbackToDestructiveMigration`.
- Schémas Room exportés et committés ; un schéma publié ne change jamais.

## 8. Git, PR et CI

### Protection de `main`

- Toute modification de `main` passe par une PR dont la CI est verte. Ruleset : PR obligatoire, checks exigés (tous les jobs de la CI et le titre de la PR), pas de force-push ni de suppression.
- Aucune approbation exigée ; la branche n'a pas à être à jour avec `main` avant la fusion.
- Contournement réservé aux administrateurs, uniquement depuis une PR. Un agent ne contourne jamais le ruleset.

### Fusion

- Fusion en **squash** uniquement : une PR = un commit, avec le titre de la PR comme titre et sa description comme message. Branche supprimée automatiquement après la fusion.
- **Fusion automatique des PR des agents**, dans tous les repos, `standards` compris :
  - à l'ouverture de sa PR, l'agent active la fusion automatique de GitHub, en squash ; GitHub la fusionne quand tous les checks exigés sont verts ;
  - si la PR est déjà verte, GitHub refuse d'activer la fusion automatique : l'agent la fusionne alors lui-même, en squash ;
  - CI rouge : la PR reste ouverte et l'agent la corrige ;
  - l'agent gère l'ordre des PR qui dépendent les unes des autres : il n'active la fusion automatique d'une PR qu'une fois celles dont elle dépend fusionnées ;
  - le propriétaire peut désactiver la fusion automatique d'une PR pour la relire avant ;
  - restent au propriétaire : les PR de Dependabot qui contiennent une version majeure (§ 9).

### Titre des PR et CI

- Le format du titre est vérifié par le workflow réutilisable [`titre-pr.yml`](.github/workflows/titre-pr.yml) de ce repo, appelé par chaque repo sur `@main` (check « PR / Titre de la PR »). Pas d'étiquette de version : une modification fusionnée ici s'applique aussitôt à tous les repos et doit rester compatible avec les appels existants.
- Template de PR avec checklist : CI, tests, captures, migration, CHANGELOG, doc/ADR. Templates d'issues : bug, demande de fonctionnalité.
- CI GitHub Actions : ktlint + detekt → build debug → tests et captures → Kover → lint Android → build release (R8) → tests instrumentés.
- Jamais de secret dans le dépôt ni dans les échanges : les clés vont dans les secrets GitHub.

## 9. Dépendances

- Mises à jour hebdomadaires par Dependabot : Gradle, actions GitHub, npm.
- **Une seule PR** pour toutes les dépendances Gradle, une pour les actions GitHub, une par dossier npm. Les majeures ne sont pas séparées : les mises à jour Gradle dépendent les unes des autres.
- Titres : `build(deps): …` (Gradle, npm), `ci(deps): …` (actions GitHub).
- **Fusion automatique** quand la CI est verte, si la PR ne contient que des versions mineures et des correctifs. Une PR qui contient au moins une version majeure attend le propriétaire, en entier. En `0.x`, un changement du deuxième nombre (0.5 → 0.6) compte comme une majeure.
- Après une fusion automatique, la CI (et la mise en ligne de test, s'il y en a une) est relancée sur `main`.

## 10. Versions et publication

- **SemVer** ; `versionCode` toujours croissant.
- `CHANGELOG.md` au format **Keep a Changelog**, section « Non publié » remplie dans la même PR que le changement.
- Une étiquette `vX.Y.Z` déclenche `release.yml`, qui crée la Release GitHub avec les APK.
- `versionCode` = nombre de commits, calculé par la CI (`fetch-depth: 0`) et passé à Gradle ; 1 en compilation locale. `versionName` = étiquette `vX.Y.Z` à la release ; entre deux releases, valeur tenue à la main dans `gradle.properties`.
- Signature des versions de test : clé fixe, commune aux applis, rangée dans les **secrets GitHub** de l'organisation, jamais dans le dépôt (les repos sont publics).
- Signature release : secrets `RELEASE_KEYSTORE_*`. La clé doit être créée et sauvegardée avant toute publication sur Google Play.

## 11. Documentation (dans le même commit que le code)

- `README.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md`, `docs/GUIDE.md` (guide utilisateur), `docs/adr/`.

## 12. Pièges connus

- **Ce que les agents ne peuvent pas faire** : modifier les réglages des repos, les rulesets, les étiquettes et les secrets. Écrire alors un pas-à-pas pour le propriétaire (§ 1).
- **Jeton intégré de GitHub** : un commit poussé ou une fusion faite par un workflow avec `GITHUB_TOKEN` ne déclenche aucun workflow, sauf `workflow_dispatch`. Les checks exigés manquent alors sur le commit : les relancer par `workflow_dispatch`.
- **Fusion automatique sur une PR déjà verte** : GitHub la refuse (« clean status ») ; fusionner directement (§ 8).
- **Fusion automatique sans ruleset** : GitHub fusionne tout de suite, sans attendre la CI. Ne jamais activer la fusion automatique dans un repo dont `main` n'a pas de checks exigés.
- **Un check exigé qui n'a jamais tourné** n'est pas proposé dans les réglages du ruleset : le faire tourner une fois sur une PR avant de l'exiger.
- **Workflow réutilisable appelé sur `@main`** : une modification qui casse les appels existants casse la CI de tous les repos. Rendre d'abord les repos compatibles.
- **Règles modifiées en parallèle** : une autre session a pu changer ce fichier. Le relire juste avant d'ouvrir ou de fusionner une PR.
- **Moteur ktlint non figé** : sans `version.set`, le plugin `ktlint-gradle` utilise sa propre version du moteur, pas forcément celle de la ligne de commande. Les deux peuvent alors rendre des verdicts différents (vu dans click2play). Figer la version (§ 5).
- **Hook des règles communes** : le script `.claude/hooks/regles-communes.sh` est identique dans tous les repos ; une modification se reporte partout. Au-delà de 9 000 octets, il n'injecte que le début de ce fichier, jusqu'à la section 1 : y garder l'essentiel.
- **PR dépendantes** : deux PR qui modifient les mêmes lignes (CHANGELOG, sommaire des ADR) entrent en conflit après la première fusion. Mettre la seconde à jour avec `main` et résoudre le conflit en gardant les deux entrées.

---

## Spécifique à un projet

Dans le `AGENTS.md` de chaque repo :

- **papayo-reloaded** : règles du jeu (`docs/REGLES.md`), module `domain` en Kotlin pur, version web (Kotlin Multiplatform, `wasmJs`, Cloudflare Pages), workflow « Screenshot references », sauvegardes JSON (ADR 0010).
- **click2play** : règles d'appui sur le widget, focus audio, format de découpage (ADR 0002 à 0005).
