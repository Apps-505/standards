# Façon de travailler

À lire à chaque demande. Sommaire : [`RULES.md`](../RULES.md).

## 1. Façon de travailler

- **Procédures d'abord** : avant de répondre à une demande, la comparer aux [procédures](#procédures) ci-dessous, d'après le résultat attendu et non les mots employés.
  - Assez proche, même pour une partie de la demande : lire son fichier et la dérouler en entier. La réponse au propriétaire commence par « Procédure suivie : `<nom>` », même si elle ne contient que des questions.
  - Doute entre deux procédures, ou sur l'intention : demander.
  - Simple question sur le sujet : répondre, puis proposer la procédure.
- **Ne rien déduire** : relever les ambiguïtés (valeurs par défaut, cas vides ou limites, existant, données enregistrées, Android et web).
- **Questions avant d'implémenter**, groupées et numérotées, avec options et une recommandée, pour que le propriétaire puisse répondre « j'accepte toutes les recommandations ». Ne jamais choisir une règle fonctionnelle à sa place.
- Point apparu en cours de route : s'arrêter et demander.
- Réponse du propriétaire qui précise une règle : la reporter aussitôt (`docs/REGLES.md` du projet, ou règles communes).
- **Proposer** les bonnes pratiques utiles, sans les imposer.
- Action manuelle demandée au propriétaire : pas-à-pas faisable sur navigateur mobile, avec lien direct.
- Vérifier que l'étape précédente a réussi (CI, secrets, réglages) avant la suivante.
- N'accepter que les licences expressément autorisées par le propriétaire. Autorisée pour toutes les applis : celle du SDK Android (« Android Software Development Kit License Agreement »), pour les composants nécessaires à la compilation et aux tests.
- Une session par sujet, avec un périmètre de fichiers annoncé au départ.
- Jamais de secret dans le dépôt ni dans les échanges.
- Travail terminé = CI verte et PR fusionnée.

### Procédures

Fichiers `.claude/skills/<nom>/SKILL.md` de chaque appli (référence : [`copies/`](../copies/.claude/skills/)). Le propriétaire peut aussi taper `/<nom>`.

| Procédure | Demande |
|---|---|
| `preparer-version` | Préparer ou publier une version |
| `captures-reference` | Affichage modifié, tests d'écran à mettre à jour, PR bloquée après le commit du robot |
| `migration-room` | Nouvelle donnée à enregistrer, table ou colonne modifiée |
| `synchroniser-standards` | Fichier commun à modifier ou à remettre à jour dans les applis |

## 2. Langue

- Documentation, commentaires, ADR, CHANGELOG, templates : **en français**.
- Titres de PR et commits : **Conventional Commits**, description en français, ex. `feat(web): ajoute l'export de sauvegarde`. Types : `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `ci`, `build`, `chore`. Portée facultative ; `!` avant `:` si l'existant casse.
- Code : identifiants et noms de fichiers **en anglais**.
- Textes des applis : français et anglais.

## 11. Documentation (même commit que le code)

- **Documentation fonctionnelle et technique mise à jour avec chaque modification**, jamais dans une PR suivante : chercher dans toute la documentation les passages concernés, les corriger, retirer ce qui est devenu faux.
  - Fonctionnelle, si le comportement change : `docs/REGLES.md` (ce que l'appli doit faire : règles, calculs, cas limites) et `docs/GUIDE.md` (comment l'utilisateur s'en sert).
  - Technique, si la structure, les outils ou les commandes changent : `README.md`, `docs/ARCHITECTURE.md`, `AGENTS.md`, ADR.
- `docs/REGLES.md` fait foi : en cas d'écart, c'est le code qui est faux. Seul le propriétaire décide d'une règle.
- Décision structurante : un **ADR** dans `docs/adr/`. Modèle : `docs/adr/template.md`. Jamais réécrit : un nouvel ADR le remplace ou le complète.
- Chaque repo a un `AGENTS.md` (renvoi aux règles communes et règles propres au projet) et un `CLAUDE.md` qui l'importe.
- Présents dans chaque appli : `README.md`, `CHANGELOG.md` (Keep a Changelog, section « Non publié »), `docs/REGLES.md`, `docs/GUIDE.md`, `docs/ARCHITECTURE.md`, `docs/adr/`.

### Pièges et astuces

- **Quand** : un problème a demandé plusieurs essais, un outil se comporte autrement que prévu, ou une astuce évite une erreur. Noter ce qui a été vérifié et peut resservir, pas une simple faute de frappe ni une supposition.
- **Où** : toujours dans le repo `Apps-505/standards`, même trouvé dans une appli (il peut servir à l'autre) : [`pieges-code.md`](pieges-code.md) pour le code, les tests et les données ; sinon section « Pièges » du fichier de `regles/` qui traite le sujet, à créer en fin de fichier si elle manque. Un piège déjà noté est complété, pas répété.
- **Comment** : une puce courte, « situation : conséquence, puis quoi faire ». Nom de l'appli s'il n'en concerne qu'une. Piège devenu faux : le retirer.
- Travail en cours dans une appli : ouvrir une PR à part dans `standards` avant de terminer, et la citer dans le compte rendu. Accès impossible : donner le texte de la puce au propriétaire.
