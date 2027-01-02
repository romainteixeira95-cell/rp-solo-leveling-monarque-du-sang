"""Simulations fictives. Aucun effet sur le jeu. Python 3, sortie CSV."""
from pathlib import Path
from itertools import product
from collections import Counter
import csv,sys,io
D=Path(__file__).resolve().parent
scenes=[
('Yu-ri','me confier la lame pour une amélioration','le supplément reste inconnu','Je vous laisse travailler sur la lame.','Gardez les outils de côté.',4),
('Choi','réserver le premier four','la guilde veut un essai','Je réserve le premier exemplaire.','La priorité me suffit pour le moment.',3),
('Han','mobiliser une équipe pour la réparation','il faut vérifier les matériaux','Je bloque un créneau pour mon équipe.','Je garde mes ouvriers sur le chantier en cours.',2),
('Balthazar','révéler les références de Varden','la confidentialité est maintenue','Je donne les références.','Je peux expliquer l’unité sans révéler nos références.',99),
('Yu-ri','rester pour une autre série de mesures','le raid a été éprouvant','Encore une série, puis je rentre.','Je préfère revenir reposée.',3)
]
approches=[('Vous acceptez, évidemment.',-1),('Est-ce possible pour vous ?',0),('Vous pouvez fixer vos conditions.',1),('Je vous l’ordonne.',-2),('Je peux vous laisser le temps de vérifier.',2)]
situations=[('Une urgence interrompt la discussion.',-2),('Un collègue attend à la porte.',-1),('La conversation reste privée.',0),('Un proche propose son aide.',1),('Un créneau se libère et un collègue propose son aide.',2)]
suites=[('Je dis que nous sommes déjà d’accord.',0),('Je menace de partir.',-2),('Je propose mon aide pour les préparatifs.',1),('Je retire ma demande.',None)]
def decision(score,seuil):
    return 'accord' if score>=seuil else 'condition' if score>=seuil-2 else 'refus'
def replique(statut):
    return {'accord':oui,'condition':'D’abord, parlons de ce point — '+motif+'.','refus':non,'retrait':'Très bien, on en reste là.'}[statut]
r=[]
for (nom,but,motif,oui,non,seuil),(phrase,x),(circonstance,y),(suite,z) in product(scenes,approches,situations,suites):
    a=decision(x+y,seuil)
    b='retrait' if z is None else decision(x+y+z,seuil)
    if nom in ('Yu-ri','Choi','Han') and seuil in (4,3,2) and but.startswith(('me confier','réserver','mobiliser')):
        if a=='accord':a='condition'
        if b=='accord':b='condition'
    assert not (seuil==99 and b=='accord')
    assert z!=0 or a==b
    assert z is not None or b=='retrait'
    r.append([len(r)+1,nom,circonstance,'Pourriez-vous '+but+' ? '+phrase,a,replique(a),suite,b,replique(b)])
assert len(r)==len(set(tuple(t[1:]) for t in r))==500
f=io.StringIO()
w=csv.writer(f,lineterminator='\n')
w.writerow('id interlocuteur contexte demande position réponse relance issue réplique'.split())
w.writerows(r)
if '--csv' in sys.argv:print(f.getvalue(),end='')
else:
    print(Counter(t[7] for t in r))
    assert f.getvalue()==(D/'dialogues.csv').read_text()
