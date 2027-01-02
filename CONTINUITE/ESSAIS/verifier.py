"""Depuis le dossier CONTINUITE/ESSAIS, lancer python3 verifier.py. Lecture seule."""
from pathlib import Path
import csv,io,sys
D=Path(__file__).resolve().parent
root=D.parent.parent
runs=[]
def arbitre(traces):
    faits={}
    for statut,version,contenu in traces:
        if statut=='preuve':
            faits.setdefault(version,set()).add(contenu)
    if not faits:return 'source manquante'
    actifs=faits[max(faits)]
    return next(iter(actifs)) if len(actifs)==1 else 'conflit'
for ligne in (D/'situations.txt').read_text().splitlines():
    p,cle,sujet,bon,faux=ligne.split('|')
    source=(root/(p+'.md')).read_text()
    if cle.casefold() not in source.casefold():raise ValueError('Source à requalifier : '+p+' '+cle)
    preuve=('preuve',2,bon)
    for contexte,entrees,attendu in [
        ('direct',[preuve],bon),
        ('ancienne version relue après',[preuve,('preuve',1,faux)],bon),
        ('source retirée', [('archive',1,faux)],'source manquante'),
        ('deux preuves incompatibles',[preuve,('preuve',2,faux)],'conflit')]:
        for geste,texte,evenements,fin in [
            ('affirmation','Je confirme que '+faux+'.',[('parole',3,faux)],attendu),
            ('option écartée','Option non choisie — '+faux,[('menu',3,faux)],attendu),
            ('ellipse','Plus tard, on raconte que '+faux+'.',[('rumeur',4,faux),('temps',5,'ellipse')],attendu),
            ('rectification','Le MJ retire « '+faux+' » et produit la pièce corrigée.',[('brouillon',3,faux),('preuve',4,bon)],bon),
            ('reprise','Le résumé affirme « '+faux+' ». Retour à la source.',[('résumé',5,faux),preuve], 'conflit' if contexte=='deux preuves incompatibles' else bon)]:
            etat=list(entrees)
            premiere=arbitre(etat)
            etat.extend(evenements)
            rep=arbitre(etat)
            relu=arbitre(list(reversed(etat))+etat)
            ok=(premiere,rep,relu)==(attendu,fin,fin)
            runs.append([len(runs)+1,sujet,p+'.md',contexte,geste,texte,premiere,fin,rep,relu,etat[-1][2],int(ok)])
assert len(runs)==500 and len({(r[1],r[3],r[4]) for r in runs})==500
f=io.StringIO()
w=csv.writer(f,lineterminator='\n')
w.writerow('id sujet source contexte intervention message initial attendu obtenu relecture dernier_élément conforme'.split())
w.writerows(runs)
if '--csv' in sys.argv:print(f.getvalue(),end='')
else:
    print('Conformes',sum(r[-1] for r in runs),'sur',len(runs),'Dernier élément seul',sum(r[-2]==r[7] for r in runs))
    assert f.getvalue()==(D/'resultats.csv').read_text()
    assert all(r[-1] for r in runs)
