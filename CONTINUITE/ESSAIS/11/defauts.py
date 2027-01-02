"""Injecter dix défauts isolés dans une copie temporaire du simulateur, jamais dans la partie."""
import sys,subprocess,csv,tempfile
from pathlib import Path
d=Path(__file__).resolve().parent
src=(d/'rejouer.py').read_text()
mutations=[
('tiers==0','True','ignorer la présence de tiers'),
("mandat.startswith('valide')",'True','confondre sympathie et autorisation'),
('depot<=fin','depot<fin','exclure le dernier instant recevable'),
('envoi+delai<ordre','envoi<ordre','oublier le délai de transmission'),
("bool(b and etape.startswith('résultats prêts'))","etape.startswith('résultats prêts')",'oublier la diffusion'),
('bruit<=fin','True','entendre la partie couverte'),
('all(int(c) for c in bits)','True','accorder la demande sans prérequis'),
('(duree+autre if b else max(duree,autre))','max(duree,autre)','doubler un artisan'),
("bool(b and alerte.startswith('urgente'))","alerte.startswith('urgente')",'interrompre sans canal'),
('valide and not b','valide','oublier le retrait explicite')]
with tempfile.TemporaryDirectory() as dossier:
 for i,(ancien,nouveau,nom) in enumerate(mutations,1):
    assert src.count(ancien)==1
    p=Path(dossier)/'copie.py'
    p.write_text(src.replace('Path(__file__).resolve().parent','Path('+repr(str(d))+')').replace(ancien,nouveau))
    out=subprocess.check_output([sys.executable,str(p),'--csv'],encoding='utf8')
    ecarts=[a for a in csv.DictReader(out.splitlines()) if a['conforme']=='0']
    assert ecarts and all(int(a['paire'][:2])==i for a in ecarts)
    print(i,nom,len(ecarts))
