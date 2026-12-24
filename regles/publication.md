# Versions et publication

À lire avant de préparer ou de publier une version. Sommaire : [`RULES.md`](../RULES.md).

## 10. Versions et publication

- SemVer. `versionCode` = nombre de commits (CI) ; `versionName` = étiquette `vX.Y.Z` à la release, sinon `gradle.properties`.
- Publier : un agent prépare la version (PR : « Non publié » renommé en `## [X.Y.Z]` dans le CHANGELOG, `versionName` de `gradle.properties` à X.Y.Z), puis le propriétaire publie une Release GitHub `vX.Y.Z`. Le workflow réutilisable [`release-android.yml`](../.github/workflows/release-android.yml) vérifie et joint les APK (`<appli>-X.Y.Z.apk`, plus `-release` si la clé existe). Procédures : `preparer-version` pour l'agent, README pour le propriétaire.
- Clé de test : secrets de l'organisation, jamais dans le dépôt (repos publics). Clé de release (`RELEASE_KEYSTORE_*`, `RELEASE_KEY_*`) : une par appli, dans les secrets de son repo et non de l'organisation ; à créer par le propriétaire (repo privé `Apps-505/cles`) avant la première version publiée et à sauvegarder à deux endroits sûrs : en changer ensuite oblige à désinstaller l'appli.
