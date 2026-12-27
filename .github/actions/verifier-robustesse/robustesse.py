"""Vérifie la robustesse du code Kotlin (regles/code.md, § 5, « Robustesse »).

À lancer à la racine d'une appli : python3 robustesse.py
Bloquant : échec avalé ou annulation masquée dans un ViewModel, ViewModel sans test, import qui traverse les couches,
@Suppress sans raison.
"""

import os
import re
import subprocess
import sys

REGLE = "https://github.com/Apps-505/standards/blob/main/regles/code.md#robustesse"
TEST = re.compile(r"(^|/)src/\w*[tT]est/")
IMPORT = re.compile(r"^import ([\w.]+)", re.M)
CATCH_GENERAL = re.compile(r"\bcatch \(\w+: (?:Exception|Throwable)\)")
# Couche du fichier : ce qu'elle n'importe pas.
DOMAINE_INTERDIT = re.compile(r"^(?:android|androidx)\.|^com\.leclaude\.\w+\.(?:data|feature|ui|media|widget)\.")
ECRAN_INTERDIT = re.compile(r"^com\.leclaude\.\w+\.data\.")


def ligne(texte, position):
    return texte.count("\n", 0, position) + 1


def erreurs_viewmodel(texte):
    for m in re.finditer(r"\brunCatching\b", texte):
        yield ligne(texte, m.start()), (
            "runCatching masque l'échec et l'annulation : utiliser try / catch (ou l'aide commune de l'appli, trySave), "
            "et afficher un message en cas d'échec"
        )
    for m in CATCH_GENERAL.finditer(texte):
        essai = texte[texte.rfind("try {", 0, m.start()):m.start()]
        if "CancellationException" not in essai:
            yield ligne(texte, m.start()), (
                "ce catch prend aussi l'annulation : ajouter avant lui "
                "« catch (e: CancellationException) { throw e } »"
            )


def erreurs_couches(chemin, texte):
    if "/domain/" in chemin:
        interdit, conseil = DOMAINE_INTERDIT, "domain ne dépend ni d'Android ni des autres couches"
    elif "/feature/" in chemin and "/di/" not in chemin:
        interdit, conseil = ECRAN_INTERDIT, "un écran ne connaît que domain : y placer l'interface ou le modèle"
    else:
        return
    for m in IMPORT.finditer(texte):
        if interdit.match(m[1]):
            yield ligne(texte, m.start()), f"import {m[1]} interdit ici : {conseil}"


def erreurs_suppress(texte):
    lignes = texte.splitlines()
    for i, contenu in enumerate(lignes):
        if not re.search(r"@(?:file:)?Suppress\(", contenu):
            continue
        avant = lignes[i - 1].strip() if i else ""
        if "//" not in contenu.split("Suppress(", 1)[1] and not avant.startswith("//"):
            yield i + 1, "@Suppress sans raison : l'écrire au bout de la ligne, « // Parce que… »"


def verifier(fichiers):
    """fichiers : {chemin: texte}. Renvoie la liste des (chemin, ligne, message)."""
    tests = "\n".join(texte for chemin, texte in fichiers.items() if TEST.search(chemin) and chemin.endswith("Test.kt"))
    cites = set(re.findall(r"\w+ViewModel\b", tests))
    erreurs = []
    for chemin, texte in sorted(fichiers.items()):
        trouvees = list(erreurs_suppress(texte))
        if not TEST.search(chemin):
            trouvees += erreurs_couches(chemin, texte)
            nom = os.path.basename(chemin)[:-3]
            if nom.endswith("ViewModel"):
                trouvees += erreurs_viewmodel(texte)
                if nom not in cites:
                    trouvees.append((1, f"ViewModel sans test : créer {nom}Test.kt, échecs d'enregistrement compris"))
        erreurs += [(chemin, numero, message) for numero, message in trouvees]
    return erreurs


def main():
    sortie = subprocess.check_output(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.kt"], text=True)
    fichiers = {}
    for chemin in filter(None, sortie.split("\0")):
        if os.path.isfile(chemin):
            with open(chemin, encoding="utf-8") as f:
                fichiers[chemin] = f.read()
    if not fichiers:
        sys.exit("Aucun fichier Kotlin : à lancer à la racine d'une appli.")
    erreurs = verifier(fichiers)
    for chemin, numero, message in erreurs:
        print(f"::error file={chemin},line={numero}::{chemin}:{numero} : {message}")
    if erreurs:
        sys.exit(f"Robustesse : {len(erreurs)} erreur(s). Règle : {REGLE}")
    print(f"Robustesse : OK ({len(fichiers)} fichiers)")


if __name__ == "__main__":
    main()
