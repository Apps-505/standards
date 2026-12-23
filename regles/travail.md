# Façon de travailler

À lire à chaque demande. Sommaire : [`RULES.md`](../RULES.md).

## 1. Façon de travailler

- **Ne rien déduire** : relever les ambiguïtés (valeurs par défaut, cas vides ou limites, existant, données enregistrées, Android et web).
- **Questions avant d'implémenter**, groupées et numérotées, avec options et une recommandée, pour que le propriétaire puisse répondre « j'accepte toutes les recommandations ». Ne jamais choisir une règle fonctionnelle à sa place.
- Point apparu en cours de route : s'arrêter et demander.
- Réponse du propriétaire qui précise une règle : la reporter aussitôt (doc fonctionnelle du projet, ou règles communes).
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

## 11. Documentation (même commit que le code)

- Documentation technique maintenue à jour en même temps que les évolutions : chercher dans toute la documentation les passages concernés, les corriger, retirer ce qui est devenu faux. Un ADR ne se réécrit pas (§ 4).
- Chaque repo a un `AGENTS.md` (renvoi aux règles communes et règles propres au projet) et un `CLAUDE.md` qui l'importe.
- `README.md`, `CHANGELOG.md` (Keep a Changelog, section « Non publié »), `docs/ARCHITECTURE.md`, `docs/GUIDE.md`, `docs/adr/`.
