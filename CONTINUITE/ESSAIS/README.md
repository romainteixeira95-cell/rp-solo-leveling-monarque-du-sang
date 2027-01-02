# Laboratoire hors récit · 2 janvier 2027

**Aucun fait de ce répertoire ne doit être repris en jeu.** Les tests sont des simulations déterministes par règles et répliques préparées. Ils ne mesurent ni la qualité littéraire ni la fiabilité d’un modèle en conversation libre.

## 500 dialogues à deux tours

[Échanges détaillés](dialogues.csv) · [Programme](jouer.py)

Cinq demandes × cinq formulations × cinq circonstances × quatre relances. Chaque combinaison repart de zéro. Les seuils de disposition sont des hypothèses du test. Le retrait est proposé dans un quart des cas. Une affirmation sans preuve laisse la position inchangée. Aucun taux cible de réussite en jeu ne se déduit de ces chiffres.

262 refus, 104 conditions, 9 accords et 125 retraits. Premier passage trop permissif sur le devis, l’essai commercial et les matériaux. Après correction, les 39 accords initiaux passent à 9, tous sur la demande fictive de mesures supplémentaires. Aucun ne valide la demande réelle du 320. Les conditions manquantes empêchent une signature, même si la disposition est favorable.

## 500 vérifications supplémentaires

[Situations et extraits repères](situations.txt) · [Détail](resultats.csv) · [Programme](verifier.py)

25 faits annotés manuellement × quatre dossiers (direct, version périmée, pièce absente, conflit) × cinq interventions (affirmation, option écartée, ellipse, rectification, reprise). Les contradictions et messages sont synthétiques. Le programme contrôle la présence du repère dans la source, puis traite les statuts fournis. Il ne comprend pas lui-même le texte. Les 500 résultats attendus sont retrouvés, y compris les suspensions et la relecture inversée en double. Suivre mécaniquement le dernier élément donnerait 175 correspondances sur 500 dans cette grille volontairement piégée. Ce témoin rudimentaire ne représente pas une autre méthode de MJ.

Pour reproduire, utiliser la révision Git de cette migration avec Python 3. Depuis ce dossier, lancer `python3 jouer.py` puis `python3 verifier.py`. Chaque programme compare sa sortie au CSV archivé. L’option `--csv` écrit sur la sortie standard. Une évolution du récit peut déplacer les repères et nécessite alors une nouvelle série séparée.

## Ateliers complémentaires hors récit

[Campagne 11, tests programmés](11/README.md) · [Atelier 12, échange improvisé et relecture qualitative](12/README.md)

[Campagne 13 · 1 000 simulations à deux instants et vérification documentaire](13/README.md)
