# Campagne 11 · Vlad · 2 janvier 2027

**Laboratoire hors récit.** Aucun dialogue, accord, horaire, secret ou changement de statut issu de ces essais ne doit être repris dans le jeu.

[Référentiel testé](https://github.com/romainteixeira95-cell/referentiels-rp/blob/11e945e2b130e48593002826d3d15af3d0f8f30e/OUTILS_PRATIQUES/43_IMMERSION_ET_ARBITRAGE.md) · [Sources figées](https://github.com/romainteixeira95-cell/rp-solo-leveling-monarque-du-sang/tree/8eec1bd49b31d068b15637d079561997e86c8acf) · [500 résultats](simulations.csv) · [Situations](situations.txt)

Base documentaire au chapitre 320. Les interventions plus récentes du chat sur le président de l’Association et les autres instruments ne sont ni annulées ni tranchées ici. Aucun test ne sélectionne une option de la partie.

## Résultats

Chaque axe comporte cinq états, cinq variations de contexte et deux versions A/B. Les 250 paires sont indépendantes les unes des autres. Une seule dimension change dans chaque paire. Les axes 1, 2 et 7 éprouvent l’indépendance à la formulation. Pour les autres, un facteur causal change sans nécessairement franchir le seuil pertinent.

| Axe | Simulations conformes | Paires stables | Paires modifiées | Écarts si défaut injecté |
|---|---:|---:|---:|---:|
| Psychologie | 50/50 | 25 | 0 | 40 |
| Relations | 50/50 | 25 | 0 | 30 |
| Autonomie | 50/50 | 20 | 5 | 5 |
| Stratégie | 50/50 | 15 | 10 | 20 |
| Conséquences | 50/50 | 15 | 10 | 10 |
| Dialogues | 50/50 | 15 | 10 | 20 |
| Impartialité | 50/50 | 25 | 0 | 30 |
| Temps | 50/50 | 10 | 15 | 15 |
| Rythme | 50/50 | 15 | 10 | 10 |
| Correction | 50/50 | 15 | 10 | 10 |

Les 500 sorties correspondent au tableau attendu. 180 paires stables, 70 modifiées. Les dix défauts introduits isolément dans des copies ont tous été détectés. Un changement de branche peut être une indiscrétion, une information reçue ou une échéance manquée. Il ne mesure pas une victoire.

## Lecture de trois cas

- **02-1-1** — La gardienne est troublée. Sans mandat, elle ferme l’accès malgré l’insistance. La réaction surnaturelle et la décision professionnelle restent distinctes.
- **04-2-1** — Un message envoyé à +2 min arrive à +4 ou +9. L’ordre part à +8. Dans le second cas, la réserve tient le pont.
- **08-3-1** — Pour 120 et 15 minutes de travail, deux artisans terminent en 120 minutes. Un seul en exige 135. Le délai fictif de 130 minutes change le verdict.

## Reproduction et limites

Dans la révision de publication, exécuter `python3 rejouer.py` puis `python3 defauts.py` depuis ce dossier. Le premier vérifie les repères textuels des sources et régénère le CSV en mémoire. Le second modifie dix copies temporaires, une faute à la fois, et contrôle que chaque écart touche l’axe prévu. [Défauts et résultats](defauts.txt).

[Paramètres](parametres.txt) dans l’ordre suivant. Durée de la tâche principale, cinq états de l’axe 7 avec deux conditions binaires, libellé, puis instant de l’ordre, marge de livraison et deux durées de pause. Les deux conditions sont le prix complet connu et l’accord sur les travaux. Les [attendus](attendus.txt) donnent pour chaque axe cinq couples A/B. Le chiffre 1 désigne la première réplique du cas et 0 la seconde.

Ces simulations déterministes utilisent dix situations de base et des répliques préparées. Les règles sont transcrites manuellement et le programme ne lit pas le sens des phrases. Les seuils fictifs, les motifs des personnages et les conditions proviennent du scénario. Le contrôle porte sur les décisions codées. Il ne teste ni l’écriture improvisée, ni la récupération spontanée de faits anciens par un modèle, ni une campagne continue de 500 tours. Les résultats identiques sur certains axes découlent du protocole commun.
