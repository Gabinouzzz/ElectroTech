# Dimensionnement

Légende : ✅ confirmé (sources concordantes) ; ⚠️ divergent ou source unique ; ❓ à vérifier dans le texte normatif.
Normes de calcul : NF C 15-100 partie 5-52 (canalisations), **guide UTE C 15-105** (méthodes de détermination des sections), NF EN 60909-0 (courants de court-circuit).

## Formules de base
- Monophasé : `Ib = P / (V · cos φ)` ; triphasé : `Ib = P / (√3 · U · cos φ)`.
- Moteur : `Pabs = Pu / η`, puis Ib = Pabs / (√3 · U · cos φ). Prendre de préférence le courant de plaque.
- Coefficients : Ib d'un départ = ΣP × ku (utilisation) × ks (simultanéité) × ke (extension).
- **Conditions : `Ib ≤ In ≤ Iz` et `I2 ≤ 1,45 · Iz`** (I2 = courant de fonctionnement conventionnel de la protection). ✅
  - Disjoncteur (EN 60898 / EN 60947-2) : I2 ≤ 1,45 In ⇒ la 2e condition est automatiquement satisfaite si In ≤ Iz. ✅
  - Fusible gG : I2 = k2 · In avec k2 = 1,6 à 1,9 selon calibre. On écrit `In ≤ Iz / k3`, avec **k3 = 1,31 si In < 16 A, 1,10 si In ≥ 16 A**. ✅

## Courant admissible Iz
- `Iz = I0 · K` avec `K = K1 · K2 · K3 (· Kn · Ks)` : ✅
  - K1 (ou f1) : mode de pose (lettre de sélection) ;
  - K2 : groupement de circuits ;
  - K3 : température ambiante (ou du sol) ;
  - Kn : neutre chargé (harmoniques de rang 3) ; Ks : symétrie (câbles en parallèle).
- Lettres de sélection : **B, C, E, F** (air libre et conduits), **D** (enterré). ✅
- Tableaux de l'UTE C 15-105 / NF C 15-100 : 52C (lettres), 52G/52H (facteurs de groupement), 52J/52K (température), 52O à 52Q (enterré). ⚠️ (numérotation reprise par plusieurs sites, mais elle a pu changer dans l'édition 2024).
- Isolant : **PVC 70 °C, PR/EPR 90 °C** (Iz plus élevée en PR). ✅

## Logement : sections et protections usuelles (NF C 15-100, partie 10 en 2024)
| Circuit | Section Cu | Protection disjoncteur |
|---|---|---|
| Éclairage (8 points max) | 1,5 mm² | 16 A (10 A souvent conseillé) ✅ |
| Prises 16 A (≤ 8 socles) | 1,5 mm² | 16 A ✅ |
| Prises 16 A (≤ 12 socles) | 2,5 mm² | 20 A ✅ |
| Circuits spécialisés (lave-linge, lave-vaisselle, four…) | 2,5 mm² | 20 A ✅ |
| Cuisson monophasée | 6 mm² | 32 A ✅ |
| Cuisson triphasée | 2,5 mm² | 20 A ✅ |
| Chauffe-eau | 2,5 mm² | 20 A ✅ |
| VMC | 1,5 mm² | 2 A (ou 16 A selon fabricant) ⚠️ |
| IRVE (prise renforcée / borne 7,4 kW) | 2,5 mm² / 10 mm² | 20 A / 40 A ⚠️ (dépend de la borne, partie 7-722) |

## Chute de tension
- Formule (UTE C 15-105) : `ΔU = b · (ρ1 · L/S · cos φ + λ · L · sin φ) · Ib` ; `ΔU% = 100 · ΔU / U0`. ✅
  - b = 2 en monophasé, 1 en triphasé (ΔU entre phase et neutre) ; λ = **0,08 mΩ/m** ✅
  - ρ1 = **0,0225 Ω·mm²/m** (Cu), **0,036** (Al) pour la chute de tension (ρ à la température de service). Certains documents prennent 0,023 / 0,037. ⚠️ (dépend de l'édition du guide ; l'écart est négligeable).
- Limites (depuis l'origine de l'installation) : ✅
  | Alimentation | Éclairage | Autres usages |
  |---|---|---|
  | Réseau public BT | **3 %** | **5 %** |
  | Poste privé HTA/BT | 6 % | 8 % ⚠️ (une seule source fiable trouvée) |
- Démarrage moteur : ΔU transitoire couramment limitée à 15 % au démarrage (8 % cité aussi). ⚠️ Vérifier avec la norme et le cahier des charges.

## Courant de court-circuit
- Transformateur (approximation, réseau amont infini) : `Icc ≈ In / ucc` avec `In = Sn / (√3 · U20)`. ✅
  Ex. : 630 kVA, 410 V, ucc = 4 % → In ≈ 887 A, Icc ≈ 22 kA.
- Méthode des impédances : on additionne R et X du réseau amont, du transfo, des câbles jusqu'au point de défaut. ✅
  - `ZT = (ucc / 100) · U20² / Sn`
  - Câble : R = ρ · L / S (ρ = 0,018 Cu à 20 °C pour Icc max), X = 0,08 mΩ/m
  - `Icc3 = c · U20 / (√3 · √(ΣR² + ΣX²))`… (en pratique U20 = 410 V à vide ; le facteur de tension c de la NF EN 60909 vaut 1,05 à 1,1 pour Icc max). ⚠️
- Pouvoir de coupure : **PdC ≥ Icc max** au point d'installation (ou filiation documentée par le fabricant). ✅
- Icc min (en bout de ligne) sert à vérifier le déclenchement magnétique (voir Lmax, `regimes-neutre.md`).

## Démarche « étude d'installation niveau 0 » (d'après l'exercice cuve, `exemples/02`)
1. Lister les récepteurs et calculer chaque **Ib** (moteur : passer par Pabs = Pu/η ; résistif : cos φ = 1).
2. Choisir le **couplage** des moteurs (cours 02).
3. Pour chaque départ : protection (calibre ≥ Ib, courbe, **PdC ≥ Icc**), commande (contacteur avec la **bonne catégorie d'emploi** : AC1 résistif, AC3 moteur, AC4 inversion / à-coups), auxiliaires nécessaires à la commande et à la signalisation.
4. Général : sectionnement + protection dimensionnés sur la somme des Ib (avec coefficients d'utilisation / de simultanéité) ; PdC ≥ Icc.
5. Commande : transformateur (tension, puissance incluant l'appel des bobines), protections primaire / secondaire.
6. Vérifier Iz (facteurs K), ΔU, Lmax selon le SLT.
7. Restituer : schéma unifilaire, schéma développé, tableau de matériel **départ / repère / désignation / référence / quantité / justification**.
