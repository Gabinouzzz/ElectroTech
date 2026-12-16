# Conventions de réalisation d'un schéma (dossier type SEE Electrical Expert)

Modèle de référence : dossier réalisé par l'utilisateur sous SEE Electrical Expert (TP2, M1 15 kW + M2 2,2 kW, commande 24 V CC). Analyse détaillée : `exemples/04-analyse-schema-TP2.md`.
**Appliquer ces conventions par défaut à toute demande de schéma.**

## 1. Organisation du dossier
| Folio | Contenu |
|---|---|
| 1 | Page de garde (projet, client/établissement, dessinateur, date, indice) |
| 2 | Liste des folios |
| 3 | Schéma de puissance |
| 4 | Schéma de commande |
| 5+ | Borniers (page de garde borniers, liste, un folio par bornier : XP, XC…), nomenclature si demandée |
- Cadre à **colonnes numérotées** (21 colonnes sur un folio SEE A3), cartouche avec titre du projet, titre du folio, n° de folio, folio précédent / suivant, indice et modifications.
- Les renvois et références croisées s'écrivent au format **folio-colonne** : `4-8` = folio 4, colonne 8.

## 2. Folio de puissance
- **Arrivée à gauche** par flèches « venant de » et un bornier d'arrivée (`-XP` 9, 10, 11), puis les appareils de tête (sectionnement, protection générale : ex. `-Q1`, `-Q2`).
- **Jeux de barres horizontaux en haut du folio**, sur toute la largeur, terminés par des flèches « vers » à droite (continuité vers un autre folio).
- **Conducteur PE** tracé en haut (trait interrompu dans SEE), repéré `PE`, et descendu vers chaque masse (moteur, alimentation).
- **Départs verticaux**, de haut en bas : protection (disjoncteur moteur ou magnétique) → contacteur → relais thermique (si séparé) → bornier `-XP` → récepteur.
- **Bornier de puissance `-XP`** : une borne par conducteur de sortie (1, 2, 3 pour M1 ; 4, 5, 6 pour M2) **et une borne PE numérotée** par récepteur (XP12, XP13).
- **Repérage des fils (équipotentielles)** :
  - barres repérées par le n° de borne aval de l'appareil de tête (`L2`, `L4`, `L6`) ;
  - fils intermédiaires `L7`, `L8`, `L9` ;
  - sorties moteur `U2`, `V2`, `W2` ;
  - le fil continue avec le même n° tant qu'il garde le même potentiel.
- Sous chaque appareil : repère (`-Q3`, `-KM1`, `-F1`) et **référence croisée vers la commande** (bobine `4-8`, contacts auxiliaires `NO/4-20`).
- Plaque du récepteur : repère, puissance (`15 kW`), vitesse (tr/min).
- **Alimentation de la commande** prise sur le folio de puissance : disjoncteur (ex. 2P sur deux phases si **pas de neutre**) → alimentation 400 V~ / 24 V= → sorties `+` et `−` renvoyées vers le folio de commande avec leur n° de fil (`4` = +24 V, `2` = 0 V) et le renvoi `4-1`.

## 3. Folio de commande
- **+24 V en haut** (fil 4) et **0 V en bas** (fil 2), arrivant de la gauche avec le renvoi d'origine (`3-20 T1:+`, `3-20 T1:-`).
- Chaîne de sécurité en série, de haut en bas : relais thermique (NF 95-96) → **arrêt d'urgence** (coup de poing NF) → **arrêt** (BP NF) → **marche** (BP NO 13-14) en parallèle avec l'**auto-maintien** (KM1 NO) → bobine(s).
- **Bornier de commande `-XC`** pour tout ce qui est en porte ou en pupitre (BP, voyants) : chaque passage armoire ↔ porte passe par une borne (XC6 avant la chaîne, XC7 pour ramener l'auto-maintien en parallèle du BP marche, XC8 retour vers les bobines, XC2…XC5 vers les voyants, XC1 commun 0 V).
- **Numéros de fils de commande** sur chaque équipotentielle (1, 3, 5, 6…).
- **Bornes des contacts** indiquées : BP NF 21-22 ou 11-12, NO 13-14, bobines A1-A2, voyants X1-X2.
- **Signalisation** sur une même ligne horizontale, avec un libellé sous chaque voyant : présence tension, marche M1, marche M2, défaut. Un voyant **défaut commun** peut être alimenté par les contacts de défaut en parallèle (Q3, Q4, F1).
- **Tableau de références croisées sous chaque bobine** : symbole du contact + folio-colonne (pôles `3-7`, auxiliaires `NO/4-10`, `NO/4-18`).

## 4. Choix de commande retenus dans le modèle
- M2 « en marche automatique quand M1 fonctionne » : **bobine KM2 en parallèle avec KM1**, derrière le même auto-maintien. C'est la solution la plus simple. Variante : contact NO de KM1 en série avec KM2, pour pouvoir y ajouter ses propres conditions (aux. du disjoncteur, temporisation).
- Le relais thermique de M1 est en tête de chaîne : une surcharge de M1 arrête aussi M2.

## 5. Points de contrôle normatif à ajouter (sans changer le style)
- Contacts auxiliaires des disjoncteurs moteurs (Q3, Q4) en série dans les bobines si l'on veut interdire la marche quand le disjoncteur est ouvert (NF EN 60204-1 : état connu des protections).
- Lettre repère de l'alimentation à découpage : `G` (alimentation) ou `U` (convertisseur) selon le cours 03 ; `T` est réservé au transformateur.
- Mise à la terre du 0 V (NF EN 60204-1 §9.4.3) ou contrôleur d'isolement : à préciser.
- Repères de bornes sur tous les contacts (95-96 du thermique, 13-14 des auxiliaires).

## 6. Symboles et tracé attendus par le professeur (corrections du 16/12/2026)
Référence : la fiche du lycée « Reconnaître les symboles électriques » (NF EN 60617). En cas de doute, suivre cette fiche plutôt qu'une variante trouvée ailleurs.
- **Pas de points de connexion** : les dérivations se dessinent en T. Deux fils qui se croisent sans T ne sont pas reliés.
- **Ne pas annoter « point étoile »** : sur un démarrage étoile-triangle, on n'écrit que le n° de fil du pont des pôles de KM étoile.
- **Disjoncteur** (Q) : croix sur le contact fixe. Les déclencheurs forment **un seul cadre**, sous les pôles, avec une cellule par pôle : une rangée `I>` (magnétique), puis une rangée avec l'élément thermique (conducteur en « ⊐ »). Pas de petits carrés séparés par pôle.
- **Disjoncteur différentiel / bloc Vigi** : un tore (ovale) autour des conducteurs, relié en pointillé au mécanisme, avec le libellé `IΔn 30 mA`.
- **Relais thermique** (F) : en puissance, **un seul cadre** pour les 3 pôles, avec un élément thermique « ⊐ » par pôle. En commande, sur 95-96 (NF) et 97-98 (NO), l'actionneur est l'élément thermique « ⊐ » au bout du pointillé, sans cadre.
- **Interrupteur-sectionneur** : barre perpendiculaire avec un petit rond dessous, sur le contact fixe. **À fusibles** : le fusible est dessiné **sur la lame**, pas en série en dessous. **Sectionneur** seul : barre seule. **Interrupteur** seul : rond seul. **Contacteur** : demi-cercle.
- **Contact NF** : crochet de repos à droite, lame inclinée vers la droite qui s'y appuie. **Contact NO** : lame inclinée vers la gauche (l'organe mobile se déplace de gauche à droite).
- **BP** : actionneur « E ». **Coup de poing (AU)** : tête en demi-cercle, tige et cran « v » d'accrochage. **Bouton tournant** : actionneur en « ꞁ ». **Interrupteur de position** : triangle sur la lame.
- **Contacts temporisés travail** (55-56, 67-68) : double trait terminé par un « parachute » ouvert vers le contact.
- **Bobine temporisée travail** : carré à croix **à l'intérieur** du rectangle de la bobine, à gauche. Le carré noir plein désigne la temporisation repos.
- **Fusible à percuteur** : fusible avec un pointillé latéral vers le contact qu'il actionne.
- **Transformateur** : deux cercles, avec deux fils au primaire et deux fils au secondaire, séparés (ne jamais réunir les deux fils d'un enroulement en un seul point).
