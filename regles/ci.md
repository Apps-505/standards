# CI et dépendances

À lire avant de toucher aux workflows, aux actions partagées, au hook ou aux dépendances. Sommaire : [`RULES.md`](../RULES.md).

## 8. CI

- Titre vérifié par le workflow réutilisable [`titre-pr.yml`](../.github/workflows/titre-pr.yml), appelé sur `@main` (pas d'étiquette : les agents ne peuvent pas la déplacer) : toute modification doit rester compatible avec les appels existants.
- Étapes de CI communes : actions composites de ce repo ([`.github/actions/`](../.github/actions/)), appelées sur `@main`. Chaque repo garde ses jobs et leurs noms (ce sont les checks exigés). Une étape commune aux applis va dans une action, pas dans chaque workflow.
- Fichiers communs (hooks, procédures, modèles GitHub et d'ADR, `.editorconfig`, `detekt.yml`) : références dans [`copies/`](../copies/) et [`configs/`](../configs/), copies exactes dans les applis, vérifiées par la CI. Ne jamais modifier une copie : procédure `synchroniser-standards`.
- Sur une PR, la CI ne lance que l'utile (action `portee-ci`) ; sur `main`, tout est vérifié. Dans le doute, on teste : un chemin n'est ajouté à `.github/portee-ci.txt` que s'il est sans effet sur la base, avec un exemple.
- Machines GitHub Actions standard uniquement (`ubuntu-latest`) : les plus grosses sont payantes. Seule exception : macOS, en machine standard (`macos-26-intel`), pour les essais sur simulateur d'iPhone, lancés à la demande ([exemple](https://github.com/Apps-505/papayo-reloaded/blob/main/docs/adr/0024-essais-sur-telephones-simules.md)).

## 9. Dépendances

- Dependabot chaque semaine : une PR pour tout Gradle (les mises à jour dépendent les unes des autres), une pour les actions, une par dossier npm ; titres `build(deps):` / `ci(deps):`.
- Fusion automatique sans version majeure ; avec une majeure, la PR reste au propriétaire. En `0.x`, 0.5 → 0.6 compte comme majeure.

## Pièges

- Une fusion par `GITHUB_TOKEN` ne déclenche aucun workflow sur `main` : relancer par `workflow_dispatch`. Un commit par `GITHUB_TOKEN` sur une PR la bloque (checks en attente d'approbation), même après une relance verte : pousser un commit d'agent.
- Un job déplacé dans un workflow réutilisable change de nom de check (`appelant / appelé`) : rulesets à modifier. Préférer les actions composites.
- Un check jamais lancé n'est pas proposé dans le ruleset : le faire tourner une fois avant de l'exiger.
- Hook `.claude/hooks/regles-communes.sh` : il injecte `RULES.md` et `regles/travail.md` (9 000 octets au plus à eux deux) et copie en local les autres fichiers cités dans `RULES.md`. `rappel-regles.sh` les donne au moment utile : fichier de règles ajouté ou « Quoi lire » modifié, revoir ses cas.
- Compilation dans une session cloud : Maven Central y répond par moments 404 ou 429 (« Could not find… », jamais sur le même module). Ne pas toucher au projet : remplacer l'adresse par le miroir de Google, `https://maven-central.storage-download.googleapis.com/maven2/`, dans un script d'initialisation Gradle local (`-I`), et par la propriété `robolectric.dependency.repo.url` pour les tests.
