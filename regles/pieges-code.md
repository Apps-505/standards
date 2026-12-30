# Pièges du code des applis

À lire avec [`code.md`](code.md), avant de toucher au code, aux tests ou aux données d'une appli : problèmes déjà rencontrés, à ne pas refaire. En ajouter un : [`travail.md`](travail.md#pièges-et-astuces). Sommaire : [`RULES.md`](../RULES.md).

## Toutes les applis Android

- Sans `version.set`, le plugin ktlint utilise son propre moteur : verdicts différents de la ligne de commande.
- Captures (Robolectric) : qualificatifs refusés si la langue n'est pas en premier. Écrire `fr-w411dp-h891dp-xxhdpi`.
- Schéma Room modifié : le test de migration échoue tant que le nouveau schéma n'est pas enregistré. Lancer d'abord le workflow « Captures de référence ».
- Modèle ou DAO modifié : les tests d'émulateur (`androidTest`) ne sont compilés ni par les tests locaux ni par lint. Lancer aussi `compileDebugAndroidTestKotlin`, sinon l'erreur n'apparaît que dans la CI.
- Test d'écran avec la vraie base (Robolectric) : l'écran suivant ne s'ouvre qu'après l'enregistrement ; chercher aussitôt un bouton échoue par moments, surtout sur une machine chargée. Refaire le défilement et la recherche dans un `waitUntil`.
- Koin démarré par l'appli dans un test Robolectric : il garde sa base d'une classe de tests à l'autre. Appeler `stopKoin()` après chaque test (tableur-plus : `FreshAppRule`).
- Compilation locale en échec avec « Incremental compilation failed: The following FqNames can't be derived » : cache de Kotlin, pas le code. `./gradlew :domain:clean` (ou le module cité), puis relancer.
- Choix clair ou sombre propre à l'appli : `enableEdgeToEdge()` suit le téléphone, et les icônes des barres du système deviennent illisibles si le choix diffère. Lui passer un `SystemBarStyle.auto` qui renvoie le choix de l'appli.
- Icône adaptative rendue par Robolectric : contour carré arrondi, alors que le lanceur choisit le sien. La découper en rond avant de montrer l'image au propriétaire.
- Version release : R8 peut retirer un constructeur appelé par réflexion, même si la classe est gardée (`-keep class X` ne garde pas `<init>`). Les tests sur l'APK debug n'en voient rien. Tester l'APK release sur l'émulateur : module `releasetest` de click2play.
- Widgets Glance avec WorkManager 2.7 (click2play) : bloqués sur l'image de chargement en release, faute du constructeur d'`InputMerger`. Garder la règle de `proguard-rules.pro` tant que WorkManager n'est pas plus récent et vérifié.
- Tests de widgets Glance sur émulateur (click2play) : peu après l'installation, WorkManager active un de ses composants, et Android réinitialise les widgets posés. Leur contenu disparaît environ 30 ms, puis revient. Ne pas relire une vue déjà trouvée : vérifier la valeur de la première lecture.
- `Long.MAX_VALUE` comme « pas de limite » : l'ajouter ou le multiplier déborde sans erreur. Calculer en `Double`, ou soustraire de l'autre côté.
- `total in 25..max step 25` : Kotlin parcourt toute la suite à chaque appel, et le test semble bloqué si `max` est `Int.MAX_VALUE`. Écrire `total > 0 && total % 25 == 0`.
- Bouton vérifié seulement en anglais : le texte français, plus long, peut être coupé. Ajouter une capture en français des écrans à boutons côte à côte.
- Scripts `.kts` : `java.` s'y résout en extension Gradle. Importer la classe (`import java.security.MessageDigest`).
- kotlinx-datetime : `TimeZone.currentSystemDefault()` est obsolète. Utiliser `TimeZoneContext.System.currentTimeZone()`.
- Focus audio gardé pendant une pause (click2play) : une interruption passagère, comme un appel, n'est pas signalée comme une perte. La retenir et redemander le focus avant de relancer, sinon le son repart par-dessus l'appel.
- Service arrêté pendant une pause (click2play) : Android interdit de le relancer en arrière-plan, par exemple quand un widget est retiré. Agir depuis un singleton, sans passer par le service.
- Fichiers audio lus à la suite (click2play) : même avec `setNextMediaPlayer`, `MediaPlayer` fait sauter la position d'environ une demi-seconde à chaque fichier. Utiliser ExoPlayer avec toute la liste, et ramener les fichiers au même format pour garder une seule sortie audio.
- Touche Entrée entre deux cases (Compose, tableur-plus) : `ImeAction.Next` seul va, avec un vrai clavier, à l'élément suivant, donc à un bouton placé entre les cases. Et une case atteinte par le code garde son curseur au début : taper « 15 » devant « 0 » donne « 150 ». Désigner la case suivante avec un `FocusRequester` et sélectionner son contenu.
- Champ de texte dans une fenêtre (`Dialog`, `AlertDialog`) : le test Robolectric se bloque (« Compose did not get idle »). Tester et capturer le contenu hors de la fenêtre, dans une fonction à part.
- Case remplie qui prend le focus par le code (Compose, tableur-plus) : le curseur se place avant le texte. Garder un `TextFieldValue` avec sa sélection : tout le nombre, ou la fin du nom.
- Case où une touche écrit « − » (Compose, tableur-plus) : toucher la case place le curseur devant le signe, et « 20 » perd son signe. Garder le signe quand la case ne contenait que lui.
- App Android simulée (tableur-plus) : un appui sur une page qui défile encore semble ne faire que l'arrêter ; attendre que l'élément ne bouge plus. Une case remplie est décrite par son contenu, son nom étant dans un enfant.
- Zone d'appui dans un test : la hauteur touchée (`assertTouchHeightIsEqualTo`) vaut 48 dp même pour un élément plus petit, que Compose agrandit. Vérifier la hauteur dessinée (`assertHeightIsAtLeast`).
- Noms uniques dans SQLite (tableur-plus) : `NOCASE` ignore les majuscules des lettres sans accent seulement, donc « Élodie » et « élodie » passent pour deux noms. Enregistrer une clé en minuscules calculée en Kotlin, et mettre l'unicité dessus.
- Fin de partie (papayo-reloaded) : signalée pendant la transaction, la sauvegarde lirait des données périmées. Émettre `finishedGames` après la validation de la transaction.

## Version web (papayo-reloaded)

- Ressources du module `web` : classe `Res` non générée d'office (bibliothèque absente de `commonMain`). Les placer dans `web/src/commonMain/composeResources`, avec `generateResClass = always`.
- Ressources chargées en différé : `stringResource` renvoie d'abord un texte vide, `stringArrayResource` une liste vide, et les captures (JVM) ne le montrent pas. Ne jamais indexer directement la liste : `getOrNull`.
- SQLite : abandonne l'OPFS si son fichier auxiliaire n'a pas répondu en 4 s (`OpfsDb is not a constructor`, appli sans base). `worker.js` allonge le délai ; le test de fumée simule un réseau lent.
- Service worker : les workers SQLite lisent `?vfs=opfs` dans leur adresse, que le cache ignore. Recopier la réponse du cache avec `new Response(...)`.
- Service worker, une page = une version (tableur-plus) : pendant une mise à jour, une page ouverte lit les fichiers de la nouvelle version, et Compose, qui lit les textes par position, les affiche dans le désordre. Demander chaque ressource avec l'empreinte de la page (`?v=`) et garder le cache de la version précédente.
- Service worker, « Recharger » sans effet (tableur-plus) : une requête sans réponse retient l'ancienne version. Après 2 s, retirer l'inscription (`unregister`) puis recharger.
- Service worker, faux « Nouvelle version disponible » dans Safari (tableur-plus) : la première installation est annoncée `installed` alors qu'elle a déjà pris la main. Ne suivre une installation que si `registration.active` existe au moment d'`updatefound`.
- Service worker, page jamais prise en charge (tableur-plus) : demandée pendant la première installation et reçue juste après l'activation, elle échappe à `clients.claim()`, qui ne passe qu'une fois. Une page sans `controller` le demande elle-même au service worker, qui n'accepte que si elle est de sa version.
- Symboles absents des polices de l'appli, comme ✓ ou → (tableur-plus) : un carré dans le navigateur, sans police de secours du système. Fournir une petite police de symboles ; les captures (JVM) ne le montrent pas.
- Essais sur téléphones simulés (tableur-plus) : une feuille qui s'ouvre déplace ses boutons entre la lecture de l'écran et l'appui, et ignore tout appui tant que son animation tourne, même quand elle paraît arrivée ; plus l'appareil est lent, plus cela dure. Attendre une trentaine d'images dessinées de suite sans mouvement, et non un délai fixe, puis vérifier l'effet de l'appui sans jamais le refaire.
- Test de fumée : un rechargement interrompt des requêtes (`net::ERR_ABORTED`). Ne pas les compter comme des erreurs.
