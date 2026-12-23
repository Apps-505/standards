# Règles communes des projets Apps-505

Règles **en vigueur** pour tous les repos d'Apps-505 et tous les agents. Le propriétaire ne modifie pas le code : des agents le développent à sa demande, et il suit le travail depuis son téléphone.

- Chaque repo a un `AGENTS.md` (renvoi ici et règles propres au projet) et un `CLAUDE.md` qui l'importe. En cas de contradiction avec ce fichier, demander au propriétaire laquelle suivre.
- Propositions non tranchées, qui ne s'appliquent pas : [`PROPOSITIONS.md`](PROPOSITIONS.md). Historique : [`CHANGELOG.md`](CHANGELOG.md). Détails techniques : [`README.md`](README.md).

## À chaque demande

1. Lire ce fichier en entier, puis le `AGENTS.md` du repo. Fichier inaccessible : commencer la réponse par un avertissement au propriétaire, sans deviner son contenu.
2. Lister les ambiguïtés, poser les questions (§ 1) et attendre les réponses.
3. Travail en plusieurs étapes : proposer les étapes et les faire valider.
4. Une branche et une PR par repo et par sujet : titre Conventional Commits (§ 2), template rempli, documentation dans le même commit (§ 11).
5. Activer la fusion automatique (§ 8), vérifier la CI, corriger si elle est rouge.
6. Compte rendu : signaler les décisions techniques prises seul, finir par les actions attendues du propriétaire, dans l'ordre.

## 1. Façon de travailler

- **Ne rien déduire** : relever les ambiguïtés (valeurs par défaut, cas vides ou limites, existant, données enregistrées, Android et web).
- **Questions avant d'implémenter**, groupées et numérotées, avec options et une recommandée, pour que le propriétaire puisse répondre « j'accepte toutes les recommandations ». Ne jamais choisir une règle fonctionnelle à sa place.
- Point apparu en cours de route : s'arrêter et demander.
- Réponse du propriétaire qui précise une règle : la reporter aussitôt (doc fonctionnelle du projet, ou ce fichier).
- **Proposer** les bonnes pratiques utiles, sans les imposer.
- Action manuelle demandée au propriétaire : pas-à-pas faisable sur navigateur mobile, avec lien direct.
- Vérifier que l'étape précédente a réussi (CI, secrets, réglages) avant la suivante.
- N'accepter que les licences expressément autorisées par le propriétaire.
- Une session par sujet, avec un périmètre de fichiers annoncé au départ.
- Travail terminé = CI verte et PR fusionnée.

## 2. Langue

- Documentation, commentaires, ADR, CHANGELOG, templates : **en français**.
- Titres de PR et commits : **Conventional Commits**, description en français, ex. `feat(web): ajoute l'export de sauvegarde`. Types : `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `ci`, `build`, `chore`. Portée facultative ; `!` avant `:` si l'existant casse.
- Code : identifiants et noms de fichiers **en anglais**.
- Textes des applis : français et anglais.

## 3. Stack et versions

- Kotlin, Gradle Kotlin DSL ; versions uniquement dans `gradle/libs.versions.toml`, chaîne d'outils alignée entre repos (écart justifié par un ADR).
- JDK 17, `minSdk 31`, `targetSdk 37` ; Compose, Room, Koin.

## 4. Architecture

- Architecture en couches ; logique métier hors des écrans. Un ViewModel n'accède aux données que par des interfaces de dépôts.
- Dispatchers de coroutines injectés par Koin ; `Dispatchers.*` seulement dans les modules Koin et les tests.
- Décision structurante : un **ADR** dans `docs/adr/`. Jamais réécrit : un nouvel ADR le remplace ou le complète.

## 5. Qualité du code

- ktlint (style `android_studio`, moteur figé dans le catalogue) et detekt bloquent la CI. `.editorconfig` et `config/detekt/detekt.yml` sont des copies exactes de [`configs/`](configs/), vérifiées par la CI ; besoin propre à une appli : `@Suppress` au plus près, avec sa raison.
- Lint Android : tout avertissement bloque la CI.

## 6. Tests

- Tests unitaires pour toute règle nouvelle ou modifiée. Câblage Koin vérifié par un test (`verify()`).
- Captures **Roborazzi** pour tout écran nouveau ou modifié ; références mises à jour volontairement par le workflow « Captures de référence », lancé sur la branche de la PR ; chaque image vérifiée, puis un commit d'agent (vide au besoin) lance la CI et débloque la PR.
- Tests instrumentés (émulateur au `minSdk`) pour la base. Couverture : Kover.
- Compiler et tester avant d'envoyer le code ; ce qui ne peut pas tourner localement (émulateur) reste à la CI.

## 7. Données

- Changement de schéma Room : version incrémentée, migration explicite et testée, jamais `fallbackToDestructiveMigration`. Schémas exportés et committés ; un schéma publié ne change jamais.

## 8. Git, PR et CI

### Protection de `main` et CI

- PR obligatoire, checks exigés (jobs de la CI et « PR / Titre de la PR »), pas de force-push ni de suppression. Aucune approbation exigée (le propriétaire travaille seul). Un agent ne contourne jamais le ruleset.
- Titre vérifié par le workflow réutilisable [`titre-pr.yml`](.github/workflows/titre-pr.yml), appelé sur `@main` (pas d'étiquette : les agents ne peuvent pas la déplacer) : toute modification doit rester compatible avec les appels existants.
- Étapes de CI communes : actions composites de ce repo ([`.github/actions/`](.github/actions/)), appelées sur `@main`. Chaque repo garde ses jobs et leurs noms (ce sont les checks exigés). Une étape commune aux applis va dans une action, pas dans chaque workflow.
- Machines GitHub Actions standard uniquement (`ubuntu-latest`) : les plus grosses sont payantes.
- Jamais de secret dans le dépôt ni dans les échanges.

### Fusion

- **Squash** uniquement : une PR = un commit sur `main`, avec le titre et la description de la PR. Branche supprimée après fusion.
- **Fusion automatique des PR des agents**, `standards` compris :
  - à l'ouverture, activer la fusion automatique (squash) ; si la PR est déjà verte, GitHub refuse : la fusionner directement ;
  - CI rouge : corriger ;
  - PR dépendantes : n'activer la fusion qu'une fois les précédentes fusionnées ;
  - le propriétaire peut la désactiver pour relire.
- Restent au propriétaire : PR de Dependabot avec une version majeure.

## 9. Dépendances

- Dependabot chaque semaine : une PR pour tout Gradle (les mises à jour dépendent les unes des autres), une pour les actions, une par dossier npm ; titres `build(deps):` / `ci(deps):`.
- Fusion automatique sans version majeure ; en `0.x`, 0.5 → 0.6 compte comme majeure.

## 10. Versions et publication

- SemVer. `versionCode` = nombre de commits (CI) ; `versionName` = étiquette `vX.Y.Z` à la release, sinon `gradle.properties`.
- Publier : un agent prépare la version (PR : « Non publié » renommé en `## [X.Y.Z]` dans le CHANGELOG, `versionName` de `gradle.properties` à X.Y.Z), puis le propriétaire publie une Release GitHub `vX.Y.Z`. Le workflow réutilisable [`release-android.yml`](.github/workflows/release-android.yml) vérifie et joint les APK (`<appli>-X.Y.Z.apk`, plus `-release` si la clé existe). Procédure : README.
- Clé de test : secrets de l'organisation, jamais dans le dépôt (repos publics). Clé de release (`RELEASE_KEYSTORE_*`) à créer avant la première version publiée et à sauvegarder à deux endroits sûrs : en changer ensuite oblige à désinstaller l'appli.

## 11. Documentation (même commit que le code)

- Documentation technique maintenue à jour en même temps que les évolutions : chercher dans toute la documentation les passages concernés, les corriger, retirer ce qui est devenu faux. Un ADR ne se réécrit pas (§ 4).
- `README.md`, `CHANGELOG.md` (Keep a Changelog, section « Non publié »), `docs/ARCHITECTURE.md`, `docs/GUIDE.md`, `docs/adr/`.

## 12. Pièges connus

- Les agents ne peuvent modifier ni réglages, ni rulesets, ni étiquettes, ni secrets : pas-à-pas pour le propriétaire.
- Une fusion par `GITHUB_TOKEN` ne déclenche aucun workflow sur `main` : relancer par `workflow_dispatch`. Un commit par `GITHUB_TOKEN` sur une PR la bloque (checks en attente d'approbation), même après une relance verte : pousser un commit d'agent.
- Fusion automatique sans checks exigés : GitHub fusionne tout de suite. Ne pas l'activer dans un tel repo.
- Un job déplacé dans un workflow réutilisable change de nom de check (`appelant / appelé`) : rulesets à modifier. Préférer les actions composites.
- Un check jamais lancé n'est pas proposé dans le ruleset : le faire tourner une fois avant de l'exiger.
- Une autre session a pu modifier ce fichier : le relire avant d'ouvrir ou de fusionner une PR.
- Sans `version.set`, le plugin ktlint utilise son propre moteur : verdicts différents de la ligne de commande.
- Hook `.claude/hooks/regles-communes.sh` : identique dans tous les repos ; il n'injecte ce fichier en entier que sous 9 000 octets.
- PR dépendantes (CHANGELOG, sommaire des ADR) : après la première fusion, mettre la seconde à jour avec `main` et garder les deux entrées.
