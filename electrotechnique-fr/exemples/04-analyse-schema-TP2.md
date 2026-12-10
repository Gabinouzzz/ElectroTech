# Exemple 04 — Analyse du schéma TP2 réalisé par l'utilisateur (SEE Electrical Expert)

Document source : PDF SEE de l'utilisateur, 8 pages (non versionné). Il est proche de la solution proposée par le formateur. Il sert de **modèle de style** : voir `references/conventions-schema.md`.

## Données du TP
- Réseau **3 × 400 V + PE, sans neutre**.
- **M1 15 kW** : marche/arrêt, auto-maintien. Protection : disjoncteur magnétique Q3 + relais thermique F1.
- **M2 2,2 kW** : marche automatique quand M1 fonctionne. Protection : disjoncteur moteur magnéto-thermique Q4.
- Commande **24 V CC** sur un folio séparé, avec BP et voyants.

## Structure du dossier
1. Page de garde
2. Liste des folios
3. Schéma de puissance
4. Schéma de commande
5. à 8. Borniers : page de garde, liste, bornier XP (puissance), bornier XC (commande)

## Comparaison avec l'exercice 03 (premier essai de Claude)
| Point | Schéma de l'utilisateur (modèle) | Exercice 03 (Claude) | À retenir |
|---|---|---|---|
| Réseau | 3 × 400 V + PE, sans neutre | Neutre supposé | Ne pas supposer de neutre : demander, ou s'en passer |
| Alim 24 V | Q5 2P entre deux phases → alim 400 V~/24 V= | Q3 1P+N → alim 230 V~ | Alimenter entre phases quand il n'y a pas de neutre |
| Tête | Bornier XP 9-11, Q1 + Q2 | Q0 seul | Bornier d'arrivée repéré |
| Barres | Horizontales en haut, flèches de continuité | Horizontales, sans flèches | Flèches « vers / venant de » |
| PE | En haut, distribué ; bornes PE numérotées (XP12, XP13) | Barre en bas, bornes PE non numérotées | Numéroter les bornes PE |
| Fils | Repérés : L2 L4 L6, L7 L8 L9, U2 V2 W2 ; commande 1 à 6 | Non repérés | **Toujours numéroter les fils** |
| Bornier commande | XC pour BP et voyants, auto-maintien ramené par XC7 | Absent | **Bornier XC pour tout ce qui est en porte** |
| M2 auto | Bobine KM2 en parallèle avec KM1 | KM1 53-54 en série avec KM2 + aux. Q2 | Les deux conviennent. Le parallèle est plus simple ; la série permet d'ajouter des conditions |
| Défauts | 1 voyant commun (Q3 ∥ Q4 ∥ F1) | 2 voyants | Suivre le cahier des charges ; par défaut, un défaut commun |
| Repères BP | S1 AU, S2 arrêt, S3 marche | S0 AU, S1 arrêt, S2 marche | Numéroter dans l'ordre du circuit |
| Références croisées | Tableau de symboles sous les bobines, format `4-8` | Texte `▸ 2.3` | Format folio-colonne avec tiret |
| Folio | 21 colonnes, page de garde, liste des folios | 10 colonnes, 2 folios | Dossier complet |
| M2 | 2,2 kW (donnée du TP) | 4 kW supposés | Demander la donnée manquante avant de supposer |

## Remarques constructives sur le schéma de l'utilisateur
1. **Alimentation 24 V repérée `T1`** : une alimentation à découpage AC/DC se repère plutôt `G` ou `U` (cours 03 : T = transformateur, U = convertisseur).
2. **Bornes non indiquées** sur certains contacts : F1 (95-96 / 97-98), auxiliaires de Q3 / Q4, auto-maintien KM1 (13-14). À ajouter pour le câblage.
3. **Disjoncteurs moteurs** : leurs auxiliaires ne servent qu'au voyant défaut. On peut aussi mettre un NO en série dans les bobines (pas de commande si le disjoncteur est ouvert).
4. **0 V** non relié au PE : à justifier (NF EN 60204-1 §9.4.3 : mise à la terre du circuit de commande, ou contrôleur d'isolement).
5. **Démarrage simultané** de M1 (15 kW) et M2 : cumul des courants d'appel. Une temporisation sur KM2 peut être envisagée si le réseau est faible.
