# Propositions en attente de décision

Ces points **ne s'appliquent pas** tant que le propriétaire ne les a pas tranchés. Une proposition acceptée passe dans [`RULES.md`](RULES.md) ; une proposition refusée est retirée d'ici. Les deux sont notées dans [`CHANGELOG.md`](CHANGELOG.md).

## Règles d'un seul projet, à généraliser ?

Elles s'appliquent dans le projet cité (voir son `AGENTS.md`), pas encore dans les autres.

- Règles métier dans un module `domain` en Kotlin pur (fonctions pures, testées) : papayo-reloaded.
- Seuil de couverture Kover de 90 % sur `domain` : papayo-reloaded. Quel seuil commun ?
- Test de fumée (Playwright) pour la version web : papayo-reloaded.
- Lancer aussi ce test dans WebKit (moteur de Safari), en plus de Chrome : pas encore en place. À décider une fois corrigée l'ouverture de la base de papayo-reloaded, constatée peu fiable dans WebKit sous Linux (non confirmé sur iPhone).
- Une sauvegarde faite par une version publiée doit toujours rester importable (fichiers de référence testés) : papayo-reloaded.
- `docs/REGLES.md` : règles fonctionnelles, qui font foi en cas d'écart avec le code : papayo-reloaded.
- Modèle d'ADR commun (`docs/adr/template.md`) : click2play.

## Questions ouvertes

- Rendre bloquants les avertissements du compilateur Kotlin (`allWarningsAsErrors`) ? Le lint Android l'est déjà. Risque : une mise à jour de Dependabot échoue pour une simple dépréciation. Mesure du 2026-12-23 : 8 avertissements dans click2play (résultats de `runCatching` ignorés), 23 dans papayo-reloaded, dont 21 dans les tests ; à corriger avant.
- Remplacer les copies de `configs/` par un plugin Gradle de conventions publié et versionné (style, analyse, versions) ? Utile à partir de trois ou quatre applis ; demande un dépôt de paquets.
- Passer à ktlint 2.0 (stable) puis à detekt 2.0 (encore en alpha au 2026-12-23) ?
- Figer les versions des outils d'analyse, pour qu'un même code donne toujours le même verdict ?
- Remplacer Dependabot par Renovate (preset partagé entre les repos) ?
