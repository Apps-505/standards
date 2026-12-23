# Code des applis

À lire avant de toucher au code, aux tests ou aux données d'une appli. Sommaire : [`RULES.md`](../RULES.md).

## 3. Stack et versions

- Kotlin, Gradle Kotlin DSL ; versions uniquement dans `gradle/libs.versions.toml`, chaîne d'outils alignée entre repos (écart justifié par un ADR).
- JDK 17, `minSdk 31`, `targetSdk 37` ; Compose, Room, Koin.

## 4. Architecture

- Architecture en couches ; logique métier hors des écrans. Un ViewModel n'accède aux données que par des interfaces de dépôts.
- Dispatchers de coroutines injectés par Koin ; `Dispatchers.*` seulement dans les modules Koin et les tests.
- Décision structurante : un **ADR** dans `docs/adr/`. Modèle : `docs/adr/template.md`. Jamais réécrit : un nouvel ADR le remplace ou le complète.

## 5. Qualité du code

- ktlint (style `android_studio`, moteur figé dans le catalogue) et detekt bloquent la CI. `.editorconfig` et `config/detekt/detekt.yml` sont des copies exactes de [`configs/`](../configs/), vérifiées par la CI ; besoin propre à une appli : `@Suppress` au plus près, avec sa raison.
- Lint Android : tout avertissement bloque la CI.

## 6. Tests

- Tests unitaires pour toute règle nouvelle ou modifiée. Câblage Koin vérifié par un test (`verify()`).
- Captures **Roborazzi** pour tout écran nouveau ou modifié ; références mises à jour volontairement par le workflow « Captures de référence », lancé sur la branche de la PR ; chaque image vérifiée, puis un commit d'agent (vide au besoin) lance la CI et débloque la PR (procédure `captures-reference`).
- Tests instrumentés (émulateur au `minSdk`) pour la base. Couverture : Kover.
- Compiler et tester avant d'envoyer le code ; ce qui ne peut pas tourner localement (émulateur) reste à la CI.

## 7. Données

- Changement de schéma Room : version incrémentée, migration explicite et testée, jamais `fallbackToDestructiveMigration`. Schémas exportés et committés ; un schéma publié ne change jamais. Procédure `migration-room`.

## Pièges

- Sans `version.set`, le plugin ktlint utilise son propre moteur : verdicts différents de la ligne de commande.
