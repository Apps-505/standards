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

### Robustesse

- Une action de l'utilisateur qui échoue affiche un message et garde sa saisie ; l'erreur est journalisée. Pas de `runCatching` dans un ViewModel : il masque aussi l'annulation des coroutines.
- Un test par ViewModel, échec de l'enregistrement compris.
- `domain` contient les interfaces des dépôts et n'importe ni Android ni une autre couche ; `feature` n'importe jamais `data`, sauf dans les modules Koin.
- Un bug corrigé commence par un test qui échoue sans la correction.
- La couverture minimale (`minBound` de Kover) ne baisse jamais.

Les trois premiers points et la raison des `@Suppress` sont bloquants en CI. En local, à la racine de l'appli :

```bash
curl -fsSL https://raw.githubusercontent.com/Apps-505/standards/main/.github/actions/verifier-robustesse/robustesse.py | python3 -
```

## 6. Tests

- Tests unitaires pour toute règle nouvelle ou modifiée. Câblage Koin vérifié par un test (`verify()`).
- **Erreur volontaire** : pour chaque règle ou donnée enregistrée nouvelle ou modifiée, introduire une erreur dans une copie locale et vérifier qu'un test échoue ; sinon, ajouter le test manquant. Ne jamais envoyer l'erreur ; donner les essais dans la PR.
- Captures **Roborazzi** pour tout écran nouveau ou modifié ; références mises à jour volontairement, chaque image vérifiée : procédure `captures-reference`.
- Tests instrumentés (émulateur au `minSdk`) pour la base. Couverture : Kover.
- Compiler et tester avant d'envoyer le code ; ce qui ne peut pas tourner localement (émulateur) reste à la CI.

## 7. Données

- Changement de schéma Room : version incrémentée, migration explicite et testée, jamais `fallbackToDestructiveMigration`. Schémas exportés et committés ; un schéma publié ne change jamais. Procédure `migration-room`.

## Pièges

Dans [`pieges-code.md`](pieges-code.md), à lire aussi avant de modifier le code.
