# Standards Apps-505

Règles et outils partagés par les projets de l'organisation Apps-505 (`click2play`, `papayo-reloaded`).

## Contenu

| Élément | Rôle | État |
|---|---|---|
| [`RULES.md`](RULES.md) | Règles communes en vigueur, pour les agents : façon de travailler, code, tests, Git, publication, pièges connus | En vigueur |
| [`PROPOSITIONS.md`](PROPOSITIONS.md) | Propositions et questions en attente de décision du propriétaire | En cours |
| [`CHANGELOG.md`](CHANGELOG.md) | Historique des règles | À jour |
| [`titre-pr.yml`](.github/workflows/titre-pr.yml) | Workflow réutilisable : vérifie le titre des PR (Conventional Commits) | Prêt |
| [Actions de CI partagées](#actions-de-ci-partagées) | Étapes communes des CI des applis : préparation, version, clé de test, émulateur, Dependabot | Prêt |
| Release commune, « Screenshot references » partagé | Décidés le 2026-12-22 (voir CHANGELOG) | À venir |
| Configs partagées | `.editorconfig`, detekt, ktlint | À venir |
| [`generer-cle-debug.yml`](.github/workflows/generer-cle-debug.yml) | Génère la clé de signature de test Android et l'enregistre dans les secrets de l'organisation (à lancer une fois) | Prêt |
| Hook de démarrage | Charge `RULES.md` dans chaque session Claude Code des repos, avertit s'il est inaccessible | Prêt |
| Plugin Claude Code | Règles et procédures pour les agents | À venir |

## Modifier une règle

Toute modification passe par une pull request dans ce repo. Une règle propre à un seul projet reste dans le repo de ce projet.

## Vérifier le titre des PR

Dans chaque repo, un fichier `.github/workflows/titre-pr.yml` :

```yaml
name: Titre de la PR

on:
  pull_request:
    types: [opened, edited, synchronize, reopened]

permissions: {}

jobs:
  titre:
    name: PR
    uses: Apps-505/standards/.github/workflows/titre-pr.yml@main
```

Le check à exiger dans le ruleset de `main` s'appelle « PR / Titre de la PR ».

Hors d'un événement `pull_request` (relance par `workflow_dispatch` après un commit poussé par un workflow, par exemple), l'appelant fournit le titre de la PR par l'entrée `titre` :

```yaml
    uses: Apps-505/standards/.github/workflows/titre-pr.yml@main
    with:
      titre: ${{ needs.pr.outputs.titre }}
```

## Actions de CI partagées

Étapes communes des CI des applis, sous forme d'**actions composites** : chaque repo garde ses propres jobs, donc les noms des checks exigés par son ruleset ne changent pas. Elles sont appelées sur `@main` : une modification doit rester compatible avec les appels existants.

| Action | Rôle | Prérequis |
|---|---|---|
| [`preparer-gradle`](.github/actions/preparer-gradle/action.yml) | JDK 17 (Temurin), Gradle avec cache, nouvelles tentatives de téléchargement (erreurs 429 de Maven Central) | après `actions/checkout` |
| [`version-android`](.github/actions/version-android/action.yml) | `VERSION_CODE` = nombre de commits, `VERSION_NAME` = étiquette sans le « v » | `fetch-depth: 0` |
| [`cle-signature-test`](.github/actions/cle-signature-test/action.yml) | Décode la clé de test et exporte `DEBUG_KEYSTORE_PATH` et `DEBUG_KEYSTORE_PASSWORD` | secrets `DEBUG_KEYSTORE_*` en entrée |
| [`tests-emulateur`](.github/actions/tests-emulateur/action.yml) | Tests instrumentés sur émulateur API 31, avec cache de l'émulateur | après `preparer-gradle` |
| [`dependabot-fusion-auto`](.github/actions/dependabot-fusion-auto/action.yml) | Fusion automatique des PR de Dependabot sans version majeure | job limité à `dependabot[bot]` ; `contents: write`, `pull-requests: write` |
| [`dependabot-relancer-ci`](.github/actions/dependabot-relancer-ci/action.yml) | Relance la CI sur `main` après une fusion automatique | workflow `workflow_run` ; `actions: write` |

Exemple de job de build :

```yaml
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0
      - uses: Apps-505/standards/.github/actions/preparer-gradle@main
      - uses: Apps-505/standards/.github/actions/version-android@main
      - uses: Apps-505/standards/.github/actions/cle-signature-test@main
        with:
          keystore-base64: ${{ secrets.DEBUG_KEYSTORE_BASE64 }}
          mot-de-passe: ${{ secrets.DEBUG_KEYSTORE_PASSWORD }}
      - run: ./gradlew assembleDebug -PappVersionCode="$VERSION_CODE"
```

Job de tests instrumentés :

```yaml
    steps:
      - uses: actions/checkout@v7
      - uses: Apps-505/standards/.github/actions/preparer-gradle@main
      - uses: Apps-505/standards/.github/actions/tests-emulateur@main
```

## Hook de démarrage des sessions Claude Code

Chaque repo d'appli contient `.claude/hooks/regles-communes.sh`, déclaré dans `.claude/settings.json` (événement `SessionStart`, synchrone). À chaque session, il télécharge `RULES.md` depuis la branche `main` de ce repo :

- fichier chargé : le texte est ajouté au contexte de l'agent ; au-delà de 9 000 octets (Claude Code tronque les sorties de hook vers 10 000 caractères), seuls l'introduction et la liste « À chaque demande » sont ajoutés, et l'agent lit le texte complet dans une copie locale ;
- fichier inaccessible (délai de 10 secondes) : un message « ⚠️ Règles communes inaccessibles » s'affiche dans la session, et l'agent doit commencer sa réponse par cet avertissement.

Le script est identique dans tous les repos : la version de référence est celle de [papayo-reloaded](https://github.com/Apps-505/papayo-reloaded/blob/main/.claude/hooks/regles-communes.sh). Une modification se reporte dans chaque repo. Les autres assistants de code ne lisent pas ce hook : ils suivent la consigne du `AGENTS.md`.

## Détails techniques

Précisions sur les règles de [`RULES.md`](RULES.md), à consulter quand on touche au sujet. Les décisions et leurs raisons sont dans les ADR de chaque repo (papayo-reloaded : ADR 0016 à 0019).

- **Ruleset de `main`** : la branche n'a pas à être à jour avec `main` avant la fusion. Les administrateurs peuvent contourner la règle, uniquement depuis une PR.
- **Templates** : template de PR avec checklist (CI, tests, captures, migration, CHANGELOG, doc/ADR) ; templates d'issues bug et demande de fonctionnalité.
- **CI Android** : ktlint + detekt → build debug → tests et captures → Kover → lint Android → build release (R8) → tests instrumentés.
- **Dependabot** : une PR qui contient au moins une version majeure attend le propriétaire en entier ; les versions sont lues dans les métadonnées de Dependabot, ou dans la description de la PR pour les PR groupées. Après une fusion automatique, la CI (et la mise en ligne de test) est relancée sur `main` par `workflow_dispatch`.
- **Numéro de version** : `versionCode` = `git rev-list --count HEAD`, calculé par la CI avec `fetch-depth: 0` et passé à Gradle ; 1 en compilation locale.
- **ktlint** : version du moteur dans le catalogue (`ktlint = "x.y.z"`), passée au plugin par `version.set(libs.versions.ktlint)`.

## Version des workflows réutilisables

Les repos appellent la branche `main` de ce repo (`@main`), sans étiquette de version : les agents ne peuvent pas déplacer une étiquette, et `main` est protégée (PR et CI verte obligatoires).

- Une modification fusionnée ici s'applique aussitôt à tous les repos : elle doit rester compatible avec les appels existants (entrée facultative plutôt qu'obligatoire, par exemple).
- Un changement qui casse l'existant se fait en deux temps : d'abord rendre les repos compatibles, puis changer le workflow ici.
