import unittest

from robustesse import verifier

MAIN = "app/src/main/java/com/leclaude/x/"
VM = MAIN + "feature/a/AViewModel.kt"
VM_TEST = {"app/src/test/java/com/leclaude/x/feature/a/AViewModelTest.kt": "val a = AViewModel()\n"}


class RobustesseTest(unittest.TestCase):
    def erreurs(self, fichiers):
        return [(numero, message) for _, numero, message in verifier(fichiers)]

    def test_run_catching_interdit_dans_un_viewmodel_seulement(self):
        texte = "class AViewModel {\n    fun s() = runCatching { x() }\n}\n"
        [(numero, message)] = self.erreurs({VM: texte, **VM_TEST})
        self.assertEqual(numero, 2)
        self.assertIn("runCatching", message)
        self.assertEqual(self.erreurs({MAIN + "core/Release.kt": texte}), [])

    def test_annulation_a_relancer(self):
        bon = "try {\n    x()\n} catch (e: CancellationException) {\n    throw e\n} catch (e: Exception) {\n    m()\n}\n"
        mauvais = "try {\n    x()\n} catch (e: Exception) {\n    m()\n}\n"
        self.assertEqual(self.erreurs({VM: bon, **VM_TEST}), [])
        self.assertEqual([n for n, _ in self.erreurs({VM: bon + mauvais, **VM_TEST})], [10])

    def test_viewmodel_sans_test(self):
        [(_, message)] = self.erreurs({VM: "class AViewModel\n"})
        self.assertIn("AViewModelTest.kt", message)
        # Un nom plus long ne compte pas.
        autre = {"app/src/test/java/BaAViewModelTest.kt": "val b = BaAViewModel()\n"}
        self.assertEqual(len(self.erreurs({VM: "class AViewModel\n", **autre})), 1)

    def test_couches(self):
        domaine = "import android.net.Uri\nimport com.leclaude.x.data.B\nimport com.leclaude.x.domain.C\n"
        self.assertEqual([n for n, _ in self.erreurs({MAIN + "domain/A.kt": domaine})], [1, 2])
        ecran = "import android.net.Uri\nimport com.leclaude.x.data.B\n"
        self.assertEqual([n for n, _ in self.erreurs({MAIN + "feature/a/A.kt": ecran})], [2])
        # Les modules Koin et les tests relient les couches.
        self.assertEqual(self.erreurs({MAIN + "feature/di/A.kt": ecran, "app/src/test/java/feature/A.kt": ecran}), [])

    def test_suppress_justifie(self):
        bons = '@Suppress("A") // Parce que.\nfun a() = 1\n// Parce que.\n@Suppress("B")\nfun b() = 1\n'
        self.assertEqual(self.erreurs({MAIN + "A.kt": bons}), [])
        self.assertEqual([n for n, _ in self.erreurs({MAIN + "A.kt": 'fun z() = 1\n@Suppress("A")\nfun a() = 1\n'})], [2])


if __name__ == "__main__":
    unittest.main()
