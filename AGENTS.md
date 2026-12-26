# Règles de travail des agents (Claude et autres assistants de code)

## Règles communes : à lire en premier

Ce repo contient les règles communes des projets Apps-505 et s'y conforme : lire le sommaire [`RULES.md`](RULES.md), puis les fichiers de `regles/` qu'il indique selon le travail. Dans Claude Code, des hooks les chargent au démarrage puis au moment utile, dans leur version de `main` ([README](README.md#hook-de-démarrage-des-sessions-claude-code)).

## Propre à standards

- Tout changement touche toutes les applis (click2play, tableur-plus, papayo-reloaded, skyjobar) : workflows et actions sont appelés sur `@main`, donc actifs dès la fusion.
- Fichier commun (`copies/`, `configs/`) : ce repo d'abord, puis aussitôt une PR par appli, dont la CI est rouge entre-temps. Procédure `synchroniser-standards`. Les autres procédures ne concernent que les applis.
- `.claude/` ne contient que des liens vers `copies/.claude/` : modifier la référence, jamais remplacer un lien par une copie.
- Modifier une règle : [README](README.md#modifier-une-règle). Une règle ne figure qu'à un seul endroit.
- Pas de code d'appli ni de compilation ici : l'effet d'un changement se vérifie sur les applis.
