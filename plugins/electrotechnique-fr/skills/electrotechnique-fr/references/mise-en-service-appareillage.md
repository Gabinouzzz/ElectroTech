# Valeurs de mise en service et d'appareillage

Légende : ✅ confirmé (sources concordantes) ; ⚠️ divergent ou source unique ; ❓ à vérifier dans le texte normatif.

## Mesures avant mise sous tension (NF C 15-100 partie 6)
### Résistance d'isolement (tableau 61A) ✅
| Tension nominale du circuit | Tension d'essai (continu) | Résistance minimale |
|---|---|---|
| TBTS / TBTP | 250 V | 0,25 MΩ |
| ≤ 500 V (dont 230/400 V) | 500 V | **0,5 MΩ** |
| > 500 V | 1000 V | 1 MΩ |
Piège : beaucoup de sites annoncent « 1 MΩ » pour le 230/400 V ; c'est la valeur de la CEI 60364-6 récente (≥ 1 MΩ à 500 V). ⚠️ Citer la valeur de l'édition NF C 15-100 applicable et signaler l'écart.
Débrancher les appareils électroniques (et les parafoudres) avant l'essai.

### Continuité des conducteurs de protection
- Mesure à faible tension (4 à 24 V), courant ≥ 0,2 A. ✅
- La norme n'impose pas une valeur unique : la résistance doit être cohérente avec la section et la longueur. La valeur **2 Ω** du cours est une valeur pratique courante (diagnostics, CONSUEL). ⚠️
- EN 60204-1 (machines) : vérification de la continuité du circuit de protection (essai avec 0,2 à 10 A, 50 Hz). ⚠️

### Prise de terre (TT)
- Mesure par méthode des piquets (62 %) ou boucle de défaut ; RA ≤ UL / IΔn (voir `regimes-neutre.md`). ✅

## Dispositifs différentiels (EN 61008 / EN 61009) ✅
| Type | IΔn | 2 IΔn | 5 IΔn |
|---|---|---|---|
| Général (instantané) | ≤ 300 ms | ≤ 150 ms | ≤ 40 ms |
| S (sélectif) | 130 à 500 ms | 60 à 200 ms | 50 à 150 ms |
- Non-déclenchement garanti à IΔn / 2. ✅
- Types : **AC** (alternatif sinusoïdal), **A** (+ composante continue pulsée), **F** (+ fréquences mixtes, variateurs monophasés), **B** (+ continu lisse, variateurs triphasés, IRVE). ✅
- Logement (NF C 15-100 : 2024) : au moins 2 DDR 30 mA, au moins 1 de type A, 8 circuits max par DDR ; type A (ou F) pour la plaque de cuisson et le lave-linge ; F recommandé pour pompe à chaleur. ⚠️ (le nombre de DDR selon la surface vient de 2015, statut exact en 2024 contesté).
- Bouton test : vérifie la mécanique, pas le seuil. Le contrôle réel se fait au testeur (seuil et temps). ✅

## Disjoncteurs
### Courbes (EN 60898-1, domestique) ✅
| Courbe | Déclenchement magnétique | Usage |
|---|---|---|
| B | 3 à 5 In | grandes longueurs, générateurs |
| C | 5 à 10 In | usage général |
| D | 10 à 20 In | forts appels (transfos, moteurs) |
⚠️ Le cours donne D = 10 à 14 In : c'est le seuil de certains disjoncteurs industriels (EN 60947-2) ; la EN 60898-1 fixe 10 à 20 In.
- Courbes **Z** (≈ 2,4 à 3,6 In, électronique) et **K** (≈ 8 à 12 In ou 10 à 14 In selon fabricant) : hors EN 60898-1, définies par le fabricant. ⚠️
- Zone thermique : non-déclenchement à 1,13 In, déclenchement < 1 h à 1,45 In (In ≤ 63 A). ✅

### Disjoncteur moteur, relais thermique (EN 60947-4-1) — classes de déclenchement à 7,2 Ir, à froid ✅
| Classe | Temps de déclenchement |
|---|---|
| 10A | 2 s < t ≤ 10 s |
| 10 | 4 s < t ≤ 10 s |
| 20 | 6 s < t ≤ 20 s |
| 30 | 9 s < t ≤ 30 s |
- Pas de déclenchement à 1,05 Ir (à froid, 2 h) ; déclenchement à 1,2 Ir en moins de 2 h. ✅
- Choisir la classe selon le temps de démarrage : classe 10 démarrage normal (< 10 s) ; 20 ou 30 pour les démarrages lourds (ventilateurs de forte inertie, broyeurs). ✅
- Réglage : Ir = courant nominal plaque du moteur (au couplage utilisé).

## Contacteurs — catégories d'emploi (EN 60947-4-1) ✅
| Catégorie | Usage | Établissement / coupure |
|---|---|---|
| AC-1 | charges non inductives ou faiblement inductives (résistances, cos φ ≥ 0,95) | In / In |
| AC-2 | moteurs à bagues : démarrage, coupure | 2,5 In |
| AC-3 | moteurs à cage : démarrage, coupure moteur lancé | 6 In / In |
| AC-4 | moteurs à cage : inversion, marche par à-coups, freinage par contre-courant | 6 In / 6 In |
| AC-15 | auxiliaires de commande (bobines AC) | |
| DC-13 | auxiliaires de commande (bobines DC, électroaimants) | |

## Équipement électrique des machines (EN 60204-1:2018 + A1:2025)
### Couleurs des boutons-poussoirs ✅
- Marche / mise sous tension : **blanc** de préférence (gris, noir, vert admis ; **rouge interdit**).
- Arrêt / mise hors tension : **noir** de préférence (gris, blanc admis ; rouge admis mais pas près d'un arrêt d'urgence ; **vert interdit**).
- Arrêt d'urgence : **rouge sur fond jaune**, à accrochage (tête coup de poing).
- Réarmement : **bleu** (aussi blanc, gris, noir).
- Voyants : rouge = urgence / danger ; jaune = anormal ; vert = normal ; bleu = action obligatoire ; blanc = neutre.

### Catégories d'arrêt ✅
- **Catégorie 0** : arrêt par coupure immédiate de l'alimentation des actionneurs (arrêt non contrôlé).
- **Catégorie 1** : arrêt contrôlé, alimentation maintenue jusqu'à l'arrêt, puis coupée.
- **Catégorie 2** : arrêt contrôlé, alimentation maintenue.
- **Arrêt d'urgence : catégorie 0 ou 1 uniquement** (EN 60204-1 et ISO 13850). Le choix résulte de l'appréciation des risques. ✅ (concordance blog + guide Schneider ; texte normatif non lu directement)

### Circuits de commande ✅
- Alimentés par un **transformateur à enroulements séparés** dès qu'il y a plus d'une bobine ou un appareil hors de l'armoire.
- Tension recommandée : 24 V (AC 50 Hz ou DC), ≤ 277 V AC.
- §9.4.3 : un côté du circuit de commande (0 V) est relié au circuit de protection ; ou bien circuit non relié à la terre avec un contrôleur d'isolement. Les contacts de commande sont placés côté **non relié** à la masse, la bobine côté 0 V (un défaut à la masse ne doit pas provoquer de démarrage intempestif).

## Habilitation électrique (NF C 18-510) ✅
Structure : **lettre du domaine** (B = BT et TBT, H = HTA et HTB) + **chiffre** (0 travaux non électriques, 1 exécutant, 2 chargé de travaux) + **lettre complémentaire** (V voisinage renforcé, T travaux sous tension, N nettoyage sous tension, X spécial).
| Symbole | Signification |
|---|---|
| B0 / H0 / H0V | non-électricien, travaux non électriques (H0V : en voisinage renforcé HT) |
| B1 / B1V | exécutant électricien, travaux hors tension (V : au voisinage) |
| B2 / B2V | chargé de travaux (V : au voisinage) |
| B2V Essai | chargé d'essais |
| BC / HC | chargé de consignation |
| BR | chargé d'intervention BT générale (dépannage, mesurage, raccordement ; peut consigner pour lui-même) |
| BS | intervention élémentaire (remplacement fusible, lampe, prise à l'identique) |
| BE Manœuvre / Mesurage / Vérification / Essai | opérations spécifiques |
| BP | opérations élémentaires sur chaîne photovoltaïque |
| BF / HF | travaux de fouille près de canalisations enterrées (amendement A1) |
- Le B0V n'existe plus depuis le passage du recueil UTE C 18-510 à la NF C 18-510 ; H0V subsiste. ⚠️
- L'habilitation est délivrée par l'employeur après formation ; recyclage recommandé tous les 3 ans. ✅

## Rendement des moteurs (règlement UE 2019/1781, modifié par 2021/341) ✅
- Depuis le **1/07/2021** : IE3 pour les moteurs triphasés 0,75 à 1000 kW (2, 4, 6, 8 pôles) ; IE2 de 0,12 à 0,75 kW.
- Depuis le **1/07/2023** : **IE4 pour les moteurs 2, 4 et 6 pôles de 75 à 200 kW** ; IE2 pour les moteurs Ex eb et monophasés ≥ 0,12 kW.
- Exclusions : moteurs freins, moteurs spéciaux listés en annexe I. Variateurs : classe IE2 exigée.
- Le règlement remplace le règlement (CE) n° 640/2009.
