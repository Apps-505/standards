"""Vérifie le découpage et les noms du code Kotlin (regles/code.md, § 4, « Découpage et noms »).

À lancer à la racine d'une appli, avec les noms de ses jeux si elle en a plusieurs :
    python3 decoupage.py papayoo skyjo
Bloquant : fichiers homonymes, nom du jeu absent. Simple avertissement : fichier de plus de 300 lignes.
"""

import os
import re
import subprocess
import sys

LIGNES_MAX = 300
REGLE = "https://github.com/Apps-505/standards/blob/main/regles/code.md#découpage-et-noms"
TYPES = ("class", "interface", "object", "typealias")
# Déclaration de premier niveau : sans retrait, annotations et modificateurs compris, récepteur d'extension ignoré.
DECLARATION = re.compile(
    r"^(?P<avant>(?:@[\w.:]+(?:\([^\n]*?\))?\s+)*(?:[a-z]+ )*?)"
    r"(?P<genre>class|interface|object|typealias|fun|val|var) "
    r"(?:<[^>\n]*> ?)?(?:[\w.]+(?:<[^>\n]*>)?\??\.)?`?(?P<nom>\w+)",
    re.M,
)
COMMENTAIRE = re.compile(r"/\*.*?\*/", re.S)


def nom_attendu(nom, jeu):
    """Nom à donner, selon la casse : PapayooTargetCard, papayooChangeText, PAPAYOO_MAX_DIGITS."""
    if nom.isupper():
        return f"{jeu.upper()}_{nom}"
    if nom[0].isupper():
        return jeu.capitalize() + nom
    return jeu + nom[0].upper() + nom[1:]


def est_test(chemin):
    return re.search(r"(^|/)src/\w*[tT]est/", chemin) is not None


def jeu_du_fichier(chemin, jeux):
    """Jeu dont un dossier du chemin porte le nom, ou None pour du code commun."""
    dossiers = chemin.split("/")[:-1]
    return next((jeu for jeu in jeux if jeu in dossiers), None)


def declarations(texte):
    """(ligne, genre, nom) des déclarations de premier niveau qui ne sont pas privées."""
    # Commentaires remplacés par autant de sauts de ligne, pour garder les numéros.
    texte = COMMENTAIRE.sub(lambda m: "\n" * m[0].count("\n"), texte)
    for m in DECLARATION.finditer(texte):
        if "private" not in m["avant"].split():
            yield texte.count("\n", 0, m.start("nom")) + 1, m["genre"], m["nom"]


def verifier(fichiers, jeux):
    """fichiers : {chemin: texte}. Renvoie (erreurs, avertissements), listes de (chemin, ligne, message)."""
    erreurs, avertissements = [], []
    vus = {}
    for chemin, texte in sorted(fichiers.items()):
        nom = os.path.basename(chemin)
        if nom in vus:
            erreurs.append((chemin, 1, f"{nom} existe déjà ({vus[nom]}) : donner un nom unique"))
        vus.setdefault(nom, chemin)
        lignes = len(texte.splitlines())
        if lignes > LIGNES_MAX and "Catalog" not in nom:
            avertissements.append((chemin, 1, f"{lignes} lignes, {LIGNES_MAX} visées : à découper si on y ajoute du code"))
        jeu = jeu_du_fichier(chemin, jeux)
        if jeu is None:
            continue
        if jeu not in nom.lower():
            erreurs.append((chemin, 1, f"fichier propre à un jeu : le nommer {nom_attendu(nom, jeu)}"))
        for ligne, genre, declare in declarations(texte):
            # Dans les tests, les fonctions et les données d'exemple gardent un nom court.
            if jeu in declare.lower() or (est_test(chemin) and genre not in TYPES):
                continue
            erreurs.append((chemin, ligne, f"{declare} est propre à un jeu : l'appeler {nom_attendu(declare, jeu)}, ou la rendre privée"))
    return erreurs, avertissements


def main(jeux):
    sortie = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.kt"], text=True)
    fichiers = {}
    for chemin in filter(None, sortie.split("\0")):
        if os.path.isfile(chemin):
            with open(chemin, encoding="utf-8") as f:
                fichiers[chemin] = f.read()
    if not fichiers:
        sys.exit("Aucun fichier Kotlin : à lancer à la racine d'une appli.")
    for jeu in jeux:
        if not any(jeu_du_fichier(chemin, [jeu]) for chemin in fichiers):
            sys.exit(f"Aucun dossier « {jeu} » : nom de jeu à corriger.")
    erreurs, avertissements = verifier(fichiers, jeux)
    for niveau, liste in (("warning", avertissements), ("error", erreurs)):
        for chemin, ligne, message in liste:
            print(f"::{niveau} file={chemin},line={ligne}::{chemin}:{ligne} : {message}")
    if erreurs:
        sys.exit(f"Découpage : {len(erreurs)} erreur(s). Règle : {REGLE}")
    print(f"Découpage : OK ({len(fichiers)} fichiers, {len(avertissements)} avertissement(s))")


if __name__ == "__main__":
    main(sys.argv[1:])
