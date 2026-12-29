# Stratégie de test

À lire avec [`code.md`](code.md), avant de modifier une règle, une donnée, un écran, un test ou la version web. Sommaire : [`RULES.md`](../RULES.md).

## 6. Tests

**But** : tout changement visible de comportement fait échouer au moins un test. Un test se juge à l'erreur qu'il détecte, pas à la couverture.

### Quel test pour quel changement

**Avant de coder** : repérer ses lignes. **Avant d'envoyer** : chaque test de la colonne 2 existe, et chaque commande a réussi ; ce qui ne peut pas tourner localement (émulateur) reste à la CI.

| Tu modifies | Tests à écrire | Commande |
|---|---|---|
| Règle, calcul | Unitaires, [écrits d'abord](#test-écrit-dabord) ; [cas limites et refus](#cas-limites-et-refus) ; [erreurs volontaires](#erreurs-volontaires) | A |
| ViewModel | Son test, échec de l'enregistrement compris | B |
| Écran | Capture de chaque état nouveau ; procédure `captures-reference` | B |
| Action qui enregistre | Base réelle : écrit, relu, refusé ; erreurs volontaires ; plusieurs lignes : [panne simulée](#pannes-simulées) | B, C |
| Schéma Room | Migration depuis la version publiée ; procédure `migration-room` | C |
| Contenu d'une sauvegarde | Nouveau fichier d'exemple, relu à l'identique ; ne jamais modifier un ancien | B |
| Module Koin | `KoinModulesTest` (`verify()`) | B |
| Version web, service worker | Test de fumée | D |
| Parcours joué par les téléphones simulés | Son scénario ; lancer `phones.yml` dans les cas prévus par l'`AGENTS.md` | E |
| Bug, où qu'il soit | Un test qui échoue sans la correction, au niveau le plus bas qui le reproduit | celle du niveau |
| Réorganisation (`refactor:`) | Aucun nouveau. Noms et imports des tests peuvent suivre ; aucune valeur attendue ni capture ne change, sinon s'arrêter : ce n'est plus une réorganisation | toutes |

| | Applis avec `domain` (papayo-reloaded, skyjobar, tableur-plus) | click2play |
|---|---|---|
| A | `./gradlew :domain:allTests :domain:koverVerify` | `./gradlew testDebugUnitTest koverVerifyDebug` |
| B | `./gradlew :app:verifyRoborazziDebug` | `./gradlew verifyRoborazziDebug` |
| C | `./gradlew :app:compileDebugAndroidTestKotlin`, puis job `instrumented` de la CI | `./gradlew compileDebugAndroidTestKotlin`, puis `instrumented` |
| D | `./gradlew :web:wasmJsBrowserDistribution`, puis `cd web/smoke && npm ci && npm run smoke` | – |
| E | *Run workflow* sur `phones.yml` | – |

`testDebugUnitTest` seul ne compare pas les captures.

### Niveaux

Tester au premier niveau de la liste qui peut détecter l'erreur : plus bas, c'est plus rapide et plus précis.

| Niveau | Ce qu'il est seul à voir |
|---|---|
| Règles (`domain`, JVM et web) | Calculs, refus, cas limites |
| ViewModel (doublures) | États de l'écran, erreurs affichées, saisie gardée |
| Vraie base sous Robolectric | Enregistrement, sauvegardes, pannes ; jouable sans émulateur |
| Captures Roborazzi | Affichage : textes coupés, thèmes, langues |
| Émulateur au `minSdk` | SQLite d'Android, migrations |
| Site dans Chrome | Démarrage, base du navigateur, hors ligne |
| Téléphones simulés | Tactile, Safari ; à la demande |

### Test écrit d'abord

Pour une **règle de jeu** ou un calcul. Pas exigé pour un écran.

1. Exemples chiffrés validés par le propriétaire, écrits dans `docs/REGLES.md`. Il en manque un : le demander, ne pas l'inventer.
2. Un test par exemple, valeur attendue recopiée des règles, jamais du résultat du code.
3. Lancer : le test échoue, et sur la valeur attendue (pas sur une erreur de compilation).
4. Écrire le code, relancer.

Vérifiable : la PR dit que chaque nouveau test a été vu en échec avant le code.

### Cas limites et refus

- **Bornes** : pour chaque comparaison, tester la valeur exacte, celle juste avant et celle juste après. Aussi : minimum et maximum de joueurs, égalité, zéro, liste vide.
- **Combinaisons** : deux variantes qui touchent au même score sont testées ensemble, avec une valeur calculée à la main ([`variantes.md`](variantes.md)).
- **Refus** : plusieurs vérifications peuvent refuser le même appel → vérifier laquelle.

| Non | Oui |
|---|---|
| `assertFailsWith<IllegalArgumentException> { change(edit) }` | `assertRefused("PlayerCount") { change(edit) }` (extrait du message), ou erreur typée de `validate()` |
| Limite 100, tests à 80 et 120 | Tests à 99, 100 et 101 |

### Erreurs volontaires

**Avant d'envoyer**, pour chaque règle ou donnée enregistrée nouvelle ou modifiée, et pour chaque test ajouté seul :

1. dans une copie locale, introduire une seule erreur : `<` pour `<=`, bonus oublié, vérification ou transaction retirée, donnée non écrite ou non relue ;
2. lancer les tests. Aucun n'échoue : ajouter le test manquant, ou montrer que l'erreur ne change rien ;
3. retirer l'erreur. Ne jamais en envoyer une, même sur une branche d'essai.

Tableur-plus : `./gradlew :domain:pitest` en essaie des centaines sur les règles. Utile après un gros changement ; ne remplace pas celles choisies à la main, surtout l'ordre des règles et les variantes actives ensemble.

Vérifiable : tableau « erreur → test qui échoue » dans la PR.

### Pannes simulées

Action qui écrit plusieurs lignes : la faire échouer à la 1re, puis à la 2e, jusqu'à la dernière ; après chaque panne, la base est celle d'avant. Exemple : `WriteFailures` et `*InterruptedWriteTest` de tableur-plus.

### Couverture

- Le seuil (`minBound` de Kover) ne baisse jamais.
- Branche non couverte : écrire le test ; si elle est inatteignable, le dire dans la PR. Ne pas écrire un test sans vérification pour faire monter le chiffre.

### Ce qui bloque une fusion

Contrôles exigés sur `main`, relevés le 2026-12-29 :

| Contrôle | click2play | papayo-reloaded, skyjobar | tableur-plus |
|---|---|---|---|
| Tests unitaires et captures (`build`) | oui | oui | oui |
| Base sur émulateur (`instrumented`) | oui | oui | oui |
| Couverture | 72 % des lignes, toute l'appli | 90 % des lignes et des branches de `domain` | 90 % des lignes et des branches de `domain` |
| Un test par ViewModel ([`code.md`](code.md#robustesse), § 5) | oui | non | oui |
| Site dans Chrome (`web`) | – | oui | oui |

Jamais bloquants, donc à vérifier soi-même et à écrire dans la PR : test écrit d'abord, erreurs volontaires, pannes simulées, téléphones simulés.

### Pas encore en place partout

Ne pas les supposer présents ; les ajouter quand on touche au sujet, dans une PR à part.

| Quoi | Où |
|---|---|
| Pannes simulées, `assertRefused`, partie entière jouée à l'écran, `:domain:pitest` | tableur-plus |
| Sauvegardes d'exemple figées | papayo-reloaded, skyjobar, tableur-plus |
| Contrôle « un test par ViewModel » | click2play, tableur-plus |

### Ce qu'on ne teste pas

- Bibliothèques (Room, Compose, Koin) et code généré : seulement notre usage.
- Accesseurs, constantes, textes : les captures suffisent.
- Cloudflare et publication : vérifiés en ligne, sans bloquer une fusion.
- Vrai iPhone : essai du propriétaire avant une publication.
