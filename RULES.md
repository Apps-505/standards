# Règles communes des projets Apps-505

> **Version 1** : décisions du propriétaire du 2026-12-22 intégrées.
> Sources : `click2play` (README, ADR, CI), `papayo-reloaded` (AGENTS.md, ADR, CI), préférences enregistrées dans Claude.
> Légende : ✅ commune aux deux repos · 🟡 dans un seul repo, proposée comme commune · ❓ divergence à arbitrer.

## 1. Façon de travailler avec les agents (Claude et autres)

Les projets sont développés par des agents, à la demande du propriétaire, qui ne modifie pas le code lui-même.

- ✅ **Ne rien déduire.** Avant d'écrire du code, relire la demande et lister ses ambiguïtés (valeurs par défaut, cas vides, cas limites, interaction avec l'existant, données déjà enregistrées, versions web et Android).
- ✅ **Poser les questions avant d'implémenter**, avec des options claires et, si utile, une option recommandée. Ne jamais choisir une règle fonctionnelle à la place du propriétaire, même « évidente ».
- 🟡 Si un point n'apparaît qu'en cours de route : s'arrêter et demander. Une décision purement technique prise malgré tout est **signalée explicitement** dans le compte rendu.
- 🟡 Une réponse du propriétaire qui précise une règle fonctionnelle est reportée aussitôt dans la doc fonctionnelle du projet.
- ✅ Suivre les bonnes pratiques du domaine (Kotlin, Android, Compose Multiplatform, web) et **proposer** celles qui seraient utiles, sans les imposer.
- 🟡 Un travail n'est terminé que lorsque la CI est verte.

### Déroulement d'une demande

- ✅ **Plan d'abord.** Pour un travail en plusieurs étapes, l'agent propose les étapes et ses recommandations ; le propriétaire valide ; l'agent exécute.
- ✅ **Questions groupées et numérotées**, chacune avec une option recommandée, pour que le propriétaire puisse répondre « j'accepte toutes les recommandations ».
- ✅ **Suivi depuis un téléphone.** Une action manuelle demandée au propriétaire est décrite pas à pas, faisable depuis un navigateur mobile, avec un lien direct vers la page concernée.
- ✅ **Vérifier avant de continuer.** Contrôler que l'étape précédente a réussi (CI, secrets, réglages) avant de commencer la suivante.
- ✅ **Fusion par le propriétaire.** L'agent ouvre la PR et ne la fusionne pas. Seule exception : la fusion automatique des mises à jour de dépendances (section 9).
- ✅ **Finir par les actions attendues.** Le compte rendu se termine par ce que le propriétaire doit faire, dans l'ordre (par exemple, quelle PR fusionner en premier).
- ✅ **Travail en parallèle.** Une session par sujet, chacune avec un périmètre de fichiers distinct, annoncé au départ.

### Application dans chaque repo

- ✅ Chaque repo a un `AGENTS.md`, qui demande de lire ce fichier et contient les règles propres au projet, et un `CLAUDE.md`, qui renvoie vers `AGENTS.md`.
- ✅ Si une règle du projet contredit une règle commune, l'agent le signale et demande laquelle suivre.

## 2. Langue

- ✅ Documentation, commentaires, ADR, CHANGELOG, templates GitHub : **en français**.
- 🟡 Textes de l'application : français et anglais (`values/` + `values-fr/`).
- ✅ Titres de PR et messages de commit : **Conventional Commits**, description en français. Exemple : `feat(web): ajoute l'export de sauvegarde`. Types : `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `build`, `chore`.

## 3. Stack et versions

- ✅ Kotlin, Gradle Kotlin DSL, **catalogue de versions** `gradle/libs.versions.toml`.
- ✅ JDK 17 (Temurin) ; `minSdk 31`, `targetSdk 37`.
- ✅ Compose et Room pour la base.
- ✅ Injection de dépendances : **Koin** (compatible Kotlin Multiplatform). click2play passe de Hilt à Koin (migration à planifier).
- 🟡 Version web : Kotlin Multiplatform + Compose Multiplatform, cible `wasmJs`.
- ✅ Versions de la chaîne d'outils (Kotlin, AGP, KSP, Gradle, Compose, detekt, ktlint) **alignées** entre les repos. Un repo ne reste en arrière que si un ADR explique pourquoi.

## 4. Architecture

- ✅ Architecture en couches ; la logique métier reste hors des écrans.
- 🟡 Les règles métier sont dans un module `domain` en Kotlin pur (fonctions pures, testées).
- ✅ Toute décision structurante fait l'objet d'un **ADR** dans `docs/adr/`. Un ADR n'est jamais réécrit : un nouvel ADR le remplace (statut « Remplacée par … »).
- 🟡 Modèle d'ADR commun (`docs/adr/template.md`).

## 5. Qualité du code

- ✅ **ktlint** (via `org.jlleitschuh.gradle.ktlint`) et **detekt 1.23.8**, config dans `config/detekt/detekt.yml`. Les deux bloquent la CI.
- ✅ `.editorconfig` commun.
- ✅ Style ktlint : **`android_studio`** (`ktlint_code_style = android_studio` dans `.editorconfig`).
- ❓ Les deux fichiers `detekt.yml` sont différents : les fusionner en une config commune ?
- 🟡 Versions des outils d'analyse figées, pour qu'un même code donne toujours le même verdict.

## 6. Tests

- ✅ Tests unitaires pour toute règle nouvelle ou modifiée.
- ✅ Captures **Roborazzi** pour tout écran nouveau ou modifié. Les références ne sont mises à jour que volontairement, puis chaque image modifiée est vérifiée.
- ✅ Tests instrumentés (émulateur au `minSdk`) pour la base : requêtes, migrations.
- ✅ Couverture mesurée avec **Kover**.
- 🟡 Seuil de couverture : 90 % sur `domain` (papayo-reloaded). ❓ Seuil commun ?
- 🟡 Test de fumée (Playwright) pour la version web.

## 7. Données

- ✅ Tout changement de schéma Room incrémente la version, avec une **migration explicite et testée**. Pas de `fallbackToDestructiveMigration`.
- ✅ Schémas Room exportés et committés ; un schéma publié ne change jamais.
- 🟡 Une sauvegarde faite par une version publiée doit toujours rester importable (fichiers de référence testés).

## 8. Git, PR et CI

- ✅ Toute modification de `main` passe par une PR dont la CI est verte.
- ✅ Fusion en **squash** uniquement : une PR = un commit, avec le titre de la PR. Le format du titre est vérifié par la CI.
- ✅ Template de PR avec checklist : CI, tests, captures, migration, CHANGELOG, doc/ADR.
- ✅ Templates d'issues : bug, demande de fonctionnalité.
- ✅ CI GitHub Actions : ktlint + detekt → build debug → tests et captures → Kover → lint Android → build release (R8) → tests instrumentés.
- ✅ Jamais de secret dans le dépôt ni dans les échanges : les clés vont dans les secrets GitHub.
- ✅ `main` protégée par un ruleset : PR obligatoire, CI verte exigée, pas de force-push ni de suppression.

## 9. Dépendances

- ✅ Mises à jour hebdomadaires automatiques (Dependabot) : Gradle et actions GitHub.
- ✅ Regroupement : **une seule PR** pour toutes les dépendances Gradle, une pour les actions GitHub, une par dossier npm.
- ✅ **Fusion automatique** des versions mineures et des correctifs quand la CI est verte. Les versions majeures sont validées par le propriétaire.
- 🟡 Option à étudier : remplacer Dependabot par Renovate (preset partagé entre les repos).

## 10. Versions et publication

- ✅ **SemVer** ; `versionCode` toujours croissant.
- ✅ `CHANGELOG.md` au format **Keep a Changelog**, section « Non publié » remplie dans la même PR que le changement.
- ✅ Une étiquette `vX.Y.Z` déclenche `release.yml`, qui crée la Release GitHub avec les APK.
- ✅ `versionCode` = nombre de commits, calculé par la CI (`fetch-depth: 0`). `versionName` = étiquette `vX.Y.Z`.
- ✅ Signature des versions de test : clé de debug fixe, pour installer une version par-dessus l'autre. Elle est rangée dans les **secrets GitHub**, jamais dans le dépôt, puisque les repos sont publics (remplacement de l'ancienne clé committée en cours).
- ✅ Signature release : secrets `RELEASE_KEYSTORE_*`. La clé doit être créée et sauvegardée avant toute publication sur Google Play.

## 11. Documentation (dans le même commit que le code)

- ✅ `README.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md`, `docs/GUIDE.md` (guide utilisateur), `docs/adr/`.
- 🟡 `docs/REGLES.md` : règles fonctionnelles, qui font foi en cas d'écart avec le code.

---

## Spécifique à un projet (reste dans le repo concerné)

- **papayo-reloaded** : règles du jeu (`docs/REGLES.md`), déploiement Cloudflare Pages (`web.yml`), workflow « Screenshot references », sauvegardes JSON (ADR 0010).
- **click2play** : règles d'appui sur le widget, focus audio, format de découpage (ADR 0002 à 0005).
