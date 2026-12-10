# Exercice 02 — Cuve de traitement chimique (Distribution électrique, niveau 0)
Sources : `sources/Cuve_traitement_chimique_enonce.pdf`, `..._mise_au_net_schema.pdf` (ébauches manuscrites), `..._liste_materiels.pdf` (correction du formateur pour le matériel, vérifiée ci-dessous au regard des normes).

## Données
- Réseau **3 × 400 V + N + PE**, **Icc = 4,5 kA**.
- Chauffe : **3 jeux de résistances de 18 kW** chacun (triphasés).
- Pompe de recirculation : MAS **230/400 V, 4 pôles, Pu = 22 kW, η = 0,97, cos φ = 0,93**.
- Régulation de température **TOR**. Commande en **24 V AC**.
- Demandé : (1) schéma unifilaire de puissance ; (2) schéma développé puissance + commande ; (3) choix du matériel (tableau + notes de calcul, critères, extraits catalogue). Mise au net sous **SEE Electrical Expert**, en **multifilaire**, repères à compléter selon les normes.
- Cahier des charges de la commande : **2 auto-maintiens** (pompe ; relais de régulation). La **chauffe n'est possible que si la pompe tourne et qu'aucun disjoncteur de résistance n'est en défaut**. Voyants : marche pompe, marche chauffe, défaut pompe, défaut chauffe. Ajout demandé : voyant **présence tension**.

## 1. Notes de calcul
**Pompe**
- Couplage : petite tension moteur 230 V = tension **simple** du réseau → **ÉTOILE**.
- `Pabs = Pu / η = 22 000 / 0,97 ≈ 22,68 kW`
- `Ib = Pabs / (√3 · U · cos φ) = 22 680 / (√3 × 400 × 0,93) ≈ 35,2 A`
- 4 pôles → ns = 1500 tr/min.

**Résistances** (charge résistive, cos φ = 1)
- Par jeu : `Ib = P / (√3 · U) = 18 000 / (√3 × 400) ≈ 26,0 A`
- Les 3 jeux (54 kW) : `≈ 77,9 A` par phase.

**Général**
- `Ib ≈ 35,2 + 77,9 ≈ 113,1 A` par phase, plus la prise PC et le transformateur de commande (≈ 0,16 A).
- Avec la PC chargée à 16 A sur une phase : ≈ 129 A. On applique donc un coefficient d'utilisation à la PC (un PC consomme en pratique 1 à 2 A) → **≈ 115 A ≤ 125 A**.

**Pouvoirs de coupure** : chaque appareil doit avoir un PdC ≥ **4,5 kA**.

## 2. Schéma unifilaire de puissance (architecture)
```
 3x400V + N + PE   Icc = 4,5 kA
        │4
   Q0  ─/─  Interrupteur-sectionneur 4P 125 A (INS125)
        │4
   Q1  ─x─  Disjoncteur 4P 125 A courbe C 25 kA + bloc Vigi 30 mA type A
        │4
 ══════╪══════════════════╪═════════════════════╪══════════════════╪═══════
       │2 (L1+N)           │3 (+PE)              │3                 │2 (2 phases)
  Q2 ─x─ iDD40K 1P+N  Q3 ─x─ GV3P40       KM2 ─d─ LC1D50 (AC1)    Q7 ─x─ 2P 4 A
       │ 16 A 30 mA        │ 30-40 A            │                   │
       ⊥ Prise PC     KM1 ─d─ LC1D50          ├──────┬──────┐   T1 ⊗ 400/24 V 63 VA
                           │3                 │      │      │      │
                          (M1) 3~ Y      Q4 ─x─ Q5 ─x─ Q6 ─x─   Q8 ─x─ (secondaire)
                         22 kW 35,2 A    32 A   32 A   32 A        │
                                         R1     R2     R3       → commande 24 V ~
                                        18 kW  18 kW  18 kW
```
Dans l'ébauche, le symbole du disjoncteur général porte un tore en pointillés : c'est le **bloc différentiel (Vigi) associé**.

## 3. Analyse du schéma de commande (ébauche) et repères à compléter
L'alimentation 24 V AC vient du secondaire de T1. **S0 = arrêt d'urgence**, coup de poing à accrochage NF, en tête des circuits de commande des bobines. Les voyants sont piqués en amont de S0 : la signalisation reste active pendant un AU.

| Branche | Constitution (ordre) | Rôle |
|---|---|---|
| **KM1** (pompe) | S1 (NF, arrêt) → S2 (NO, marche) **∥ KM1 13-14** (auto-maintien) → contact de **Q3** (disjoncteur moteur fermé, sans défaut) → bobine KM1 A1-A2 | 1er auto-maintien. Arrêt prioritaire (S1 en série avant le maintien). |
| **KA1** (ordre de régulation) | S3 (NF, arrêt chauffe) → S4 (NO, marche chauffe) **∥ KA1** (auto-maintien) → contacts de position **OF des disjoncteurs Q4, Q5, Q6** (en série : pas de défaut) → bobine KA1 | 2e auto-maintien. Ses contacts sont à identifier et repérer (exigé par l'énoncé). |
| **KM2** (chauffe) | **KM1 NO** (la pompe tourne) → **KA1 NO** (ordre de chauffe) → **S5 thermostat TOR** (symbole θ) → bobine KM2 | Chauffe autorisée uniquement si la pompe tourne + l'ordre est donné + la régulation le demande. |
| H1 vert — marche pompe | KM1 NO → H1 | Vert = normal |
| H2 vert — marche chauffe | KM2 NO → H2 | |
| H3 rouge — défaut pompe | Contact défaut de Q3 (GV2AN11) → H3 | Rouge = défaut |
| H4 rouge — défaut chauffe | **3 contacts SD de Q4, Q5, Q6 en parallèle** → H4 | Un seul défaut suffit pour allumer H4 |
| H0 blanc — présence tension (à ajouter) | Directement sur le 24 V → H0 | Blanc = information |

Couleurs (cours 01) : BP **arrêt rouge / NF** (XB4BA42 × 2), BP **marche vert / NO** (XB4BA31 × 2), voyants **vert** marche, **rouge** défaut, **blanc** présence tension. AU XB4BS844 coup de poing rouge 2O+1F.

## 4. Matériel retenu (correction officielle) et justification
| Départ | Repère | Matériel | Référence | Qté | Justification |
|---|---|---|---|---|---|
| Général | Q0 | Interrupteur-sectionneur INS125 4P 125 A | 28911 | 1 | Sectionnement de tête, consignable, 125 A ≥ Ib |
| Général | Q1 | Disjoncteur NG125N 4P 125 A courbe C 25 kA | 18661 | 1 | Ib ≈ 115 A ≤ In = 125 A ; PdC 25 kA ≥ 4,5 kA |
| Général | Q1 | Bloc Vigi NG125 4P 125 A 30 mA type A | 19051 | 1 | Protection des personnes (différentiel) |
| Pompe | Q3 | Disjoncteur moteur GV3P40, 30 à 40 A | GV3P40 | 1 | Réglage **Ir = 35,2 A** (In en étoile), dans la plage 30-40 A ; magnéto-thermique ; fonction sectionneur |
| Pompe | Q3 | Contact auxiliaire GV 1O+1F | GV2AN11 | 1 | Contacts d'état / défaut pour la commande et H3 |
| Pompe | KM1 | Contacteur LC1D50 3P AC-3 50 A bobine 24 V~ | LC1D50AB7 | 1 | AC3 (moteur à cage, coupure moteur lancé) : 50 A ≥ 35,2 A ; bobine 24 V AC = tension de commande |
| Chauffe | KM2 | Contacteur LC1D50 3P bobine 24 V~ | LC1D50AB7 | 1 | Charge résistive → catégorie **AC1**. Il commute les 3 jeux, soit ≈ 78 A : vérifier que son courant **AC1** au catalogue est ≥ 78 A (80 A pour cette taille : on est à la limite) |
| Chauffe | Q4-Q6 | Disjoncteur iC60N 3P 32 A courbe C 10 kA | A9F77332 | 3 | Ib = 26 A ≤ In = 32 A ; courbe C (charge résistive, usage courant) ; PdC ≥ 4,5 kA |
| Chauffe | Q4-Q6 | Contact auxiliaire OF+SD/OF | A9A26919 | 3 | OF pour la condition « pas de défaut » ; SD pour le voyant défaut chauffe |
| PC annexe | Q2 | Disjoncteur différentiel iDD40K 1P+N 16 A courbe C 4,5 kA 30 mA type AC | A9DK1616 | 1 | Circuit de prise 16 A, 30 mA ; PdC 4,5 kA = Icc (juste suffisant) |
| Commande | Q7 | Disjoncteur iC60N 2P 4 A courbe C | A9F74204 | 1 | Protection du **primaire** de T1 (alimenté entre 2 phases en 400 V) |
| Commande | Q8 | Disjoncteur iC60N 1P+N 6 A courbe C | A9F74606 | 1 | Protection côté commande / secondaire (à confirmer sur le schéma) |
| Commande | T1 | Transformateur de commande et sécurité 230-400 V / 24 V~ 63 VA | Legrand 0 442 12 | 1 | Commande 24 V AC |
| Commande | S0 | AU coup de poing Ø40 pousser-tourner rouge 2O+1F | XB4BS84441 | 1 | Arrêt d'urgence |
| Commande | S1, S3 | BP rouge 1O | XB4BA42 | 2 | Arrêts (NF) |
| Commande | S2, S4 | BP vert 1F | XB4BA31 | 2 | Marches (NO) |
| Signalisation | H0 | Voyant DEL blanc 24 V | XB4BVB1 | 1 | Présence tension |
| Signalisation | H1, H2 | Voyant DEL vert 24 V | XB4BVB3 | 2 | Marche pompe / chauffe |
| Signalisation | H3, H4 | Voyant DEL rouge 24 V | XB4BVB4 | 2 | Défaut pompe / chauffe |
| Commande | KA1 | Relais RXG 2OF 5 A 24 V AC sur embase | RXG22B7PV | 1 | Relais de l'ordre de régulation (auto-maintien + autorisation KM2) |

## 5. Points de vigilance (écarts possibles entre la correction et les règles de l'art / normes)
1. **Contacteur de chauffe** : le choisir en **AC1** (résistif), pas en AC3. LC1D50 → ≈ 80 A en AC1 pour 78 A commutés : **marge quasi nulle**. Il faut le vérifier au catalogue, ou prendre un contacteur par jeu de résistances.
2. **Transformateur 63 VA** : le dimensionner avec l'**appel** des bobines, approximativement `S ≈ 0,8 × (Σ puissances de maintien + plus forte puissance d'appel)`. Un LC1D50 en 24 V~ a un appel de l'ordre de la centaine de VA (**valeur à lire dans le catalogue**) : vérifier que 63 VA suffit.
3. **Sélectivité différentielle** : le Vigi 30 mA en tête et l'iDD40K 30 mA en aval n'ont **aucune sélectivité** entre eux, et les fuites des résistances s'ajoutent sur le 30 mA général (risque de déclenchements intempestifs). C'est un point à discuter avec le formateur (les régimes de neutre seront vus dans un cours spécifique).
4. **Moteur couplé en étoile** sur 230/400 V : le réglage du disjoncteur moteur se fait sur le courant en ligne **en étoile** (35,2 A).
5. **Repérage** (cours 03 / 04) : Q (puissance), KM/KA, S, H, F, T, M, R, X ; bornes 1 à 6 / 1 à 8, auxiliaires 13-14 / 11-12, bobines A1-A2 ; références croisées KM1/KM2/KA1 entre les folios de puissance et de commande.
