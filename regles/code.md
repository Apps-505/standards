# Code des applis

À lire avant de toucher au code, aux tests ou aux données d'une appli. Sommaire : [`RULES.md`](../RULES.md).

## 3. Stack et versions

- Kotlin, Gradle Kotlin DSL ; versions uniquement dans `gradle/libs.versions.toml`, chaîne d'outils alignée entre repos (écart justifié par un ADR).
- JDK 17, `minSdk 31`, `targetSdk 37` ; Compose, Room, Koin.

## 4. Architecture

- **Nouvelle appli** : s'appuyer sur l'architecture des applis existantes (couches, modules, Koin, Room, tests, CI, documentation), décrite dans le `docs/ARCHITECTURE.md` et les ADR de [click2play](https://github.com/Apps-505/click2play/blob/main/docs/ARCHITECTURE.md) (Android) et de [papayo-reloaded](https://github.com/Apps-505/papayo-reloaded/blob/main/docs/ARCHITECTURE.md) (Android et web). Là où elles diffèrent, ou pour s'en écarter : demander au propriétaire, puis noter le choix dans un ADR.
- Architecture en couches ; logique métier hors des écrans. Un ViewModel ne dépend que d'interfaces pour les données, l'audio et les services Android : il se teste avec des doublures.
- Dispatchers de coroutines injectés par Koin ; `Dispatchers.*` seulement dans les modules Koin et les tests.

### Découpage et noms

**Avant d'écrire** : choisir le fichier et le nom d'après ces tableaux, sans imiter un voisin qui s'en écarte. **Avant d'envoyer** : lancer le [contrôle](#contrôle-du-découpage) et corriger ce qu'il signale.

| Quoi | Règle | Si non respecté |
|---|---|---|
| Fonction | Moins de 60 lignes ; moins de 100 si `@Composable` | CI rouge (detekt) |
| Fichier | 300 lignes visées, sauf catalogues (`*Catalog.kt`). Au-delà : découper dès qu'on y ajoute du code | Avertissement |
| Nom de fichier | Unique dans l'appli | CI rouge (contrôle) |
| Contenu d'un fichier | Une classe publique principale, qui lui donne son nom ; les petites classes très liées restent avec elle | À vérifier soi-même |
| Écran `<Nom>` | `<Nom>Screen.kt` (`<Nom>Route`, liée au ViewModel, et `<Nom>Screen`, sans état métier), `<Nom>ViewModel.kt`, `<Nom>UiState.kt` si l'état a plusieurs classes, un fichier par section ou fenêtre importante | À vérifier soi-même |

**Appli à plusieurs jeux** (tableur-plus) : tout ce qui est dans un dossier au nom d'un jeu porte ce nom, au début si possible. Bloquant (contrôle).

| Déclaration | Non | Oui |
|---|---|---|
| Fichier | `GameScreen.kt` | `PapayooGameScreen.kt` |
| Classe, interface, objet, même secondaire | `GameSetup` | `SkyjoGameSetup` |
| Fonction `@Composable` | `TargetCard` | `PapayooTargetCard` |
| Autre fonction, propriété | `changeText` | `skyjoChangeText` |
| Constante | `MAX_POINT_DIGITS` | `PAPAYOO_MAX_POINT_DIGITS` |

- Pas de nom de jeu : déclarations privées, membres d'une classe, fonctions et données d'exemple des tests (leurs classes et fichiers, si).
- Code utile à plusieurs jeux : dans un dossier commun (`feature/game`, `feature/setup`), sans nom de jeu. Jamais d'`import … as …` pour distinguer deux jeux.

#### Contrôle du découpage

À la racine de l'appli, avec ses jeux s'il y en a plusieurs ; le message donne le nom attendu :

```bash
curl -fsSL https://raw.githubusercontent.com/Apps-505/standards/main/.github/actions/verifier-decoupage/decoupage.py | python3 - papayoo skyjo
```

## 5. Qualité du code

- ktlint (style `android_studio`, moteur figé dans le catalogue) et detekt bloquent la CI. `.editorconfig`, `config/detekt/detekt.yml` et `config/detekt/detekt-compose.yml` (longueur des fonctions `@Composable`, tâche `detektCompose`) sont des copies exactes de [`configs/`](../configs/), vérifiées par la CI ; besoin propre à une appli : `@Suppress` au plus près, avec sa raison.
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
- Captures (Robolectric) : qualificatifs refusés si la langue n'est pas en premier. Écrire `fr-w411dp-h891dp-xxhdpi`.
- Schéma Room modifié : le test de migration échoue tant que le nouveau schéma n'est pas enregistré. Lancer d'abord le workflow « Captures de référence ».
- Modèle ou DAO modifié : les tests d'émulateur (`androidTest`) ne sont compilés ni par les tests locaux ni par lint. Lancer aussi `compileDebugAndroidTestKotlin`, sinon l'erreur n'apparaît que dans la CI.
- Choix clair ou sombre propre à l'appli : `enableEdgeToEdge()` suit le téléphone, et les icônes des barres du système deviennent illisibles si le choix diffère. Lui passer un `SystemBarStyle.auto` qui renvoie le choix de l'appli.
- Icône adaptative rendue par Robolectric : contour carré arrondi, alors que le lanceur choisit le sien. La découper en rond avant de montrer l'image au propriétaire.
- Version release : R8 peut retirer un constructeur appelé par réflexion, même si la classe est gardée (`-keep class X` ne garde pas `<init>`). Les tests sur l'APK debug n'en voient rien. Tester l'APK release sur l'émulateur : module `releasetest` de click2play.
- Widgets Glance avec WorkManager 2.7 (click2play) : bloqués sur l'image de chargement en release, faute du constructeur d'`InputMerger`. Garder la règle de `proguard-rules.pro` tant que WorkManager n'est pas plus récent et vérifié.
- `Long.MAX_VALUE` comme « pas de limite » : l'ajouter ou le multiplier déborde sans erreur. Calculer en `Double`, ou soustraire de l'autre côté.
- Bouton vérifié seulement en anglais : le texte français, plus long, peut être coupé. Ajouter une capture en français des écrans à boutons côte à côte.
- Scripts `.kts` : `java.` s'y résout en extension Gradle. Importer la classe (`import java.security.MessageDigest`).
- kotlinx-datetime : `TimeZone.currentSystemDefault()` est obsolète. Utiliser `TimeZoneContext.System.currentTimeZone()`.
- Focus audio gardé pendant une pause (click2play) : une interruption passagère, comme un appel, n'est pas signalée comme une perte. La retenir et redemander le focus avant de relancer, sinon le son repart par-dessus l'appel.
- Service arrêté pendant une pause (click2play) : Android interdit de le relancer en arrière-plan, par exemple quand un widget est retiré. Agir depuis un singleton, sans passer par le service.
- Fichiers audio lus à la suite (click2play) : même avec `setNextMediaPlayer`, `MediaPlayer` fait sauter la position d'environ une demi-seconde à chaque fichier. Utiliser ExoPlayer avec toute la liste, et ramener les fichiers au même format pour garder une seule sortie audio.
- Noms uniques dans SQLite (tableur-plus) : `NOCASE` ignore les majuscules des lettres sans accent seulement, donc « Élodie » et « élodie » passent pour deux noms. Enregistrer une clé en minuscules calculée en Kotlin, et mettre l'unicité dessus.
- Fin de partie (papayo-reloaded) : signalée pendant la transaction, la sauvegarde lirait des données périmées. Émettre `finishedGames` après la validation de la transaction.

### Version web (papayo-reloaded)

- Ressources du module `web` : classe `Res` non générée d'office (bibliothèque absente de `commonMain`). Les placer dans `web/src/commonMain/composeResources`, avec `generateResClass = always`.
- Ressources chargées en différé : `stringResource` renvoie d'abord un texte vide, `stringArrayResource` une liste vide, et les captures (JVM) ne le montrent pas. Ne jamais indexer directement la liste : `getOrNull`.
- SQLite : abandonne l'OPFS si son fichier auxiliaire n'a pas répondu en 4 s (`OpfsDb is not a constructor`, appli sans base). `worker.js` allonge le délai ; le test de fumée simule un réseau lent.
- Service worker : les workers SQLite lisent `?vfs=opfs` dans leur adresse, que le cache ignore. Recopier la réponse du cache avec `new Response(...)`.
- Test de fumée : un rechargement interrompt des requêtes (`net::ERR_ABORTED`). Ne pas les compter comme des erreurs.
