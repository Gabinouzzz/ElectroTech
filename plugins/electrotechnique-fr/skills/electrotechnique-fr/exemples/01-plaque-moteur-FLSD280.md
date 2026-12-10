# Exercice 01 — Exploiter la plaque signalétique d'un MAS

**Énoncé** : moteur FLSD 280 M4 B3, 90 kW, cos φ = 0,83, η = 94,9 %, 400/690 V, 166/96 A, 1485 tr/min, 50 Hz. Réseau 230/400 V.
Déterminer le couplage, Pabs, le glissement, le couple utile, la puissance réactive et le courant de démarrage direct.

## Résolution
1. **Couplage** : petite tension du moteur = 400 V = tension **composée** du réseau → **triangle**. Le courant en ligne est donc 166 A.
2. **Puissance absorbée** : `Pabs = Pu / η = 90 000 / 0,949 ≈ 94,8 kW`.
   Vérification : `√3 · 400 · 166 · 0,83 ≈ 95,5 kW` (cohérent à l'arrondi près).
3. **Vitesse de synchronisme** : 4 pôles → p = 2 → `ns = f/p = 50/2 = 25 tr/s = 1500 tr/min`.
4. **Glissement** : `g = (1500 − 1485) / 1500 = 0,01 = 1 %`.
5. **Couple utile** : `Ω = 2π · 1485 / 60 ≈ 155,5 rad/s` → `C = Pu / Ω = 90 000 / 155,5 ≈ 579 N·m`.
6. **Pertes** : `ΣP = Pabs − Pu ≈ 4,8 kW`.
7. **Puissance réactive** : `tan φ = 0,672` → `Q = Pabs · tan φ ≈ 63,7 kvar`.
8. **Démarrage direct** : `Id ≈ 4 à 8 × In = 664 à 1328 A`. Le couple de démarrage vaut environ 2 à 3 Cn.

**Points de vigilance** : 90 kW est la puissance **utile**, pas la puissance absorbée. Le relais thermique / disjoncteur moteur se règle sur le courant **en ligne du couplage utilisé** (166 A en Δ). Ce moteur > 75 kW : voir la remarque IE4 dans `cours/ERRATA.md`.
