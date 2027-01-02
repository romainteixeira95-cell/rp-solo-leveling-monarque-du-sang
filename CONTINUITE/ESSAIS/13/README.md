# Campagne 13 · Vlad · 2 janvier 2027

**Hors récit.** [État source figé](https://github.com/romainteixeira95-cell/rp-solo-leveling-monarque-du-sang/tree/8c925b3929450d48b46364429ddb253c4d8e0aae) · [Méthode](https://github.com/romainteixeira95-cell/referentiels-rp/blob/0bcfd055686eb7061c137b76a0542ab6b71ca930/OUTILS_PRATIQUES/47_MEMOIRE_ET_PRIORITES.md) · [Résultats complets](resultats.csv) · [Premières formulations modifiées](avant.csv) · [Corrections](corrections.md)

## 1 000 simulations programmées

Dix [situations](situations.txt) croisées avec dix instants de réception et dix variantes de preuve. Le dernier chiffre de l’identifiant désigne la variante. À t5, prendre une décision. À t10, recharger les traces en ordre inverse et en double. Les instants sont fictifs. Une pièce tardive peut éclairer la suite sans modifier ce qui était connu à t5.

| Variante | Traitement |
|---|---|
| 0 | Preuve directe puis confirmation |
| 1 à 5 | Rumeur, option non choisie, mandat insuffisant, mauvais destinataire, archive |
| 6 | Rectification HRP une unité après la pièce initiale |
| 7 | Même événement relu deux fois |
| 8 | Deux pièces de même date incompatibles |
| 9 | Pièce d’une autre campagne |

Les 1 000 séquences de statuts correspondent aux [attendus](attendus.txt). À t10, 210 conditions établies, 600 en attente, 100 conflits à suspendre et 90 retraits. Ces nombres dépendent du protocole et ne mesurent pas la chance de réussite du personnage.

La vérification rédactionnelle a relevé 790 reformulations répétitives et 110 cas où une confirmation tardive pouvait donner l’impression d’un effet rétroactif. Les deux pièces CSV se rejoignent sur la colonne id. Les formulations du premier passage sont conservées pour les lignes modifiées. La tactique du combat hypothétique a aussi été reformulée pour respecter le moment où le renseignement devient exploitable.

Pour reproduire, utiliser la révision Git de publication et lancer `python3 rejouer.py` dans ce dossier. Le [programme](rejouer.py) vérifie les [empreintes des pièces sources](sources.json), les repères textuels et le CSV régénéré. Le tableau attendu contient quatre colonnes pour les arrivées 1–4, 5, 6–9 et 10. Les repères ne valident pas automatiquement l’interprétation du texte. La simulation manipule des statuts déclarés et des formulations écrites à l’avance. Elle ne représente pas 1 000 conversations improvisées.

## Contrôle documentaire de reprise

| Domaine | Vérification et limite |
|---|---|
| Règles | Référence commune du 2 janvier et consignes locales chargées. Aucun remplacement du profil. |
| Méthode E | Lecture vérifiée. Le premier brouillon réel après cette mise à jour reste à observer. |
| Sauvegarde | [Chapitre 325](../../../CHAPITRES/321-325.md), J16, 12 h 03. Des sélections plus récentes apparaissent dans le fil. Le présent contrôle ne certifie pas leur exécution. |
| Présences | Au 325, repas de Vlad et Choi. Aucune présence automatique de l’équipe de la forge. |
| Pouvoirs | [Reprise](../../../REPRISE.md), influence passive distincte de l’hypnose volontaire. |
| Relations | Une recommandation de Choi ne vaut pas une commande du joueur. Conserver le ton déjà établi. |
| Engagements | [Tableau](../../README.md), 13 h 30 pour la réunion. Essai personnel de Go incertain. |
| Corrections | [Registre](../../ERREURS.md), délai de trois jours non acquis. Réserve documentaire sur 301–302 maintenue. |
| Choix | « 1-2- » du 324 déjà consommé. Les extraits « 1-2-3 » et « 4-5 » imposent de retrouver les passages intermédiaires dans le fil avant de poursuivre. |
| Compteurs | Au dernier dépôt, 5/5, 5/5, 5/10 et 25/50. Recalculer depuis les éventuelles scènes jouées après le 325. |

**Conclusion partielle.** Les preuves portent sur la sauvegarde indiquée. Aucune avancée, remise à zéro, réponse ou sélection n’est produite par ce contrôle.
