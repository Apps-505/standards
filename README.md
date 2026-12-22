# Standards Apps-505

Règles et outils partagés par les projets de l'organisation Apps-505 (`click2play`, `papayo-reloaded`).

## Contenu

| Élément | Rôle | État |
|---|---|---|
| [`RULES.md`](RULES.md) | Règles communes : façon de travailler, code, tests, Git, publication | En cours |
| [`titre-pr.yml`](.github/workflows/titre-pr.yml) | Workflow réutilisable : vérifie le titre des PR (Conventional Commits) | Prêt (`v1`) |
| Workflows réutilisables | CI Android, CI web, release | À venir |
| Configs partagées | `.editorconfig`, detekt, ktlint | À venir |
| [`generer-cle-debug.yml`](.github/workflows/generer-cle-debug.yml) | Génère la clé de signature de test Android et l'enregistre dans les secrets de l'organisation (à lancer une fois) | Prêt |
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
    uses: Apps-505/standards/.github/workflows/titre-pr.yml@v1
```

Le check à exiger dans le ruleset de `main` s'appelle « PR / Titre de la PR ».

Hors d'un événement `pull_request` (relance par `workflow_dispatch` après un commit poussé par un workflow, par exemple), l'appelant fournit le titre de la PR par l'entrée `titre` :

```yaml
    uses: Apps-505/standards/.github/workflows/titre-pr.yml@v1
    with:
      titre: ${{ needs.pr.outputs.titre }}
```

## Versions des workflows réutilisables

Les repos appellent une étiquette (`v1`), pas `main` : une modification ici ne change leur CI qu'au moment voulu.

- Correctif ou ajout compatible : fusionner, puis déplacer l'étiquette `v1` sur le nouveau commit.
- Changement qui casse l'existant (nouveau format exigé, par exemple) : nouvelle étiquette `v2`, puis mise à jour des repos un par un.
