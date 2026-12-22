# Standards Apps-505

Règles et outils partagés par les projets de l'organisation Apps-505 (`click2play`, `papayo-reloaded`).

## Contenu

| Élément | Rôle | État |
|---|---|---|
| [`RULES.md`](RULES.md) | Règles communes : façon de travailler, code, tests, Git, publication | En cours |
| Workflows réutilisables | CI Android, CI web, release | À venir |
| Configs partagées | `.editorconfig`, detekt, ktlint | À venir |
| [`generer-cle-debug.yml`](.github/workflows/generer-cle-debug.yml) | Génère la clé de signature de test Android et l'enregistre dans les secrets de l'organisation (à lancer une fois) | Prêt |
| Plugin Claude Code | Règles et procédures pour les agents | À venir |

## Modifier une règle

Toute modification passe par une pull request dans ce repo. Une règle propre à un seul projet reste dans le repo de ce projet.
