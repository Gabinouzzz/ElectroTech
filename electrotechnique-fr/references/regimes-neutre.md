# Régimes de neutre (schémas de liaison à la terre, SLT)

Référence : NF C 15-100 partie 4-41 (protection contre les chocs électriques), CEI 60364-4-41.
Légende de fiabilité : ✅ confirmé par plusieurs sources concordantes ; ⚠️ sources divergentes ou une seule source ; ❓ à vérifier dans le texte normatif.

## Lettres
- 1re lettre : position du neutre du transformateur. **T** = relié à la terre, **I** = isolé ou relié par une impédance.
- 2e lettre : masses. **T** = reliées à une prise de terre, **N** = reliées au neutre.
- TN-C : neutre et PE confondus (PEN). TN-S : séparés. TN-C-S : PEN puis séparation (jamais l'inverse). ✅
- Le TN-C est interdit pour les sections < 10 mm² Cu (16 mm² Al) et pour les canalisations mobiles. ✅

## Temps de coupure maximaux (tableau 41A, circuits terminaux ≤ 32 A)
| U0 (V) | TN / IT 2e défaut (AC) | TT (AC) |
|---|---|---|
| 50 < U0 ≤ 120 | 0,8 s | 0,3 s |
| 120 < U0 ≤ 230 | **0,4 s** | **0,2 s** |
| 230 < U0 ≤ 400 | 0,2 s | 0,07 s |
| U0 > 400 | 0,1 s | 0,04 s |
✅ pour la ligne 230 V (plusieurs sources). ⚠️ pour les autres lignes (reprises de la CEI 60364-4-41, à confirmer).
Circuits de distribution et circuits > 32 A : 5 s en TN, 1 s en TT. ✅

## TT (schéma imposé par le distributeur en logement raccordé au réseau public BT)
- Condition : **RA · IΔn ≤ UL** avec RA = résistance de la prise de terre + conducteurs de protection des masses. ✅
- UL = **50 V** (locaux secs ou humides), **25 V** (locaux mouillés, chantiers, établissements agricoles). ✅
- RA max à UL = 50 V : 1 666 Ω (30 mA), 500 Ω (100 mA), 166 Ω (300 mA), 100 Ω (500 mA). Diviser par 2 à UL = 25 V. ✅
- En logement : la NF C 15-100 recommande une terre ≤ 100 Ω ; au-delà, le réaliser avec des DDR adaptés ou améliorer la terre. ⚠️ (valeur « 100 Ω » très répandue, statut exact recommandation/obligation à vérifier).
- Sélectivité différentielle : amont de type **S** (retardé) et IΔn amont ≥ 2 à 3 × IΔn aval. ✅

## TN
- Le défaut d'isolement est un court-circuit phase-PE : coupure par la protection de surintensité (disjoncteur ou fusible).
- Il faut vérifier que la **longueur de câble** ne dépasse pas la longueur maximale protégée :

  `Lmax = 0,8 · U0 · Sph / (ρ · (1 + m) · Ia)`

  - 0,8 : la tension au départ du circuit vaut environ 80 % de U0 pendant le défaut (hypothèse conventionnelle) ✅
  - ρ = 0,023 Ω·mm²/m pour le cuivre (1,25 × ρ20, conducteur chaud), 0,037 pour l'aluminium ✅
  - m = Sph / SPE
  - Ia = courant de fonctionnement **magnétique** : courbe B 5 In, C 10 In, D 20 In (bornes hautes) ; fusible : courant de fusion au temps du tableau 41A ✅
  - Formule valable jusqu'à 120 mm² ; au-delà, majorer R : +15 % (150), +20 % (185), +25 % (240 mm²) pour tenir compte de la réactance ✅
- Exemple : Cu 2,5 mm², m = 1, C16 → Lmax = 0,8 × 230 × 2,5 / (0,023 × 2 × 160) ≈ **62 m**. ✅
- Si Lmax est dépassée : augmenter la section, choisir une courbe plus basse (B), ajouter un DDR, ou une liaison équipotentielle supplémentaire.

## IT
- Le premier défaut ne donne qu'un courant faible : **pas de coupure obligatoire**, mais un **contrôleur permanent d'isolement (CPI)** est obligatoire, avec alarme. ✅
- Le premier défaut doit être recherché et éliminé rapidement (personnel qualifié présent). ✅
- Au deuxième défaut sur une autre phase : défaut double, se comporte comme un court-circuit. Coupure par les protections de surintensité, avec une longueur maximale protégée :
  - neutre non distribué : `Lmax = 0,8 · U0 · √3 · Sph / (2 · ρ · (1 + m) · Ia)` ✅
  - neutre distribué : `Lmax = 0,8 · U0 · S1 / (2 · ρ · (1 + m) · Ia)` (S1 = section du neutre si neutre plus petit) ✅
- Masses reliées individuellement ou par groupe à des terres distinctes : on applique la règle TT à chaque groupe (DDR). ✅
- Usages : continuité de service (hôpitaux, process continu, navires, mines).
- Limiteur de surtension obligatoire entre neutre (ou point milieu) du transfo HTA/BT et la terre. ⚠️ (cité couramment, à confirmer dans le texte).

## Choix d'un SLT (à présenter à l'utilisateur)
| Critère | TT | TN | IT |
|---|---|---|---|
| Coupure au 1er défaut | oui (DDR) | oui (surintensité) | non |
| Études de longueur | non | oui | oui (2e défaut) |
| Continuité de service | moyenne | moyenne | excellente |
| Personnel qualifié requis | non | oui pour les modifications | oui (recherche défaut) |
| Risque incendie | faible (DDR) | élevé en TN-C (courant de défaut fort) | faible |

## Sources consultées (sites secondaires, lus via moteur de recherche)
- Calcul TN / IT et tableau 41A : sites de formation et guides fabricants (Schneider Electric guide installation, Legrand). Les sites primaires (electrical-installation.org, legrand.fr) étaient bloqués par la politique réseau de la session : à relire directement si possible.
