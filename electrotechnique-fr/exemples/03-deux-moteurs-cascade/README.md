# Exercice 03 — Deux moteurs en cascade, commande 24 V CC

## Demande
- **M1, 15 kW** : marche/arrêt avec **auto-maintien**, protection par **disjoncteur + relais thermique**.
- **M2** : démarre **automatiquement quand M1 est en marche**, protection par **disjoncteur moteur magnéto-thermique**.
- Circuit de commande en **24 V CC**, sur un **folio séparé**, avec BP et voyants.

## Fichiers
| Fichier | Contenu |
|---|---|
| `folio1_puissance.svg` / `.png` | Folio 1 : puissance, alimentation 24 V CC, notes de calcul |
| `folio2_commande.svg` / `.png` | Folio 2 : commande 24 V CC, signalisation, fonctionnement |
| `schema.html` | Les deux folios dans une page |
| `generer_schema.py` | Générateur des SVG (modifiable) |

## Hypothèses (à confirmer)
- Réseau 3 × 400 V + N + PE ; Icc et SLT non donnés : pouvoirs de coupure et protection différentielle à vérifier en amont.
- M1 : 400/690 V → **Δ sur 400 V** ; In ≈ 28 A (η ≈ 0,91, cos φ ≈ 0,85, **à remplacer par la plaque**).
- **M2 : puissance non donnée → 4 kW retenus** (In ≈ 8,2 A).
- Démarrage direct pour les deux moteurs.

## Choix
| Repère | Rôle | Choix | Justification |
|---|---|---|---|
| Q0 | Sectionnement de tête | Interrupteur-sectionneur 4P 63 A cadenassable | Ib total ≈ 28 + 8,2 + alim ≈ 37 A ; consignation |
| Q1 | Court-circuit M1 | Disjoncteur moteur **magnétique seul** 32 A (ex. GV2L32) | Le thermique est assuré par F1 |
| F1 | Surcharge M1 | Relais thermique 23-32 A (ex. LRD32), **Ir = In plaque** | Contacts 95-96 (NF, coupe KM1) et 97-98 (NO, voyant défaut) |
| KM1 | Commande M1 | Contacteur **AC-3** 32 A (15 kW / 400 V), bobine **24 V CC** (ex. LC1D32BD) + additif 2 NO (53-54, 63-64) | Moteur à cage coupé lancé |
| Q2 | Protection M2 | Disjoncteur moteur magnéto-thermique 6-10 A réglé à In (ex. GV2ME14) + aux. 13-14 + contact défaut 97-98 | Surcharge + court-circuit + sectionnement |
| KM2 | Commande M2 | Contacteur AC-3 9 A, bobine 24 V CC (ex. LC1D09BD) | |
| Q3 | Protection alim | Disjoncteur 1P+N 2 A courbe C (vérifier l'appel à la mise sous tension dans la notice de G1) | |
| G1 | Alimentation commande | Alimentation à découpage 230 V~ / 24 V= 2,5 A, sortie TBTS/TBTP | Bobines DC + voyants LED ≈ 0,3 A : large marge |
| F2 | Protection 24 V | Fusible 2 A sur le + | Protection des conducteurs de commande |

Les références sont des **exemples Schneider** à valider sur le catalogue en vigueur.

## Fonctionnement de la commande (folio 2)
1. **S0** (AU, coup de poing à accrochage NF) coupe toutes les bobines. Les voyants de défaut et H0 sont pris **avant** S0 : ils restent visibles pendant un AU.
2. **KM1** : F1 95-96 → Q1 13-14 → **S1 arrêt (NF)** → **S2 marche (NO) ∥ KM1 13-14** (auto-maintien) → bobine. L'arrêt est prioritaire (S1 en série avant le maintien).
3. **KM2** : Q2 13-14 → **KM1 53-54** → bobine. M2 démarre dès que KM1 est fermé et s'arrête avec lui. Un défaut de M2 n'arrête que M2.
4. Voyants : H0 blanc présence tension ; H1/H2 vert marche (KM1 63-64, KM2 13-14) ; H3 rouge défaut M1 (F1 97-98 ∥ Q1 97-98) ; H4 rouge défaut M2 (Q2 97-98).

## Points à discuter
- **Démarrage simultané** : M2 démarre en même temps que M1. Pour éviter le cumul des courants d'appel, ajouter une **temporisation travail** (KA1T) dans la branche KM2.
- **15 kW en direct** : Id ≈ 4 à 8 In (≈ 110 à 225 A). À valider avec le réseau et le distributeur, sinon démarrage étoile-triangle (moteur 400/690 V compatible) ou démarreur progressif.
- **0 V relié au PE** (NF EN 60204-1 §9.4.3) : un défaut à la masse provoque alors un court-circuit qui fait fonctionner F2, au lieu d'un démarrage intempestif.
- **Sections** : M1 ≈ 6 mm² et M2 1,5 mm² en ordre de grandeur, à calculer (Iz ≥ Ir, mode de pose, chute de tension) selon la NF C 15-100.
