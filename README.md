# ElectroTech — Skill Claude « électrotechnique-fr »

Skill Claude qui rend Claude compétent en **électrotechnique et distribution électrique**, en raisonnant d'abord selon les **normes françaises**, puis européennes, puis internationales.

## Ce que fait le skill
- **Concevoir et dimensionner** une installation : bilan de puissance, Ib ≤ In ≤ Iz, sections, chute de tension, courants de court-circuit, protection des personnes selon le régime de neutre (TT, TN, IT), sélectivité.
- **Lire, réaliser et corriger des schémas** : unifilaire, multifilaire, développé (puissance et commande). Symboles NF EN 60617, repérage (lettres repères, bornes 13-14 / 11-12 / 95-96, A1-A2), renvois folio.colonne, un folio par circuit.
- **Moteurs asynchrones** : plaque signalétique, couplage étoile/triangle, démarrage, inversion du sens de marche, choix de l'appareillage (contacteurs AC1-AC4, disjoncteurs moteurs, relais thermiques, courbes B/C/D/K/Z/MA, pouvoir de coupure).
- **Mise en service** : contrôles visuels, continuité du PE, isolement, tensions, ordre des phases, test DDR, rapport de mise en service.
- **Sécurité** : jamais de solution non conforme ; consignation et habilitation (NF C 18-510).

## Hiérarchie des sources
1. Normes et réglementation **françaises** (NF C 15-100, NF C 14-100, NF C 13-100/200, NF C 18-510, guides UTE, décrets)
2. Normes **européennes** (EN / CENELEC, règlements UE)
3. Normes **internationales** (CEI / IEC, ISO)
4. Connaissances générales et documentation constructeur

Les supports de cours servent à former le skill (niveau Bac Pro MELEC / BTS Électrotechnique, vocabulaire, méthodes). Ils ne remplacent pas les normes et ne sont pas versionnés dans ce dépôt.

## Structure
```
.claude-plugin/marketplace.json      catalogue de plugins (Claude Code)
plugins/electrotechnique-fr/
├── .claude-plugin/plugin.json
└── skills/electrotechnique-fr/
    ├── SKILL.md              instructions du skill
    ├── references/       normes, dimensionnement, régimes de neutre, mise en service, schémas
    └── exemples/         exercices résolus (plaque moteur, cuve, 2 moteurs en cascade, analyse TP2)
```

## Installation

### Claude Code (plugin)
Dans Claude Code, taper :
```
/plugin marketplace add Gabinouzzz/ElectroTech
/plugin install electrotechnique-fr@electrotech
```
Puis redémarrer Claude Code. Le skill se déclenche tout seul sur les questions d'électrotechnique.

### Application Claude (claude.ai, desktop, mobile)
Paramètres → Capacités (ou « Personnaliser » → Skills) → importer le fichier `electrotechnique-fr.zip`.
Pour le fabriquer : zipper le dossier `plugins/electrotechnique-fr/skills/electrotechnique-fr/` (le zip doit contenir le dossier avec `SKILL.md` dedans).

### Manuelle
Copier `plugins/electrotechnique-fr/skills/electrotechnique-fr/` dans `~/.claude/skills/`.
