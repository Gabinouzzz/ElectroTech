# Schémas électriques

Les règles de base sont dans `cours/03-schemas-symboles-reperage.md` (vocabulaire et méthode du cours ; symboles selon NF EN 60617) et `cours/04-see-electrical-expert.md`.

## Checklist de correction d'un schéma de commande / puissance
1. Sectionneur ou interrupteur-sectionneur en tête (Q0), consignable.
2. Protection contre les courts-circuits et les surcharges de chaque départ (fusibles + relais thermique, ou disjoncteur moteur) ; calibre / réglage cohérent avec In de la plaque.
3. Circuit de commande protégé ; transformateur de commande si exigé (EN 60204-1).
4. Contact du relais thermique (95-96) en série dans la commande.
5. AU = coup de poing à accrochage NF, en série, en amont ; bouton d'arrêt NF en série **avant** les boutons marche (priorité à l'arrêt).
6. Auto-maintien (13-14 en parallèle sur le BP marche).
7. Inversion du sens de marche : 2 phases inversées, verrouillages mécanique **et** électrique (NF de l'autre contacteur).
8. Repérage cohérent (lettres repères, bornes, A1-A2, références croisées).
9. PE raccordé à toutes les masses (moteur, armoire, porte).
10. Couleurs des conducteurs et des voyants / BP conformes.
