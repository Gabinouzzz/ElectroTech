# Exercice 05 — Deux cuves, trois moteurs, transfert d'eau

Dossier complet au format des conventions (`references/conventions-schema.md`) :

| Folio | Fichier | Contenu |
|---|---|---|
| 1 | `folio1_garde` | Page de garde, synoptique des cuves, hypothèses |
| 2 | `folio2_liste` | Liste des folios |
| 3 | `folio3_puissance` | Arrivée 3 × 400 V + PE, Q0, départs M1/M2/M3 (disjoncteur moteur + contacteur), alimentation 24 V CC |
| 4 | `folio4_commande` | AU, transferts 1→2 / 2→1 avec arrêt sur niveau et verrouillage, agitateur, signalisation |
| 5 | `folio5_borniers` | Borniers XP / XC / XB, nomenclature avec justification |

`schema.html` regroupe les 5 folios. `generer_schema.py` les régénère (SVG), puis les PNG sont faits par capture navigateur.

## Hypothèses (à remplacer par les données réelles)
- 3 × 400 V + PE, neutre non distribué, SLT TT, DDR 300 mA en amont.
- M1, M2 : pompes 4 kW (In ≈ 8,2 A) ; M3 : agitateur 1,5 kW (In ≈ 3,5 A) ; démarrage direct.
- Commande 24 V CC par alimentation à découpage entre L1 et L2 ; 0 V relié au PE (NF EN 60204-1 §9.4.3).

## Logique de commande
- Transfert 1→2 (KM1) : S2, si Q1 fermé, cuve 1 non vide (B1), cuve 2 non pleine (B4), KM2 au repos. Les flotteurs sont placés **après** l'auto-maintien : quand la cuve d'arrivée est pleine ou la cuve de départ vide, KM1 retombe et le transfert s'arrête seul.
- Transfert 2→1 (KM2) : idem avec S3, B3, B2.
- Verrouillage électrique par les contacts NF 21-22 croisés : les deux pompes ne tournent jamais ensemble.
- Agitateur (KM3) : S5 / S4, autorisé si la cuve 2 n'est pas au niveau bas (2e contact de B3).
- AU S0 (catégorie 0) en tête ; S1 arrête les deux transferts.
- H0 (tension) et H4 (défaut commun Q1/Q2/Q3 97-98) sont pris avant l'AU.

## Pistes pour aller plus loin
- Remplacer les flotteurs par des capteurs de niveau analogiques + automate.
- Ajouter un sélecteur Manu / Auto (transfert automatique cyclique).
- Démarreur progressif ou variateur sur les pompes (coups de bélier).
