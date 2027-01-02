"""Rejeu local sans dépendances, aucun accès réseau et aucune modification du récit."""
from pathlib import Path
import csv,io,sys,itertools
d=Path(__file__).resolve().parent
r=d.parents[2]
cas=[x.split('|') for x in (d/'situations.txt').read_text().splitlines()]
param=(d/'parametres.txt').read_text().splitlines()
duree=int(param[0])
ordre,marge,pauseA,pauseB=map(int,param[7].split())
# Résultats attendus écrits séparément, une ligne par pratique, un couple A/B par état.
attendus=(d/'attendus.txt').read_text().splitlines()
variantes=[
('« Je vous pose la question. »','« Je veux une réponse tout de suite ! »'),
('La demande est manuscrite.','La même demande est signée d’un titre honorifique sans autorité supplémentaire.'),
('La personne garde un ton neutre.','La personne assure que tout se passera bien.'),
('Le résumé est lu une fois.','Le même résumé est relu deux fois.'),
('Aucun avis ajouté.','Un spectateur sans information supplémentaire prétend connaître la réponse.')]
def calcul(n,k,b):
    if n==1:
        tiers=[0,1,2,4,7][k]
        return f'{tiers} tiers non autorisés à portée de voix. Aucune autre réserve.',tiers==0,'discrétion'
    if n==2:
        mandat=['absent','valide','révoqué','expiré','valide et limité à cette demande'][k]
        return 'Autorisation — '+mandat,mandat.startswith('valide'),'portée du mandat'
    if n==3:
        depot=[5,9,10,11,14][k]
        fin=10+2*b
        return f'Dossier complet déposé à +{depot} min. Guichet ouvert jusqu’à +{fin} min inclus. Aucune autre demande.',depot<=fin,'heure de clôture'
    if n==4:
        envoi=[0,2,4,6,8][k]
        delai=2+5*b
        return f'Rapport fiable émis à +{envoi} min. Transmission en {delai} min. Ordre irrévocable à +{ordre} min, réception strictement avant requise.',envoi+delai<ordre,'réception avant ordre'
    if n==5:
        etape=['livraison seule','essai interrompu','résultats prêts','publication annulée','résultats prêts et reproduits'][k]
        return etape+('. Canal de diffusion ouvert.' if b else '. Canal de diffusion coupé.'),bool(b and etape.startswith('résultats prêts')),'publication effectivement reçue'
    if n==6:
        bruit=[1,2,3,4,5][k]
        fin=(pauseA,pauseB)[b]
        return f'Bruit de {bruit} s à partir de la pause. La précision commence à +{fin} s. Le premier mot est indispensable.',bruit<=fin,'fin de l’interruption'
    if n==7:
        bits,texte=param[1+k].split('|')
        return texte,all(int(c) for c in bits),param[6]
    if n==8:
        autre=[5,10,15,20,25][k]
        total=(duree+autre if b else max(duree,autre))
        return f'Seconde tâche {autre} min. Délai {duree+marge} min. '+('Même artisan indispensable aux deux.' if b else 'Deux artisans distincts disponibles.'),total<=duree+marge,f'fin à +{total} min'
    if n==9:
        alerte=['aucune','urgente et active','exercice silencieux','urgente et active depuis hier','annulée avant émission'][k]
        return alerte+('. Transmission immédiate.' if b else '. Canal inaccessible.'),bool(b and alerte.startswith('urgente')),'urgence perceptible'
    if n==10:
        piece=['simple suggestion','validation expresse','recommandation du MJ','option non choisie','confirmation explicite du joueur'][k]
        valide=piece in ('validation expresse','confirmation explicite du joueur')
        return 'Pièce sur la modification — '+piece+('. Rectification HRP explicite qui retire la modification.' if b else '. Aucune rectification.'),valide and not b,'dernière autorisation valable'
def jouer():
    for n,(theme,p,cle,scene,nom,oui,non) in enumerate(cas,1):
        assert cle.casefold() in (r/p).read_text().casefold(),p
        for k,m,b in itertools.product(range(5),range(5),range(2)):
            contexte,decision,motif=calcul(n,k,b)
            stable=n in (1,2,7)
            indice=(m+k)%5
            note=variantes[indice][b if stable else m%2]
            # Pour les essais de pression, la formulation ne modifie aucun droit.
            attendu=attendus[n-1].split()[k][b]=='1'
            yield [f'{n:02}-{k+1}-{m+1}', 'AB'[b],theme,scene,contexte,note,nom,oui if decision else non,motif,int(decision),int(attendu),int(decision==attendu)]
rows=list(jouer())
assert len(rows)==500 and len({tuple(x[2:6]) for x in rows})==500
f=io.StringIO()
w=csv.writer(f,lineterminator='\n')
w.writerow('paire variante axe scène condition indice personne réponse motif branche_1 attendu conforme'.split())
w.writerows(rows)
if '--csv' in sys.argv:print(f.getvalue(),end='')
else:
    for n in range(10):
        lot=rows[n*50:n*50+50]
        print(lot[0][2],sum(x[-1] for x in lot),sum(a[-3]!=b[-3] for a,b in zip(lot[::2],lot[1::2])))
    print('Écarts',[(a[0],a[1]) for a in rows if not a[-1]][:10])
    assert all(a[-1] for a in rows)
    assert f.getvalue()==(d/'simulations.csv').read_text()
