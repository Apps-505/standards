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
- Réponse du propriétaire qui précise une règle : la reporter aussitôt (doc fonctionnelle du projet, ou règles communes).
- **Proposer** les bonnes pratiques utiles, sans les imposer.
- Action manuelle demandée au propriétaire : pas-à-pas faisable sur navigateur mobile, avec lien direct.
- Vérifier que l'étape précédente a réussi (CI, secrets, réglages) avant la suivante.
- N'accepter que les licences expressément autorisées par le propriétaire.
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

- Documentation technique maintenue à jour en même temps que les évolutions : chercher dans toute la documentation les passages concernés, les corriger, retirer ce qui est devenu faux.
- Décision structurante : un **ADR** dans `docs/adr/`. Modèle : `docs/adr/template.md`. Jamais réécrit : un nouvel ADR le remplace ou le complète.
- Chaque repo a un `AGENTS.md` (renvoi aux règles communes et règles propres au projet) et un `CLAUDE.md` qui l'importe.
- `README.md`, `CHANGELOG.md` (Keep a Changelog, section « Non publié »), `docs/ARCHITECTURE.md`, `docs/GUIDE.md`, `docs/adr/`.
