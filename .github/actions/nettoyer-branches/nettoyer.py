"""Supprime les branches terminées d'un repo GitHub, ou affiche ce qui serait supprimé (passage à blanc).

Tout est décidé avant la première suppression : une erreur de lecture arrête le programme sans rien supprimer.
Dans le doute, la branche est gardée et signalée.
"""

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from urllib.parse import quote

DELAI_JOURS = 10
PREFIXE_ESSAI = "essai/"
SUPPRIMER, ATTENDRE, GARDER, SIGNALER = "à supprimer", "en attente", "gardée", "à vérifier"


def date(texte):
    return datetime.fromisoformat(texte.replace("Z", "+00:00"))


def decider(branche, prs, derniere_modif, en_avance, maintenant):
    """Renvoie (action, raison). `prs` : PR parties de cette branche, ou qui la visent ; `en_avance` : commits absents de main."""
    nom, position = branche["name"], branche["commit"]["sha"]
    limite = maintenant - timedelta(days=DELAI_JOURS)
    if branche["protected"]:
        return GARDER, "protégée"
    ouvertes = [pr for pr in prs if pr["state"] == "open"]
    if ouvertes:
        return GARDER, f"PR #{ouvertes[0]['number']} ouverte"

    parties = [pr for pr in prs if pr["head"]["ref"] == nom]
    # Une PR ne justifie la suppression que si la branche n'a pas bougé depuis.
    finies = [pr for pr in parties if pr["head"]["sha"] == position]
    fusionnees = [pr for pr in finies if pr["merged_at"]]
    if fusionnees:
        return SUPPRIMER, f"PR #{fusionnees[0]['number']} fusionnée"
    if finies:
        fermeture = max(finies, key=lambda pr: date(pr["closed_at"]))
        if date(fermeture["closed_at"]) < limite:
            return SUPPRIMER, f"PR #{fermeture['number']} fermée sans fusion depuis plus de {DELAI_JOURS} jours"
        return ATTENDRE, f"PR #{fermeture['number']} fermée sans fusion depuis moins de {DELAI_JOURS} jours"

    ancienne = derniere_modif < limite
    if nom.startswith(PREFIXE_ESSAI):
        if ancienne:
            return SUPPRIMER, f"essai sans modification depuis plus de {DELAI_JOURS} jours"
        return ATTENDRE, f"essai modifié depuis moins de {DELAI_JOURS} jours"
    if parties:
        return SIGNALER, f"modifiée après la fin de la PR #{parties[0]['number']}"
    if en_avance == 0:
        # Délai : une branche tout juste créée ne contient encore rien de plus que main.
        if ancienne:
            return SUPPRIMER, "sans PR, tout son contenu est dans la branche principale"
        return ATTENDRE, "sans PR ni contenu propre, récente"
    return SIGNALER, f"sans PR, {en_avance} commit(s) absent(s) de la branche principale"


def gh(*arguments):
    resultat = subprocess.run(["gh", "api", *arguments], capture_output=True, text=True)
    if resultat.returncode != 0:
        raise RuntimeError(f"gh api {' '.join(arguments)} : {resultat.stderr.strip()}")
    return resultat.stdout


def lister(chemin):
    pages = json.loads(gh("--paginate", "--slurp", chemin))
    return [element for page in pages for element in page]


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    actif = os.environ.get("ACTIF") == "true"
    supprimer = actif and os.environ.get("SUPPRIMER") == "true"
    maintenant = datetime.now(timezone.utc)
    principale = json.loads(gh(f"repos/{repo}"))["default_branch"]
    # Les branches d'abord : une PR ouverte ensuite est vue.
    branches = [b for b in lister(f"repos/{repo}/branches?per_page=100") if b["name"] != principale]
    # Une PR venue d'un fork peut porter le même nom de branche : elle ne compte pas.
    toutes = [
        pr for pr in lister(f"repos/{repo}/pulls?state=all&per_page=100")
        if pr["head"]["repo"] and pr["head"]["repo"]["full_name"] == repo
    ]

    decisions = []
    for branche in branches:
        nom, position = branche["name"], branche["commit"]["sha"]
        prs = [
            pr for pr in toutes
            if pr["head"]["ref"] == nom or (pr["state"] == "open" and pr["base"]["ref"] == nom)
        ]
        commit = json.loads(gh(f"repos/{repo}/commits/{position}"))
        modif = date(commit["commit"]["committer"]["date"])
        ecart = json.loads(gh(f"repos/{repo}/compare/{quote(principale, safe='')}...{position}"))
        decisions.append((nom, position, *decider(branche, prs, modif, ecart["ahead_by"], maintenant)))

    erreurs = 0
    lignes = []
    for nom, position, action, raison in sorted(decisions, key=lambda d: (d[2] != SUPPRIMER, d[2], d[0])):
        if action == SUPPRIMER and supprimer:
            chemin = f"repos/{repo}/git/{{}}/heads/{quote(nom, safe='/')}"
            try:
                # La branche a pu avancer depuis la décision.
                if json.loads(gh(chemin.format("ref")))["object"]["sha"] != position:
                    action, raison = SIGNALER, "modifiée pendant le nettoyage"
                else:
                    gh("-X", "DELETE", chemin.format("refs"))
                    action = "supprimée"
            except RuntimeError as erreur:
                erreurs += 1
                action = "échec"
                print(f"::error::{nom} : {erreur}")
        lignes.append(f"| `{nom}` | {action} | {raison} | `{position}` |")
        print(f"{action} : {nom} ({raison}) {position}")

    titre = "Nettoyage des branches" if supprimer else "Nettoyage des branches : passage à blanc, rien n'est supprimé"
    resume = [f"## {titre}", ""]
    if lignes:
        resume += ["| Branche | Action | Raison | Position |", "|---|---|---|---|", *lignes]
        resume += ["", "Recréer une branche : donner son nom et sa position à un agent."]
    else:
        resume.append("Aucune branche en plus de la branche principale.")
    print(titre)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fichier:
        fichier.write("\n".join(resume) + "\n")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
