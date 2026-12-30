# Variantes d'un jeu

À lire avec [`tests.md`](tests.md), avant d'ajouter, de modifier ou de retirer une variante, ou de toucher au calcul d'un score. Applis de jeux seulement (papayo-reloaded, skyjobar, tableur-plus). Sommaire : [`RULES.md`](../RULES.md).

## 13. Variantes

**But** : une variante nouvelle ne change rien à celles qui existent, sauf effet voulu, écrit et testé.

Endroits à modifier (jeu, variante, succès) : `docs/AJOUTER.md` de l'appli, s'il existe. Ici : quoi vérifier, et dans quel ordre.

### Avant de coder

Dérouler les étapes 1 à 5, puis poser toutes les questions au propriétaire **en une fois**, chacune avec un exemple chiffré par réponse possible. Reporter ses réponses dans `docs/REGLES.md`, écrire les tests (étape 6), et seulement ensuite coder.

#### 1. Décrire la variante

Une phrase par ligne ; « aucun » est une réponse, « je ne sais pas » est une question à poser.

| | Exemple : Vengeance (Papayoo) |
|---|---|
| **Déclencheur** : quand agit-elle ? | Le Papayoo est rendu à qui l'avait donné |
| **Lit** : de quoi dépend-elle ? | Qui a joué et ramassé le Papayoo, manches d'avant |
| **Écrit** : que change-t-elle ? | Points de la manche : + 20 |
| **Mode** : ajoute, remplace, multiplie, élimine ? | Ajoute |
| **Étape** du calcul ([liste](#4-placer-dans-lordre-de-comptage)) | 3 |
| **Mémoire** d'une manche à l'autre ? | Oui : vengeances en attente |
| **Saisie** en plus ? | Qui a joué le Papayoo |
| **Bornes** : réglage, minimum, maximum | De 1 à 250 points |

#### 2. Chercher les doublons

Comparer à la règle de base et à chaque variante **du même jeu**, sur le déclencheur et sur ce qui est écrit, pas sur le nom.

| Situation | Quoi faire |
|---|---|
| Déjà dans la règle de base (Skyjo : fermeture ratée doublée) | Pas de variante. Le dire au propriétaire |
| Même déclencheur, même effet, autre valeur | Un réglage de la variante existante. Demander |
| Même déclencheur, autre effet | Demander : les deux s'appliquent, ou une seule, et laquelle |
| Autre déclencheur, qui peut arriver en même temps | Demander si les points se cumulent (double comptage) |
| L'une rend l'autre sans effet, toujours ou avec un réglage (limite, nombre de joueurs) | Demander : interdire, masquer, ou prévenir |
| Information déjà demandée à la saisie | La réutiliser, sans seconde question. Facultative : obligatoire seulement si la variante est active |
| Statistique ou succès déjà compté | Le compléter, ne pas en créer un second |
| Variante proche dans **un autre jeu** (Sauvetage et Score exact) | Pas un doublon : chaque jeu garde son calcul |

#### 3. Comparer à chaque autre variante

Une ligne par variante existante, rappels compris. Une paire est **liée** si l'une écrit ce que l'autre lit, ou si les deux écrivent la même chose.

| Paire | Quoi faire |
|---|---|
| Non liée | La noter « sans effet ». Le [calcul de référence](#avant-denvoyer) le vérifie |
| Liée, les deux ajoutent des points | Vérifier que l'une n'est pas jugée sur les points de l'autre |
| Liée, l'une remplace, multiplie ou divise | L'ordre change le score : exemple chiffré obligatoire |
| Liée, règle absente de `docs/REGLES.md` | S'arrêter et demander, même si l'ordre actuel du code donne une réponse |

Exemple : Pari réussi (−60) et Grand Chelem (points remplacés). Jugé avant le remplacement ou après ? Règle : avant, sur les plis ramassés.

Trois variantes ensemble : inutile d'écrire tous les cas, le calcul de référence les parcourt.

#### 4. Placer dans l'ordre de comptage

Repérer l'étape, puis la place parmi les variantes de cette étape. L'ordre exact de chaque jeu est dans son `docs/REGLES.md`.

| Étape | Exemples |
|---|---|
| 1. Contrôle de la saisie | 250 points de plis ; pari de 0 à 250 |
| 2. Points de base, remplacements | Grand Chelem ; fermeture ratée doublée |
| 3. Bonus et pénalités de la manche | Payoo 1, Pari, Vengeance ; Coup double |
| 4. Ajout au total | – |
| 5. Correction du total | Score exact ; Sauvetage, sinon Palier |
| 6. Élimination | Survie |
| 7. Effets sur la manche suivante | Kit de secours, vengeances en attente |
| 8. Fin de partie, classement | Cible, limite, nombre de manches |

Répondre à chaque question :

- Est-elle jugée **avant ou après** chaque variante liée ? Donner les deux scores si l'ordre était inversé.
- Peut-elle faire **atteindre ou quitter** la cible, la limite ou un palier ? Essayer juste avant, pile, juste après.
- Une correction en déclenche-t-elle **une autre** ? (100 → 50 par Sauvetage : le palier 50 ne s'applique pas.)
- **Arrondi** d'une division, score **négatif**, zéro, égalité ?
- Déplace-t-elle une étape existante ? C'est changer une règle : demander.

#### 5. Dérouler la vie d'une partie

Pour chaque ligne : que devient la variante, et ce qui a déjà été saisi pour elle ?

| Moment | À vérifier |
|---|---|
| Activée ou retirée en cours de partie | Vaut à partir de la prochaine manche ; les manches jouées gardent leurs règles |
| Dernière manche corrigée | Tout est recalculé, y compris si un changement de variante est prévu ensuite |
| Dernière manche supprimée | Le changement prévu après elle est annulé : sa saisie aussi |
| Joueur qui part, arrive ou revient | Ce que la variante retenait de lui |
| Partie reprise ou copiée | Rien n'est perdu ni appliqué deux fois |
| Ancienne partie ou sauvegarde | Variante désactivée ; donnée absente acceptée |

#### 6. Écrire les tests, avant le code

1. Variante seule : un test par exemple chiffré de `docs/REGLES.md` ; juste avant, pile et juste après chaque limite.
2. Variante désactivée : aucun score ne change.
3. Un test par paire liée, avec son exemple chiffré.
4. Un test par ligne de l'étape 5 où la variante joue un rôle.
5. Variante ajoutée au calcul de référence, quand il existe.

Les lancer : ceux qui décrivent un effet de la variante échouent, sur la valeur attendue. Coder ensuite.

**Vérifiable** : la PR dit quels tests ont été vus en échec avant le code.

### Où mettre quoi

| Situation | Quoi faire |
|---|---|
| Toute variante | Dans le catalogue du jeu (`<Jeu>Variant`), dans `domain` |
| Elle change les points d'une manche | Une valeur nommée dans le résultat de la manche, jamais un total modifié en silence |
| Elle garde une mémoire, ou dépasse une vingtaine de lignes | Son fichier `<Jeu><Variante>.kt`, en fonctions pures |
| L'ordre entre variantes | Dans le moteur du jeu, à un seul endroit |
| Elle est seulement rappelée aux joueurs | Aucun code dans `rules` ; un test vérifie qu'elle ne change aucun score |

| Non | Oui |
|---|---|
| `else -> false` dans un `when` sur le catalogue | Une branche par variante : un oubli ne compile pas |
| Calculer dans un écran si une variante s'applique | L'écran affiche le résultat de `domain` |
| Un moteur ou un catalogue commun à deux jeux | Un par jeu |

### Avant d'envoyer

En plus de [`tests.md`](tests.md) :

1. Calcul de référence : les règles réécrites dans le test d'après `docs/REGLES.md`, sans appeler le moteur ; mêmes scores pour **toutes les combinaisons** de variantes, sur des parties tirées avec une graine fixe.
2. Paires liées déclarées dans le test : une autre paire dont l'effet commun diffère de la somme des deux effets le fait échouer.
3. Aucune partie bloquée dans les cas de l'étape 5 : la manche suivante se saisit et s'enregistre.
4. L'aperçu de la saisie donne le score enregistré.
5. Erreurs volontaires, au moins : la variante jugée une place trop tôt, une place trop tard, ignorée quand une variante liée est active.

Écart entre moteur et calcul de référence : relire `docs/REGLES.md` pour savoir lequel est faux ; ne jamais aligner l'un sur l'autre sans cela.

**Vérifiable** : la PR contient ce tableau, une ligne par variante existante.

| Avec | Liée ? | Ordre et règle | Exemple | Test |
|---|---|---|---|---|
| Score exact | Oui, total | Vérifié après la Vengeance | 270 + 60 + 20 = 350 → 175 | `…` |
| Écart tournant | Non | – | – | Calcul de référence |

### Où c'est en place

- **tableur-plus** : catalogues `<Jeu>Variant`, calcul de référence `<Jeu>ReferenceScores`, combinaisons et paires `<Jeu>VariantImpactTest`, aperçu `<Jeu>PreviewAllVariantsTest`. Modèle à suivre.
- **papayo-reloaded, skyjobar** : rien de cela. Faire les étapes 1 à 6, sans le calcul de référence.

### Pièges

- Toutes les branches couvertes ne prouvent rien sur l'ordre : dans tableur-plus, 6 erreurs d'ordre ou de combinaison sur 32 erreurs de calcul n'étaient vues par aucun test.
- Changement prévu pour la manche suivante, puis manche corrigée ou supprimée : les deux défauts trouvés dans tableur-plus le 2026-12-29 (paris invisibles qui bloquent la manche ; joueur au-delà de la limite malgré Survie).
