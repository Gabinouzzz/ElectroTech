# Normes et textes de référence

> Ordre d'application : **1. France (NF, UTE, décrets) → 2. Europe (EN, HD, règlements UE) → 3. International (CEI/IEC, ISO)**.
> Toujours citer l'édition. Ne rien inscrire sans source.

| Rang | Organisme | Exemples |
|---|---|---|
| 1 — France | AFNOR / UTE, législateur | NF C 15-100, NF C 14-100, NF C 13-100, NF C 18-510, UTE C 15-105, Code du travail (art. R4215-x, R4226-x) |
| 2 — Europe | CENELEC, UE | EN 60204-1, EN 61008/61009, EN 60898, EN 60617, HD 60364, règlement UE 2019/1781 |
| 3 — Monde | CEI / IEC, ISO | CEI 60364, CEI 60947-2 / -4-1, CEI 60034-30 |

| Texte | Domaine |
|---|---|
| NF C 15-100 (série 2024) | Installations électriques BT. Publiée en août 2024, découpée en parties (ex. 4-41 chocs électriques, 5-52 canalisations, 6 vérifications, 7-722 IRVE, 8-1 efficacité énergétique, 10 logement). **Obligatoire depuis le 1/09/2025** (l'édition 2002 + amendements reste applicable aux chantiers antérieurs). |
| EN 60204-1 (IEC 60204-1) | Équipement électrique des machines (couleurs, commande, AU) — cours 01 |
| UTE C 15-105 | Guide pratique : sections, chutes de tension, Icc |
| NF C 14-100 | Branchements BT raccordés au réseau public de distribution |
| NF C 13-100 / NF C 13-200 | Postes de livraison HTA / installations HT |
| NF C 18-510 | Prévention du risque électrique, habilitations |
| NF EN 60617 | Symboles graphiques des schémas — cours 03 |
| NF EN 60898 / CEI 60947-2 | Disjoncteurs domestiques (Icn) / industriels (Icu, Ics) — cours 06 |
| NF EN 61008 / 61009 | Interrupteurs / disjoncteurs différentiels (temps de déclenchement) — cours 01 |
| CEI 60947-4-1 | Contacteurs et démarreurs (catégories AC, classes de déclenchement) — cours 06 |
| CEI 60034-30 | Classes de rendement IE des moteurs — cours 02 |
| Décret du 14/11/1988 ; décret du 31/10/1973 (ERP) | Obligation de plans et schémas — cours 03 |

## Domaines de tension (décret 88-1056 et NF C 18-510)
| Domaine | Alternatif | Continu lisse |
|---|---|---|
| TBT | U ≤ 50 V | U ≤ 120 V |
| BTA | 50 < U ≤ 500 V | 120 < U ≤ 750 V |
| BTB | 500 < U ≤ 1000 V | 750 < U ≤ 1500 V |
| HTA | 1 kV < U ≤ 50 kV | 1,5 kV < U ≤ 75 kV |
| HTB | U > 50 kV | U > 75 kV |
Correspondance avec le cours 07 : transport en **HTB** (400, 225, 150, 90, 63 kV) ; distribution en **HTA** (20 kV en général) ; **BT 400/230 V**.

## NF C 15-100 : 2024 — logement (partie 10), points vérifiés
Légende : ✅ sources concordantes ; ⚠️ divergentes ou source unique.
- Éclairage : 8 points max par circuit, 1,5 mm² / 16 A ; au moins 2 circuits d'éclairage (sauf studio). ✅
- Prises : 8 socles max en 1,5 mm² / 16 A, 12 socles max en 2,5 mm² / 20 A. ✅
- Au moins 3 circuits spécialisés + cuisson. ✅
- Cuisine : au moins 6 socles dont 4 au-dessus du plan de travail (3 si cuisine ≤ 4 m²). ✅
- DDR 30 mA : au moins 2, dont au moins 1 de type A, 8 circuits max par DDR. ✅ Le nombre minimal selon la surface (2/3/4) vient de l'édition 2015. ⚠️
- Parafoudre : règles du logement globalement inchangées. Il dépend du mode d'alimentation, de la densité de foudroiement (Ng, tableau 44B), d'une ligne aérienne ou de conditions AQ2. Il est obligatoire sur le réseau de communication si un parafoudre est installé sur l'alimentation. ⚠️
- Voir les valeurs détaillées dans `dimensionnement.md` et `mise-en-service-appareillage.md`.

## Fiabilité des sources Internet (constat de recherche, décembre 2026)
- Beaucoup de sites (blogs, comparateurs, revendeurs) recopient des valeurs anciennes ou fausses. Erreurs fréquentes : isolement « 1 MΩ » pour le 230/400 V, ou nombre de DDR présenté comme obligatoire selon la surface. Un autre exemple : « IE3 obligatoire depuis 2023 », alors qu'il l'est depuis le 1/07/2021.
- Priorité : texte de la norme (AFNOR), sites officiels (Commission européenne, Légifrance, CRE, RTE, EDF), guides de fabricants (Schneider, Legrand, Hager, ABB), puis organismes (CAPEB, Promotelec, Consuel). Les forums et blogs ne servent qu'à repérer une piste.
- Toujours indiquer à l'utilisateur quand une valeur n'est pas vérifiée dans le texte normatif.
