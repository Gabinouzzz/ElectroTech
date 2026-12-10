# Dimensionnement

## Formules de base
- Monophasé : `Ib = P / (V · cos φ)`
- Triphasé : `Ib = P / (√3 · U · cos φ)`
- Conditions : `Ib ≤ In ≤ Iz` ; `I2 ≤ 1,45 · Iz`
- Courant admissible corrigé : `Iz = I0 · K` (K = produit des facteurs de correction)
- Chute de tension : `ΔU = b · (ρ1 · L/S · cos φ + λ · L · sin φ) · Ib`
  (b = 2 en mono, 1 en tri ; λ ≈ 0,08 mΩ/m)
- Résistivités (UTE C 15-105) — à confirmer avec le cours.

## Tableaux
_(À remplir à partir du cours : sections/calibres par type de circuit, chutes de tension admissibles, etc.)_

## Démarche « étude d'installation niveau 0 » (d'après l'exercice cuve, `exemples/02`)
1. Lister les récepteurs et calculer chaque **Ib** (moteur : passer par Pabs = Pu/η ; résistif : cos φ = 1).
2. Choisir le **couplage** des moteurs (cours 02).
3. Pour chaque départ : protection (calibre ≥ Ib, courbe, **PdC ≥ Icc**), commande (contacteur avec la **bonne catégorie d'emploi** : AC1 résistif, AC3 moteur, AC4 inversion / à-coups), auxiliaires nécessaires à la commande et à la signalisation.
4. Général : sectionnement + protection dimensionnés sur la somme des Ib (avec coefficients d'utilisation / de simultanéité) ; PdC ≥ Icc.
5. Commande : transformateur (tension, puissance incluant l'appel des bobines), protections primaire / secondaire.
6. Restituer : schéma unifilaire, schéma développé, tableau de matériel **départ / repère / désignation / référence / quantité / justification**.
