"""Règles du nettoyage : python3 -m unittest discover .github/actions/nettoyer-branches"""

import unittest
from datetime import datetime, timedelta, timezone

from nettoyer import ATTENDRE, GARDER, SIGNALER, SUPPRIMER, decider

MAINTENANT = datetime(2027, 1, 20, tzinfo=timezone.utc)


def il_y_a(jours):
    return MAINTENANT - timedelta(days=jours)


def pr(etat="closed", fusion=None, fermeture=None, position="a", nom="b", cible="main"):
    iso = lambda jours: il_y_a(jours).isoformat() if jours is not None else None
    return {
        "number": 1, "state": etat, "merged_at": iso(fusion),
        "closed_at": iso(fermeture if fermeture is not None else fusion),
        "head": {"ref": nom, "sha": position}, "base": {"ref": cible},
    }


def action(prs=(), nom="b", protegee=False, modif=30, avance=2):
    branche = {"name": nom, "protected": protegee, "commit": {"sha": "a"}}
    return decider(branche, list(prs), il_y_a(modif), avance, MAINTENANT)[0]


class Decisions(unittest.TestCase):
    def test_gardees(self):
        self.assertEqual(action([pr(fusion=20)], protegee=True), GARDER)
        self.assertEqual(action([pr(fusion=20), pr("open")]), GARDER)
        self.assertEqual(action([pr("open", nom="autre", cible="b")], avance=0), GARDER)
        self.assertEqual(action([pr("open")], nom="essai/x"), GARDER)

    def test_pr_fusionnee(self):
        self.assertEqual(action([pr(fusion=0)]), SUPPRIMER)
        self.assertEqual(action([pr(fusion=20, position="ancienne")]), SIGNALER)
        self.assertEqual(action([pr(fusion=20, position="ancienne")], avance=0), SIGNALER)

    def test_pr_fermee_sans_fusion(self):
        self.assertEqual(action([pr(fermeture=11)]), SUPPRIMER)
        self.assertEqual(action([pr(fermeture=9)]), ATTENDRE)
        self.assertEqual(action([pr(fermeture=30), pr(fermeture=2)]), ATTENDRE)
        self.assertEqual(action([pr(fermeture=30, position="ancienne")]), SIGNALER)

    def test_sans_pr(self):
        self.assertEqual(action(avance=0), SUPPRIMER)
        self.assertEqual(action(avance=0, modif=1), ATTENDRE)
        self.assertEqual(action(avance=1, modif=300), SIGNALER)

    def test_essai(self):
        self.assertEqual(action(nom="essai/x", modif=11), SUPPRIMER)
        self.assertEqual(action(nom="essai/x", modif=9), ATTENDRE)
        self.assertEqual(action(nom="essais", modif=11), SIGNALER)


if __name__ == "__main__":
    unittest.main()
