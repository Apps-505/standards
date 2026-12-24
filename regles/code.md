# Code des applis

À lire avant de toucher au code, aux tests ou aux données d'une appli. Sommaire : [`RULES.md`](../RULES.md).

## 3. Stack et versions

- Kotlin, Gradle Kotlin DSL ; versions uniquement dans `gradle/libs.versions.toml`, chaîne d'outils alignée entre repos (écart justifié par un ADR).
- JDK 17, `minSdk 31`, `targetSdk 37` ; Compose, Room, Koin.

## 4. Architecture

- **Nouvelle appli** : s'appuyer sur l'architecture des applis existantes (couches, modules, Koin, Room, tests, CI, documentation), décrite dans le `docs/ARCHITECTURE.md` et les ADR de [click2play](https://github.com/Apps-505/click2play/blob/main/docs/ARCHITECTURE.md) (Android) et de [papayo-reloaded](https://github.com/Apps-505/papayo-reloaded/blob/main/docs/ARCHITECTURE.md) (Android et web). Là où elles diffèrent, ou pour s'en écarter : demander au propriétaire, puis noter le choix dans un ADR.
- Architecture en couches ; logique métier hors des écrans. Un ViewModel ne dépend que d'interfaces pour les données, l'audio et les services Android : il se teste avec des doublures.
- Dispatchers de coroutines injectés par Koin ; `Dispatchers.*` seulement dans les modules Koin et les tests.

## 5. Qualité du code

- ktlint (style `android_studio`, moteur figé dans le catalogue) et detekt bloquent la CI. `.editorconfig` et `config/detekt/detekt.yml` sont des copies exactes de [`configs/`](../configs/), vérifiées par la CI ; besoin propre à une appli : `@Suppress` au plus près, avec sa raison.
- Lint Android et compilateur Kotlin : tout avertissement bloque la CI. Pour le compilateur, `allWarningsAsErrors` est actif si `CI=true`, pas en compilation locale : compiler avec `CI=true` avant d'envoyer.

## 6. Tests

- Tests unitaires pour toute règle nouvelle ou modifiée. Câblage Koin vérifié par un test (`verify()`).
- Captures **Roborazzi** pour tout écran nouveau ou modifié ; références mises à jour volontairement, chaque image vérifiée : procédure `captures-reference`.
- Tests instrumentés (émulateur au `minSdk`) pour la base. Couverture : Kover.
- Compiler et tester avant d'envoyer le code ; ce qui ne peut pas tourner localement (émulateur) reste à la CI.

## 7. Données

- Changement de schéma Room : version incrémentée, migration explicite et testée, jamais `fallbackToDestructiveMigration`. Schémas exportés et committés ; un schéma publié ne change jamais. Procédure `migration-room`.

## Pièges

- Sans `version.set`, le plugin ktlint utilise son propre moteur : verdicts différents de la ligne de commande.
