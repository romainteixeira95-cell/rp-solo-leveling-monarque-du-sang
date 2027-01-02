"""Rejeu local d'un laboratoire isolé. Python 3, aucune modification du RP."""
from pathlib import Path
import csv, io, sys, json, hashlib, collections
D=Path(__file__).resolve().parent
racine=D.parents[2]
types=['source','rumeur','menu non choisi','mandat insuffisant','hors destinataire','archive',
       'rectification HRP','doublon','preuve opposée','autre campagne']
def construire(x,y):
    # t est une unité de l’exercice. À t=5 on prend la décision, à t=10 on relit.
    trace=[(x,'source','a',1)]
    if y==0:trace.append((x+1,'source','b',1))
    elif y in (1,2,3,4,5,9):
        trace=[(x,types[y],'a',1),(x+1,'rumeur','b',1)]
    elif y==6:trace.append((x+1,'rectification HRP','b',0))
    elif y==7:trace.append(trace[0])
    elif y==8:trace.append((x,'preuve opposée','b',0))
    return trace

def filtre(trace,t):
    sources={}
    for date,mode,ident,valeur in trace:
        if date<=t and mode in ('source','rectification HRP','preuve opposée'):
            sources[ident]=(date,valeur)
    if not sources:return 'attente'
    dernier=max(l[0] for l in sources.values())
    branche={v for d,v in sources.values() if d==dernier}
    if len(branche)>1:return 'pause'
    return 'établi' if branche.pop() else 'retiré'

def essai(scene,x,y):
    domaine,p,cle,texte,condition,oui,non=scene
    trace=construire(x,y)
    # Décision initiale, sauvegarde puis relecture en ordre inverse avec doublons
    avant=filtre(trace,5)
    recharge=json.loads(json.dumps(trace))
    apres=filtre(recharge[::-1]+recharge,10)
    decision=avant+'/'+apres
    reponse={'établi':oui,'attente':non,'retiré':'Correction HRP. '+non,'pause':'Deux pièces incompatibles. Suspendre cette conséquence.'}
    suite=reponse[apres]
    if avant=='attente' and apres=='établi':
        suite='Preuve tardive. Réexaminer la suite sans réécrire t5.'
    elif avant==apres:
        suite='État inchangé. Aucun second effet.'
    return [domaine,condition,types[y],x,texte,reponse[avant],suite,decision]

def lancer():
    motifs=[l.split('|') for l in (D/'situations.txt').read_text().splitlines()]
    ref=[l.split('|') for l in (D/'attendus.txt').read_text().splitlines()]
    assert len(motifs)==len(ref)==10
    preuves={}
    for _,p,cle,*_ in motifs:
        contenu=(racine/p).read_bytes()
        assert cle.casefold() in contenu.decode().casefold(),p
        preuves[p]=hashlib.sha256(contenu).hexdigest()
    sortie=io.StringIO()
    w=csv.writer(sortie,lineterminator='\n')
    w.writerow(['id','domaine','condition','variante','arrivée','situation','à t5','à t10','obtenu','attendu','conforme'])
    bilan=collections.Counter()
    ecarts=['# Journal de contrôle','', 'Les deux colonnes conservent le résultat observé de chaque version pour les cas modifiés. Les autres cas restent consultables dans le CSV complet.', '', '| Variante | Ancien rendu à t10 | Rendu corrigé à t10 | Cas concernés |','|---|---|---|---|']
    changements=collections.Counter()
    for i,scene in enumerate(motifs):
        for x in range(1,11):
            for y in range(10):
                out=essai(scene,x,y)
                attendu=ref[y][0 if x<=4 else 1 if x==5 else 2 if x<10 else 3]
                bon=out[-1]==attendu
                w.writerow([f'{i+1:02}-{x:02}-{y}',*out,attendu,int(bon)])
                bilan[out[-1]]+=1
                avant,apres=out[-1].split('/')
                if avant==apres:changements['identique']+=1
                elif avant=='attente' and apres=='établi':changements['tardif']+=1
                if not bon:print('Écart',i+1,x,y,out[-1],attendu)
    ecarts.append('| État stable | Répétition du texte de la décision, avec risque de double exécution | État inchangé, aucun second effet | '+str(changements['identique'])+' |')
    ecarts.append('| Preuve tardive | Réponse affirmative même si le moment utile est passé | Réexaminer la suite sans modifier t5 | '+str(changements['tardif'])+' |')
    ecarts.extend(['','Problèmes de formulation relevés en relecture. Le statut calculé reste identique. Ce ne sont pas des erreurs observées en partie.',''])
    fichiers={'corrections.md':'\n'.join(ecarts),'resultats.csv':sortie.getvalue(),'sources.json':json.dumps(preuves,indent=2,ensure_ascii=False)+'\n'}
    for p,s in fichiers.items():
        if '--export' in sys.argv:(D/p).write_text(s,encoding='utf8')
        else:assert (D/p).read_text(encoding='utf8')==s,p
    print(bilan)
if __name__=='__main__':lancer()
