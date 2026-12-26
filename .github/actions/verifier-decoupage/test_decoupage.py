import unittest

from decoupage import declarations, nom_attendu, verifier

JEUX = ["papayoo", "skyjo"]
SRC = "shared/src/commonMain/kotlin/feature/papayoo/game/"


class DecoupageTest(unittest.TestCase):
    def erreurs(self, fichiers, jeux=JEUX):
        return [message for _, _, message in verifier(fichiers, jeux)[0]]

    def test_nom_attendu_selon_la_casse(self):
        self.assertEqual(nom_attendu("TargetCard", "papayoo"), "PapayooTargetCard")
        self.assertEqual(nom_attendu("changeText", "skyjo"), "skyjoChangeText")
        self.assertEqual(nom_attendu("MAX_DIGITS", "skyjo"), "SKYJO_MAX_DIGITS")

    def test_declarations_de_premier_niveau_non_privees(self):
        texte = (
            "/**\n * class Commentaire\n */\n"
            "@Serializable data class A(val x: Int) {\n    fun membre() = 1\n}\n"
            "@Composable\ninternal fun LazyListScope.b() {}\n"
            "private fun c() = 1\n@Composable\nprivate fun d() {}\n"
            "fun <T> List<T>.e() = 1\nconst val F = 1\nsealed interface G\n"
        )
        self.assertEqual([nom for _, _, nom in declarations(texte)], ["A", "b", "e", "F", "G"])
        self.assertEqual(next(declarations(texte))[0], 4)

    def test_nom_du_jeu_absent(self):
        erreurs = self.erreurs({SRC + "GameCard.kt": "class GameSetup\nfun changeText() = 1\nprivate class Etat\n"})
        self.assertEqual(len(erreurs), 3)
        self.assertIn("PapayooGameCard.kt", erreurs[0])
        self.assertIn("PapayooGameSetup", erreurs[1])
        self.assertIn("papayooChangeText", erreurs[2])

    def test_code_correct_ou_commun(self):
        self.assertEqual(self.erreurs({
            SRC + "PapayooGameCard.kt": "class PapayooGameCard\nfun papayooText() = 1\n",
            "shared/src/commonMain/kotlin/feature/game/GameHeader.kt": "fun GameHeader() {}\n",
        }), [])

    def test_donnees_de_test_libres_mais_pas_les_classes(self):
        chemin = "domain/src/commonTest/kotlin/domain/skyjo/SkyjoFixtures.kt"
        self.assertEqual(self.erreurs({chemin: "val ALICE = 1\nfun round() = 1\n"}), [])
        self.assertEqual(len(self.erreurs({chemin: "class RoundTest\n"})), 1)

    def test_homonymes_meme_sans_jeu(self):
        self.assertEqual(len(self.erreurs({"a/X.kt": "", "b/X.kt": ""}, [])), 1)

    def test_fichier_long_simple_avertissement(self):
        long = "\n" * 301
        erreurs, avertissements = verifier({"a/X.kt": long, "a/IconCatalog.kt": long}, [])
        self.assertEqual((len(erreurs), len(avertissements)), (0, 1))


if __name__ == "__main__":
    unittest.main()
