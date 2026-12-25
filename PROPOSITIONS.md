# Propositions en attente de décision

Ces points **ne s'appliquent pas** tant que le propriétaire ne les a pas tranchés. Une proposition acceptée passe dans [`regles/`](regles/) ; une proposition refusée est retirée d'ici. Les deux sont notées dans [`CHANGELOG.md`](CHANGELOG.md).

## Règles d'un seul projet, à généraliser ?

Elles s'appliquent dans le projet cité (voir son `AGENTS.md`), pas encore dans les autres.

- Règles métier dans un module `domain` en Kotlin pur (fonctions pures, testées) : papayo-reloaded.
- Seuil de couverture Kover de 90 % sur `domain` : papayo-reloaded. Quel seuil commun ?
- Test de fumée (Playwright) pour la version web : papayo-reloaded.
- Lancer aussi ce test dans WebKit (moteur de Safari), en plus de Chrome : pas encore en place. À décider une fois corrigée l'ouverture de la base de papayo-reloaded, constatée peu fiable dans WebKit sous Linux (non confirmé sur iPhone).
- Une sauvegarde faite par une version publiée doit toujours rester importable (fichiers de référence testés) : papayo-reloaded.

## Questions ouvertes

- papayo-reloaded s'écarte du design commun (§ 12) : couleurs du fond d'écran suivies, fond `#F6F4EF`, textes avec « vous ». L'aligner, ou garder ces différences ?
- Remplacer les copies de `configs/` par un plugin Gradle de conventions publié et versionné (style, analyse, versions) ? Utile à partir de trois ou quatre applis ; demande un dépôt de paquets.
- Passer à detekt 2.0 quand il sera stable (encore en alpha au 2026-12-23) ?
- Figer les versions des outils d'analyse, pour qu'un même code donne toujours le même verdict ?
- Remplacer Dependabot par Renovate (preset partagé entre les repos) ?
