# Git et pull requests

À lire avant d'ouvrir une PR. Sommaire : [`RULES.md`](../RULES.md).

## 8. Git et PR

### Protection de `main`

- PR obligatoire, checks exigés (jobs de la CI et « PR / Titre de la PR »), pas de force-push ni de suppression. Aucune approbation exigée (le propriétaire travaille seul). Un agent ne contourne jamais le ruleset.

### Fusion

- **Squash** uniquement : une PR = un commit sur `main`, avec le titre et la description de la PR. Branche supprimée après fusion.
- **Fusion automatique des PR des agents**, `standards` compris :
  - à l'ouverture, activer la fusion automatique (squash) ; si la PR est déjà verte, GitHub refuse : la fusionner directement ;
  - CI rouge : corriger ;
  - PR dépendantes : n'activer la fusion qu'une fois les précédentes fusionnées, puis mettre la suivante à jour avec `main` en gardant les deux entrées (CHANGELOG, sommaire des ADR) ;
  - le propriétaire peut la désactiver pour relire.
- Branche d'essai ou PR fermée sans fusion : GitHub ne supprime la branche qu'après une fusion. L'agent supprime celle qu'il a créée, une fois l'essai terminé ; dans une session cloud de Claude Code, la suppression est refusée : il donne alors son nom et le lien `https://github.com/Apps-505/<repo>/branches/all` au propriétaire dans le compte rendu.
- PR de Dependabot : § 9 ([`ci.md`](ci.md)).

## Pièges

- Les agents ne peuvent modifier ni réglages, ni rulesets, ni étiquettes, ni secrets : pas-à-pas pour le propriétaire.
- Fusion automatique sans checks exigés : GitHub fusionne tout de suite. Ne pas l'activer dans un tel repo.
- Une autre session a pu modifier les règles : les relire avant d'ouvrir ou de fusionner une PR.
