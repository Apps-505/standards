# Standards Apps-505

Règles et outils partagés par les projets de l'organisation Apps-505 (`click2play`, `papayo-reloaded`).

## Contenu

| Élément | Rôle | État |
|---|---|---|
| [`RULES.md`](RULES.md) | Sommaire des règles communes : quoi lire selon le travail, étapes de chaque demande | En vigueur |
| [`regles/`](regles/) | Règles communes en vigueur, un fichier par sujet : façon de travailler, code, design, Git et PR, CI, publication | En vigueur |
| [`PROPOSITIONS.md`](PROPOSITIONS.md) | Propositions et questions en attente de décision du propriétaire | En cours |
| [`CHANGELOG.md`](CHANGELOG.md) | Historique des règles | À jour |
| [`titre-pr.yml`](.github/workflows/titre-pr.yml) | Workflow réutilisable : vérifie le titre des PR (Conventional Commits) | Prêt |
| [Actions de CI partagées](#actions-de-ci-partagées) | Étapes communes des CI des applis : préparation, version, clé de test, émulateur, Dependabot | Prêt |
| [`verifier-decoupage`](#contrôle-du-découpage) | Action de CI, utilisable aussi en local : noms des fichiers et du code, taille des fichiers | Prêt |
| [`verifier-robustesse`](#contrôle-de-la-robustesse) | Action de CI, utilisable aussi en local : échecs silencieux, ViewModels sans test, imports entre couches, `@Suppress` sans raison | Prêt |
| [`release-android.yml`](#release-commune) | Workflow réutilisable : compile les APK et les joint à la Release GitHub | Prêt |
| [`captures-reference.yml`](#captures-de-référence) | Workflow réutilisable : enregistre et committe les captures des tests d'écran et les schémas Room | Prêt |
| [`configs/`](#fichiers-communs) | `.editorconfig` (ktlint) et `detekt.yml`, `detekt-compose.yml` communs aux applis | Prêt |
| [`generer-cle-debug.yml`](.github/workflows/generer-cle-debug.yml) | Génère la clé de signature de test Android et l'enregistre dans les secrets de l'organisation (à lancer une fois) | Prêt |
| [Hook de démarrage](#hook-de-démarrage-des-sessions-claude-code) | Charge `RULES.md` et `regles/travail.md` dans chaque session Claude Code des repos, avertit s'il est inaccessible | Prêt |
| [Hook de rappel](#hook-de-rappel-des-règles) | Donne à l'agent le fichier de règles qui concerne son action, au moment où il s'y met | Prêt |
| [Hook Maven Central](#hook-de-téléchargement-maven-central) | Évite les refus de Maven Central dans les sessions cloud | Prêt |
| [`copies/`](#fichiers-communs) | Fichiers identiques dans toutes les applis : hook de démarrage, procédures pour les agents, modèles de PR, d'évolution et d'ADR | Prêt |

## Modifier une règle

Toute modification passe par une pull request dans ce repo. Une règle propre à un seul projet reste dans le repo de ce projet.

`RULES.md` reste un sommaire court : une règle va dans le fichier de `regles/` qui traite son sujet. Nouveau sujet : créer le fichier et l'ajouter au tableau de `RULES.md` ; le hook de démarrage le trouve là, sans modification ; pour qu'il soit aussi rappelé au bon moment, ajouter ses cas dans [`rappel-regles.sh`](copies/.claude/hooks/rappel-regles.sh). Les numéros de sections (§) ne changent pas : des workflows, des configurations et des ADR les citent.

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

Hors d'un événement `pull_request` (relance par `workflow_dispatch`, par exemple), l'appelant fournit le titre de la PR par l'entrée `titre` :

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
| [`verifier-schema-room`](.github/actions/verifier-schema-room/action.yml) | Échoue si le schéma Room n'est pas enregistré, ou si un schéma déjà sur `main` est modifié | après une compilation ; `fetch-depth: 0` |
| [`verifier-copies`](.github/actions/verifier-copies/action.yml) | Échoue si un [fichier commun](#fichiers-communs) est absent ou diffère de sa référence ([`copies/`](copies/), [`configs/`](configs/)) | après `actions/checkout` |
| [`portee-ci`](#ci-allégée-sur-les-pr) | Dit ce qu'une PR oblige à vérifier : `code` (compilation et tests), `base` (émulateur) | `fetch-depth: 2` ; `.github/portee-ci.txt` dans l'appli |
| [`dependabot-fusion-auto`](.github/actions/dependabot-fusion-auto/action.yml) | Fusion automatique des PR de Dependabot sans version majeure | job limité à `dependabot[bot]` ; `contents: write`, `pull-requests: write` |
| [`dependabot-relancer-ci`](.github/actions/dependabot-relancer-ci/action.yml) | Relance la CI sur `main` après une fusion automatique | workflow `workflow_run` ; `actions: write` |
| [`nettoyer-branches`](#nettoyage-des-branches) | Supprime les branches terminées et signale les autres | `contents: write`, `pull-requests: read` |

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

### CI allégée sur les PR

Un premier job appelle l'action [`portee-ci`](.github/actions/portee-ci/action.yml), qui classe les fichiers modifiés ; les autres jobs en dépendent :

```yaml
  portee:
    name: Portée
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      code: ${{ steps.portee.outputs.code }}
      base: ${{ steps.portee.outputs.base }}
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 2
      - uses: Apps-505/standards/.github/actions/portee-ci@main
        id: portee

  build:
    needs: portee
    if: ${{ !cancelled() && needs.portee.outputs.code != 'false' }}   # émulateur : outputs.base
```

| Fichiers modifiés | Compilation et tests | Émulateur |
|---|---|---|
| Documentation seule (`*.md` à la racine, `docs/`, formulaires d'issues) | non | non |
| [Fichiers communs](#fichiers-communs) de `copies/` | oui, pour les comparer à leur référence | non |
| Chemins `sans-base` de l'appli | oui | non |
| Tout le reste, même nouveau | oui | oui |

- Chaque appli liste ses chemins dans `.github/portee-ci.txt` (`documentation`, `sans-base`), avec des lignes `exemple` vérifiées à chaque passage. Format : en-tête de [`portee.sh`](.github/actions/portee-ci/portee.sh). Essai, depuis la racine de l'appli : `../standards/.github/actions/portee-ci/portee.sh --essai`.
- Hors PR (`main`, publication, à la demande), tout est vérifié.
- Un job sauté par une condition compte comme réussi pour le ruleset, contrairement à un workflow filtré par `paths`, qui bloque la PR. Garder `!= 'false'` : si le tri échoue, les jobs tournent.

## Contrôle du découpage

L'action [`verifier-decoupage`](.github/actions/verifier-decoupage/action.yml) applique [`regles/code.md`](regles/code.md#découpage-et-noms), § 4 : fichiers Kotlin homonymes et nom du jeu absent bloquent la CI, un fichier de plus de 300 lignes donne un avertissement. Chaque message indique le nom attendu, pour qu'un agent corrige sans chercher la règle.

```yaml
      - uses: Apps-505/standards/.github/actions/verifier-decoupage@main
        with:
          jeux: papayoo skyjo   # seulement pour une appli à plusieurs jeux
```

Appelée par click2play et tableur-plus, pas par papayo-reloaded ni skyjobar, en stand-by. Ses tests ([`test_decoupage.py`](.github/actions/verifier-decoupage/test_decoupage.py)) tournent avant chaque passage.

## Contrôle de la robustesse

L'action [`verifier-robustesse`](.github/actions/verifier-robustesse/action.yml) applique [`regles/code.md`](regles/code.md#robustesse), § 5 : échec avalé ou annulation masquée dans un ViewModel, ViewModel sans test, import interdit entre couches et `@Suppress` sans raison bloquent la CI. Chaque message dit comment corriger.

```yaml
      - uses: Apps-505/standards/.github/actions/verifier-robustesse@main
```

Appelée par les mêmes applis que le contrôle du découpage, et testée de la même façon ([`test_robustesse.py`](.github/actions/verifier-robustesse/test_robustesse.py)).

## Release commune

Chaque appli a un `.github/workflows/release.yml` qui appelle le workflow réutilisable [`release-android.yml`](.github/workflows/release-android.yml) :

```yaml
name: Release

on:
  release:
    types: [published]
  workflow_dispatch:        # essai à blanc, à la demande
  pull_request:             # essai à blanc quand ce fichier change
    paths: [.github/workflows/release.yml]

permissions:
  contents: write

jobs:
  apk:
    uses: Apps-505/standards/.github/workflows/release-android.yml@main
    with:
      appli: click2play
      verifications: ktlintCheck detekt verifyRoborazziDebug lintDebug
      propriete-version-name: appVersionName
      propriete-version-code: appVersionCode
    secrets: inherit
```

À la publication d'une Release, le workflow :

1. refuse une étiquette qui n'a pas la forme `vX.Y.Z`, ou un `CHANGELOG.md` sans section `## [X.Y.Z]` ;
2. lance les vérifications (tâches Gradle données par l'appli) ;
3. compile l'APK de test (clé de test), et l'APK release si les secrets `RELEASE_KEYSTORE_*` existent (non signé, il ne s'installerait pas) ;
4. les joint à la Release : `<appli>-X.Y.Z.apk` et `<appli>-X.Y.Z-release.apk` ;
5. en cas d'échec, ajoute en tête de la description « ⚠️ APK non joints » avec le lien vers l'exécution ; la ligne disparaît quand une relance réussit.

Les notes de version ne sont pas modifiées par le workflow. Hors publication (essai à blanc), les APK sont dans les artefacts de l'exécution.

### Publier une version (depuis un téléphone)

Avant la première version d'une appli : créer sa clé de publication, propre à cette appli, et la sauvegarder, avec le pas-à-pas du repo privé [`cles`](https://github.com/Apps-505/cles) ([`regles/publication.md`](regles/publication.md)).

1. Demander à un agent de **préparer la version X.Y.Z** (procédure `preparer-version`) : il ouvre une PR qui renomme « Non publié » en `## [X.Y.Z]` dans le CHANGELOG et met le `versionName` de `gradle.properties` à X.Y.Z. Attendre sa fusion.
2. Ouvrir la page des Releases du repo (ex. `https://github.com/Apps-505/click2play/releases/new`).
3. **Choose a tag** : taper `vX.Y.Z`, puis **Create new tag: vX.Y.Z on publish** (branche cible : `main`).
4. **Generate release notes**, relire le titre et les notes.
5. Pour une version d'essai, cocher **Set as a pre-release** (papayo-reloaded : pas de mise en production web).
6. **Publish release**. Les APK apparaissent dans la Release quelques minutes plus tard ; en cas d'échec, la description commence par « ⚠️ APK non joints ».

## Fichiers communs

Chaque appli garde une copie exacte des fichiers de référence, là où l'éditeur, Gradle, GitHub et Claude Code les lisent :

| Référence | Copie dans l'appli |
|---|---|
| [`configs/.editorconfig`](configs/.editorconfig) | `.editorconfig` |
| [`configs/detekt.yml`](configs/detekt.yml) | `config/detekt/detekt.yml` |
| [`configs/detekt-compose.yml`](configs/detekt-compose.yml) | `config/detekt/detekt-compose.yml`, vérifié seulement s'il est présent : papayo-reloaded et skyjobar, en stand-by, ne l'ont pas |
| Tout fichier de [`copies/`](copies/) | Même chemin, sans `copies/` |

`copies/` contient les hooks (démarrage, rappel, Maven Central) et les réglages Claude Code, les [procédures](#procédures-pour-les-agents), le modèle de PR, le formulaire d'évolution, le modèle d'ADR et le workflow de [nettoyage des branches](#nettoyage-des-branches) (ce repo en a la même copie dans `.github/workflows/`). Le formulaire de bug reste propre à chaque appli, avec les mêmes premières questions : ce qui se passe, étapes, comportement attendu, version, appareil.

La CI des applis appelle l'action [`verifier-copies`](.github/actions/verifier-copies/action.yml), qui échoue si une copie manque, diffère, ou a perdu son droit d'exécution. Son script sert aussi à mettre les copies à jour, depuis la racine de l'appli :

```bash
../standards/.github/actions/verifier-copies/copies.sh --copier
```

Changer un fichier commun : procédure [`synchroniser-standards`](copies/.claude/skills/synchroniser-standards/SKILL.md). La PR de ce repo d'abord, puis aussitôt une PR par appli ; entre les deux, les PR des applis sont rouges. Un nouveau fichier dans `copies/` est vérifié sans modifier l'action.

## Procédures pour les agents

Fichiers [`copies/.claude/skills/<nom>/SKILL.md`](copies/.claude/skills/), au format des *skills* de Claude Code : préparer une version, mettre à jour les captures, migrer la base, synchroniser les fichiers communs. Claude Code les charge dans les repos d'applis ; l'agent compare chaque demande à ces procédures, annonce celle qu'il suit et la déroule ([`regles/travail.md`](regles/travail.md), § 1). Le propriétaire peut aussi taper leur nom, par exemple `/preparer-version`.

Nouvelle procédure : créer son dossier dans `copies/.claude/skills/`, l'ajouter au tableau de `regles/travail.md`, puis synchroniser les applis. Ce sont des copies et non un plugin, car les sessions cloud de Claude Code n'ajoutent pas les catalogues de plugins déclarés par un repo.

## Nettoyage des branches

Le réglage GitHub *Automatically delete head branches* n'agit qu'à la fusion d'une PR, et les sessions cloud de Claude Code ne peuvent pas supprimer une branche. Le workflow « Nettoyage des branches » (`nettoyer-branches.yml`, commun à tous les repos) passe donc chaque lundi :

| Branche | Action |
|---|---|
| PR fusionnée | Supprimée |
| PR fermée sans fusion depuis plus de 10 jours | Supprimée |
| `essai/…` sans PR, sans modification depuis plus de 10 jours | Supprimée |
| Sans PR, entièrement contenue dans `main`, dernier commit de plus de 10 jours | Supprimée |
| Branche principale, protégée, ou liée à une PR ouverte | Gardée |
| Modifiée après la fin de sa PR, ou autre cas | Gardée et signalée |

- Le résumé de l'exécution (onglet Actions) donne la position (commit) de chaque branche supprimée : elle permet de la recréer. GitHub ne garde ni ce résumé ni les commits indéfiniment.
- Lancé à la main, c'est un passage à blanc, sauf si *Supprimer* est coché.
- Interrupteur commun : `ACTIF` dans [`action.yml`](.github/actions/nettoyer-branches/action.yml). À `false`, aucun repo ne supprime rien.
- GitHub suspend les passages automatiques d'un repo public sans activité depuis 60 jours : les réactiver dans l'onglet Actions.

## Captures de référence

Chaque appli a un `.github/workflows/screenshots.yml` qui appelle le workflow réutilisable [`captures-reference.yml`](.github/workflows/captures-reference.yml) :

```yaml
name: Captures de référence

on:
  workflow_dispatch:

permissions:
  contents: write
  pull-requests: write

jobs:
  captures:
    name: Captures
    uses: Apps-505/standards/.github/workflows/captures-reference.yml@main
    with:
      taches: :app:recordRoborazziDebug
      captures: app/src/test/screenshots
      schemas: app/schemas
```

À lancer sur la **branche de la PR**, après une modification volontaire de l'interface ou du schéma Room : onglet *Actions* → *Captures de référence* → *Run workflow* → choisir la branche. Le workflow :

1. refuse la branche principale ;
2. enregistre les captures et les schémas, et refuse de modifier un schéma déjà sur `main` ;
3. pousse un commit sur la branche si quelque chose a changé ;
4. commente la PR avec les images qui diffèrent de `main`, avant et après : un seul commentaire, mis à jour à chaque passage. **Chaque image est à vérifier.**

Ensuite, **un agent vérifie les images puis pousse un commit** sur la branche (`git commit --allow-empty` s'il n'y a rien à corriger) : il lance la CI et débloque la PR. Sur le commit du robot, GitHub laisse les checks en attente d'approbation, et une relance par `workflow_dispatch` ne débloque pas la PR même si elle est verte. La fusion automatique ne peut donc pas partir avant la vérification des images.

Les images du commentaire viennent de `raw.githubusercontent.com` : le repo doit être public.

## Hook de démarrage des sessions Claude Code

Chaque repo contient `.claude/hooks/regles-communes.sh`, déclaré dans `.claude/settings.json` (événement `SessionStart`, synchrone). À chaque session, il télécharge les règles depuis la branche `main` de ce repo :

- `RULES.md` et `regles/travail.md` sont ajoutés au contexte de l'agent. Au-delà de 9 000 octets à eux deux (Claude Code tronque les sorties de hook vers 10 000 caractères), seul `RULES.md` est ajouté ;
- tous les fichiers `regles/*.md` cités dans `RULES.md` sont copiés dans un dossier local, indiqué à l'agent, qui lit ceux dont il a besoin ;
- `RULES.md` ou `regles/travail.md` inaccessible (délai de 8 secondes par téléchargement) : un message « ⚠️ Règles communes inaccessibles » s'affiche dans la session, et l'agent doit commencer sa réponse par cet avertissement. Un autre fichier manquant est signalé à l'agent.

Le script de référence est dans [`copies/`](copies/.claude/hooks/regles-communes.sh) (voir [Fichiers communs](#fichiers-communs)). Les autres assistants de code ne lisent pas ce hook : ils suivent la consigne du `AGENTS.md`.

## Hook de rappel des règles

`.claude/hooks/rappel-regles.sh` (événement `PreToolUse`) évite qu'un agent oublie de lire un fichier de règles. La première fois qu'une action concerne un fichier, elle est suspendue, l'agent reçoit le texte des règles, puis relance son action ; les suivantes passent sans arrêt. Fichiers trop longs pour un seul message (9 000 octets) : ils sont donnés l'un après l'autre, à chaque relance. Avec `variantes.md`, il cite aussi la liste `docs/AJOUTER.md` de l'appli, si elle existe.

| Action de l'agent | Règles fournies |
|---|---|
| Modifier du Kotlin, un script Gradle, une ressource ou un schéma Room | `code.md`, `pieges-code.md`, puis `tests.md` |
| Modifier un écran, un widget, un texte ou une image (`feature/`, `ui/`, `widget/`, `res/`, `composeResources/`), hors tests, ViewModels et modules Koin | `design.md` et `pages.md`, en plus des précédentes pour du Kotlin ou `res/` |
| Appli de jeux : modifier un fichier `*Variant*.kt` ou les règles d'un jeu (`domain/…/rules/`) | Les mêmes, puis `variantes.md` |
| Modifier le test du site, un fichier d'exemple ou une capture | `tests.md` |
| Modifier `.github/`, `.claude/`, `libs.versions.toml`, `.editorconfig` ou `detekt.yml` | `ci.md` |
| Créer une branche, pousser, ouvrir ou fusionner une PR | `git-pr.md` |
| Modifier `gradle.properties` ou un workflow de release, créer une étiquette ou une Release, toucher à une clé de signature | `publication.md` |

- Le rappel est refait dans une nouvelle session, après un résumé du contexte, et une fois pour chaque sous-agent.
- Il lit les copies téléchargées au démarrage. Règles indisponibles, `jq` absent ou cas non reconnu : l'action passe.
- Les écritures faites depuis le terminal (`sed`, redirection, script) sont repérées d'après le texte de la commande, donc sans garantie complète. Un script qui ne cite pas le fichier modifié échappe au rappel.
- Il n'agit que dans Claude Code, pour une session ouverte dans un repo d'Apps-505.

Dans ce repo, `.claude/settings.json`, `.claude/hooks` et la procédure `synchroniser-standards` sont des liens vers [`copies/.claude/`](copies/.claude/) : une seule version à tenir à jour. Les règles fournies sont celles de `main`, pas celles de la branche en cours.

## Hook de téléchargement Maven Central

Dans les sessions cloud, Maven Central limite les requêtes et répond parfois 404 à tort : Gradle conclut que le module n'existe pas et la compilation échoue. `.claude/hooks/maven-central.sh` (événement `SessionStart`) copie [`maven-central.gradle`](copies/.claude/gradle/maven-central.gradle) dans le dossier `init.d` de Gradle :

- le [miroir hébergé sur Google Cloud](https://storage-download.googleapis.com/maven-central/index.html) remplace Maven Central, interrogé ensuite pour les modules que le miroir n'a pas ;
- Robolectric, qui télécharge lui-même les images d'Android, passe aussi par le miroir ;
- sans effet hors d'une session cloud, ni en CI : ce miroir n'est pas un produit pris en charge par Google, il ne doit pas entrer dans les APK publiés.

## Détails techniques

Précisions sur les règles de [`regles/`](regles/), à consulter quand on touche au sujet. Les décisions et leurs raisons sont dans les ADR de chaque repo (papayo-reloaded : ADR 0016 à 0019).

- **Ruleset de `main`** : la branche n'a pas à être à jour avec `main` avant la fusion. Les administrateurs peuvent contourner la règle, uniquement depuis une PR.
- **Modèles GitHub** : modèle de PR et formulaire d'évolution communs ([`copies/.github/`](copies/.github/)) ; formulaire de bug propre à chaque appli.
- **CI Android** : ktlint + detekt → build debug → tests et captures → Kover → lint Android → build release (R8) → tests instrumentés.
- **Dependabot** : une PR qui contient au moins une version majeure attend le propriétaire en entier ; les versions sont lues dans les métadonnées de Dependabot, ou dans la description de la PR pour les PR groupées. Après une fusion automatique, la CI (et la mise en ligne de test) est relancée sur `main` par `workflow_dispatch`.
- **Numéro de version** : `versionCode` = `git rev-list --count HEAD`, calculé par la CI avec `fetch-depth: 0` et passé à Gradle ; 1 en compilation locale.
- **ktlint** : version du moteur dans le catalogue (`ktlint = "x.y.z"`), passée au plugin par `version.set(libs.versions.ktlint)`. Même version dans toutes les applis, 2.0.0 depuis le 2026-12-23 (plugin ktlint-gradle 15 ou plus).

## Version des workflows réutilisables

Les repos appellent la branche `main` de ce repo (`@main`), sans étiquette de version : les agents ne peuvent pas déplacer une étiquette, et `main` est protégée (PR et CI verte obligatoires).

- Une modification fusionnée ici s'applique aussitôt à tous les repos : elle doit rester compatible avec les appels existants (entrée facultative plutôt qu'obligatoire, par exemple).
- Un changement qui casse l'existant se fait en deux temps : d'abord rendre les repos compatibles, puis changer le workflow ici.

## Licence

Tous droits réservés : voir [`LICENSE`](LICENSE). Les éléments de tiers gardent leur licence.
