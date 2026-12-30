# 32 skins originaux de Fox Craft 360, dessines ici de zero (64x64, avec formes en relief).
import os,sys,random,zlib
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from pck import *
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))+(255,)
PIECES={'tete':(0,0,8,8,8),'corps':(16,16,8,12,4),'brasD':(40,16,4,12,4),'brasG':(32,48,4,12,4),'jambeD':(0,16,4,12,4),'jambeG':(16,48,4,12,4),
 'cheveux':(32,0,8,8,8),'veste':(16,32,8,12,4),'mancheD':(40,32,4,12,4),'mancheG':(48,48,4,12,4),'basD':(0,32,4,12,4),'basG':(0,48,4,12,4)}
class Skin:
    def __init__(s,nom): s.a=np.zeros((64,64,4),'uint8'); s.r=np.random.RandomState(zlib.crc32(nom.encode())); s.boites=[]
    def face(s,p,f):
        u,v,w,h,d=PIECES[p]; return {'haut':(u+d,v,w,d),'bas':(u+d+w,v,w,d),'droite':(u,v+d,d,h),'devant':(u+d,v+d,w,h),'gauche':(u+d+w,v+d,d,h),'dos':(u+2*d+w,v+d,w,h)}[f]
    def grain(s,c,n=1,k=9,bas=0):
        b=np.array(c[:3],float)+s.r.randint(-k,k+1,n)[...,None]*1.0; return np.clip(b,0,255)
    def rect(s,p,f,x,y,w,h,c,k=7):
        for ff in ([f] if isinstance(f,str) else f):
            X,Y,W,Ht=s.face(p,ff)
            for j in range(max(0,y),min(Ht,y+h)):
                for i in range(max(0,x),min(W,x+w)):
                    o=1-.022*j if ff not in('haut','bas') else 1.03 if ff=='haut' else .8
                    s.a[Y+j,X+i,:3]=np.clip(s.grain(H(c),1,k)[0]*o,0,255); s.a[Y+j,X+i,3]=255
    def tout(s,p,c,y=0,h=99,k=7):
        for f in('droite','devant','gauche','dos'): s.rect(p,f,0,y,99,h,c,k)
        if y==0: s.rect(p,'haut',0,0,99,99,c,k)
        if y+h>=PIECES[p][3]: s.rect(p,'bas',0,0,99,99,c,k)
    def paire(s,b,c,y=0,h=99,k=7):
        for q in('D','G'): s.tout(b+q,c,y,h,k)
    def art(s,p,f,t,pal,x=0,y=0):
        X,Y,_,_=s.face(p,f)
        for j,l in enumerate(t.split('/')):
            for i,c in enumerate(l):
                if c in pal: s.a[Y+y+j,X+x+i]=H(pal[c])
    def boite(s,m,x,y,z,w,h,d,uv,c,dev=None,k=8):
        """boite en relief ; uv : A..F = coins libres de l'image"""
        u,v={'A':(0,0),'B':(24,0),'C':(56,16),'C2':(56,24),'D':(56,32),'D2':(56,40),'E':(32,0),'F':(56,0)}[uv]
        W,Ht=2*(w+d),h+d
        for j in range(Ht):
            for i in range(W): s.a[v+j,u+i,:3]=np.clip(s.grain(H(c),1,k)[0]*(1.05 if j<d else 1-.02*j),0,255); s.a[v+j,u+i,3]=255
        if dev:
            for j,l in enumerate(dev.split('/')):
                for i,q in enumerate(l):
                    if q!='.': s.a[v+d+j,u+d+i]=H(PAL[q])
        s.boites.append(f'{m} {x} {y} {z} {w} {h} {d} {u} {v}')
    def encore(s,m,x,y,z):
        """la meme boite, ailleurs"""
        t=s.boites[-1].split(); s.boites.append(' '.join([m,str(x),str(y),str(z)]+t[4:]))
PAL={}
def base(n,peau,haut,pantalon,bottes,cheveux=None,manches=True,mains=None):
    s=Skin(n); s.tout('tete',peau); s.tout('corps',haut); s.paire('bras',haut if manches else peau); s.paire('bras',mains or peau,10 if manches else 0); 
    if not manches: s.paire('bras',haut,0,3)
    s.paire('jambe',pantalon); s.paire('jambe',bottes,9); 
    if cheveux:
        s.rect('tete','haut',0,0,8,8,cheveux)
        for f in('droite','gauche','dos'): s.rect('tete',f,0,0,8,3 if f!='dos' else 6,cheveux)
        s.rect('tete','devant',0,0,8,2,cheveux)
    return s
def yeux(s,y=4,c='2a2030',b='ffffff',e=1): # yeux simples, tournes vers le centre
    x=s.face('tete','devant'); 
    for i,q in((e,b),(e+1,c),(6-e,c),(7-e,b)): s.a[x[1]+y,x[0]+i]=H(q)
def renard(n,poil,clair,noir,haut,pantalon,bottes,yeux_='1c1420',queue=None,mains=None):
    s=base(n,poil,haut,pantalon,bottes,mains=mains or noir); s.rect('tete','bas',0,0,8,8,clair)
    s.art('tete','devant','......../......../......../......../.EE..EE./CEE..EEC/CCC..CCC/CCCCCCCC'.replace('EE..EE','E....E').replace('CEE..EEC','C......C'),{'E':yeux_,'C':clair})
    s.rect('tete','droite',5,5,3,3,clair); s.rect('tete','gauche',0,5,3,3,clair)
    PAL.update({'i':noir,'n':'1c1420'})
    s.boite('HEAD',-2,-3,-6,4,3,0 or 1,'A',clair,None) if 0 else None
    s.boite('HEAD',-1,-3,-6,2,2,2,'E',clair,'nn/..'); 
    s.boite('HEAD',-4,-11,-1,2,3,1,'B',poil,'i./ii/..'); s.encore('HEAD',2,-11,-1)
    s.boite('BODY',-1,8,2,2,2,2,'A',queue or poil); s.encore('BODY',-1,7,4); s.boite('BODY',-2,5,5,4,4,2 if 0 else 2,'D',queue or poil) if 0 else s.encore('BODY',-1,6,6)
    s.boite('BODY',-1,4,7,2,2,2,'F',clair)
    return s
def oreilles(s,poil,dedans,rond=False,uv='B',h=3):
    PAL['i']=dedans; s.boite('HEAD',-5 if rond else -4,-10 if rond else -8-h,-1,3 if rond else 2,3 if rond else h,1,uv,poil,'.../.i./...' if rond else '/'.join(['..']+['i.']*(h-1))); s.encore('HEAD',2,-10 if rond else -8-h,-1)
def museau(s,c,nez='1c1420',uv='E'): PAL['n']=nez; s.boite('HEAD',-1,-3,-6,2,2,2,uv,c,'nn/..')
S_=[]
def P(pack,fr,en,s,bras=None): S_.append((pack,fr,en,s))
# ---- 1. Famille Renard
s=renard('roux','e07028','fff1dc','3a2430','3c6e58','4a3b32','3a2a24'); s.rect('corps','devant',3,0,2,12,'fff1dc'); s.rect('corps',('devant','dos','droite','gauche'),0,9,9,1,'2a201c'); s.rect('corps','devant',3,9,2,1,'f2c23e'); P(1,'Rouky','Rusty',s)
s=renard('polaire','eef4fa','ffffff','9fb4c8','3a6ea8','2c4a70','e8eef4',yeux_='2f74c0'); s.tout('corps','dfe9f2',0,2); s.rect('corps',('devant','dos'),0,5,8,1,'9fd0ee'); s.rect('corps',('devant','dos'),0,7,8,1,'dfe9f2'); P(1,'Flocon','Snowflake',s)
s=renard('ninja','e07028','fff1dc','1c1a26','23212e','23212e','15131c'); s.rect('tete',('devant','droite','gauche','dos'),0,2,8,2,'c4303c'); s.rect('tete',('devant','droite','gauche'),0,6,8,2,'23212e'); s.rect('corps',('devant','dos','droite','gauche'),0,8,8,1,'c4303c'); s.paire('bras','c4303c',8,1); P(1,'Renard ninja','Ninja Fox',s)
s=renard('roi','e8822c','fff1dc','3a2430','7a2438','3b2540','d8a83a'); s.tout('corps','f6f0e4',0,2); s.rect('corps','devant',3,2,2,10,'d8a83a'); s.boite('HEAD',-1,-12,-4,2,3,1,'F','f2c23e'); s.boites[-1]=s.boites[-1]; s.encore('HEAD',-1,-12,3); s.tout('cheveux','f2c23e',0,1); P(1,'Roi Renard','Fox King',s)
s=renard('robot','a9b4c0','dfe6ec','4a5563','7d8996','5a6572','39424d',yeux_='38e0ff'); s.rect('corps','devant',2,3,4,4,'22303c'); s.art('corps','devant','c..c/.cc./.cc./c..c',{'c':'38e0ff'},2,3); s.rect('jambeD','devant',1,3,2,1,'38e0ff'); s.rect('jambeG','devant',1,3,2,1,'38e0ff'); P(1,'Renard-3000','Fox-3000',s)
s=renard('pirate','d8642a','fff1dc','3a2430','f0ead8','2f3f5c','2a201c'); s.rect('corps',('devant','dos','droite','gauche'),0,2,8,1,'c4303c'); s.rect('corps',('devant','dos','droite','gauche'),0,5,8,1,'c4303c'); s.rect('corps',('devant','dos','droite','gauche'),0,8,8,2,'2a201c'); s.rect('corps','devant',3,8,2,2,'f2c23e'); s.rect('tete',('devant','droite','gauche','dos'),0,0,8,2,'c4303c'); s.rect('tete','haut',0,0,8,8,'c4303c'); s.rect('tete','devant',5,3,2,2,'1c1420'); P(1,'Capitaine Goupil','Captain Reynard',s)
s=renard('fennec','ecc88e','fff6e4','c48f56','b8593a','d8b070','8a5a34'); s.boites=[b for b in s.boites if not b.endswith('24 0')]; PAL['i']='f0a888'; s.boite('HEAD',-5,-13,-1,3,5,1,'B','ecc88e','.../.i./.i./.i./...'); s.encore('HEAD',2,-13,-1); s.rect('corps','devant',0,0,8,3,'f4e2b8'); P(1,'Fennec du desert'.replace('desert','d\u00e9sert'),'Desert Fennec',s)
s=renard('nuit','4a3a78','c8b8f4','241c40','1c1a36','28244c','151328',yeux_='ffe27a',queue='4a3a78'); [s.rect(p,f,x,y,1,1,'ffe9a0') for p,f,x,y in(('corps','devant',1,2),('corps','devant',5,4),('corps','devant',3,8),('corps','dos',2,3),('corps','dos',6,7),('jambeD','devant',1,4),('jambeG','devant',2,7),('brasD','devant',1,5),('brasG','devant',2,3),('tete','haut',2,2),('tete','haut',5,5))]; P(1,'Renard de nuit','Night Fox',s)
# ---- 2. Betes de la foret
def bete(n,poil,clair,haut,pant,bot,**k): s=base(n,poil,haut,pant,bot,mains=poil); s.rect('tete','devant',2,5,4,3,clair); yeux(s,4,b=k.get('b','fff')*2 if 0 else 'ffffff'); return s
s=bete('ours','7a4e30','c49a6c','c4543a','5a4636','3a2a20'); oreilles(s,'7a4e30','c49a6c',True); museau(s,'c49a6c'); [s.rect('corps',('devant','dos','droite','gauche'),0,y,8,1,'8a2f28') for y in(1,4,7)]; [s.rect('corps',('devant','dos'),x,0,1,9,'8a2f28') for x in(1,6)]; s.rect('corps',('devant','dos'),0,9,8,3,'5a4636'); P(2,'Ours b\u00fbcheron','Lumberjack Bear',s)
s=bete('grenouille','5cae3c','c8e88c','f2c23e','f2c23e','c89a28'); s.rect('tete','devant',0,4,8,1,'5cae3c'); s.rect('tete','devant',1,6,6,1,'2c5a20'); PAL.update({'e':'1c1420'}); s.boite('HEAD',-4,-10,-4,3,3,1,'A','f4f8e8','.../.e./.e.'); s.encore('HEAD',1,-10,-4); s.rect('corps','devant',3,0,2,12,'d8a830'); P(2,'Grenouille sous la pluie','Rainy Frog',s)
s=bete('hibou','7c6248','e4d2ac','6a523c','b88a4c','e0a030'); s.rect('tete','devant',0,2,8,5,'e4d2ac'); s.art('tete','devant','OOO..OOO/OKO..OKO/OOO..OOO/...BB...',{'O':'f2a83a','K':'1c1420','B':'d87a28'},0,2); oreilles(s,'7c6248','4a3828',uv='B',h=2); [s.rect('corps','devant',x+(y%2),y,1,1,'e4d2ac') for y in range(2,11) for x in(1,3,5)]; s.paire('bras','5a4632',4,8); P(2,'Hibou sage','Wise Owl',s)
s=bete('cerf','a8703c','ecd0a0','4c6a3c','3c3428','2a2018'); museau(s,'ecd0a0'); s.boite('HEAD',-4,-14,0,1,6,1,'B','d8c4a0'); s.encore('HEAD',3,-14,0); s.boite('HEAD',-6,-13,0,2,1,1,'A','d8c4a0'); s.encore('HEAD',4,-13,0); s.encore('HEAD',-6,-10,0); s.encore('HEAD',4,-10,0); s.rect('corps','devant',2,0,4,4,'ecd0a0'); P(2,'Cerf des bois','Woodland Stag',s)
s=bete('raton','8a8f98','dfe3e8','3a4252','2c3340','1c2028'); s.rect('tete','devant',0,3,8,2,'2a2c34'); yeux(s,4,c='ffffff',b='2a2c34'); oreilles(s,'8a8f98','2a2c34'); museau(s,'dfe3e8'); s.boite('BODY',-1,8,2,2,2,2,'A','8a8f98'); s.encore('BODY',-1,6,6); s.boite('BODY',-1,7,4,2,2,2,'F','2a2c34'); s.encore('BODY',-1,5,8); s.rect('corps','devant',5,1,2,2,'f2c23e'); P(2,'Raton voleur','Rascal Raccoon',s)
s=bete('lapin','f2e9e2','ffffff','7ab0d8','5a7ea8','f2e9e2'); PAL['i']='f0a8b4'; s.boite('HEAD',-3,-14,0,2,6,1,'B','f2e9e2','../i./i./i./i./..'); s.encore('HEAD',1,-14,0); s.art('tete','devant','...PP.../..W..W..',{'P':'e8788c','W':'ffffff'},0,5); s.boite('BODY',-1,8,2,2,2,2,'A','ffffff'); s.rect('corps','devant',0,3,8,1,'ffffff'); s.rect('corps','devant',0,6,8,1,'ffffff'); P(2,'Lapin des neiges','Snow Bunny',s)
s=bete('panda','b8482c','fff0dc','2a4a4a','2a201c','1c1614'); s.rect('tete','devant',0,2,3,1,'fff0dc'); s.rect('tete','devant',5,2,3,1,'fff0dc'); s.rect('tete','devant',0,5,2,2,'fff0dc'); s.rect('tete','devant',6,5,2,2,'fff0dc'); oreilles(s,'b8482c','fff0dc'); museau(s,'fff0dc'); s.boite('BODY',-1,8,2,2,2,2,'A','b8482c'); s.encore('BODY',-1,6,6); s.boite('BODY',-1,7,4,2,2,2,'F','f0b070'); s.encore('BODY',-1,5,8); P(2,'Panda roux','Red Panda',s)
s=bete('herisson','d8b48a','f2dcbc','6a8c4a','4a4034','3a2e24'); PAL['i']='5a4636'; s.rect('tete',('haut','dos'),0,0,8,8,'5a4636',26); s.rect('tete',('droite','gauche'),0,0,8,4,'5a4636',26); s.rect('tete','devant',0,0,8,2,'5a4636',26); museau(s,'d8b48a'); s.boite('HEAD',-3,-10,-2,1,2,1,'A','3e3026'); [s.encore('HEAD',*q) for q in((0,-10,-1),(2,-10,-2),(-2,-10,2),(1,-10,2),(-1,-7,4),(2,-5,4),(-3,-4,4))]; s.rect('corps','dos',0,0,8,12,'5a4636',26); P(2,'H\u00e9risson','Hedgehog',s)
# ---- 3. Aventuriers
s=base('chevalier','e8b88c','8c98a8','6a7684','4a5462',mains='5a6472'); s.tout('tete','8c98a8'); s.rect('tete','devant',1,3,6,2,'1c1a26'); yeux(s,3,c='ffd98a',b='1c1a26'); s.rect('tete','devant',3,5,2,3,'6a7684'); s.boite('HEAD',-1,-12,-1,2,4,2,'B','c4303c'); s.boites=s.boites; s.rect('corps','devant',2,1,4,8,'2f5a9c'); s.art('corps','devant','.oo./oooo/oooo/.oo.',{'o':'e07028'},2,3); P(3,'Chevalier au renard','Fox Knight',s)
s=base('sorciere','a8c890','4a2a68','32204a','1c1626','d86a28'); yeux(s,4,c='6a2ab8'); s.rect('tete','devant',3,5,1,2,'8cac78'); s.rect('corps',('devant','dos','droite','gauche'),0,8,8,1,'f2c23e'); s.tout('cheveux','32204a',0,2); s.boite('HEAD',-1,-13,-1,2,5,2,'B','32204a'); s.boite('HEAD',-2,-10,-2,0 or 2,2,1,'A','f2c23e') if 0 else None; P(3,'Sorci\u00e8re des marais','Bog Witch',s)
s=base('astronaute','e8e8f0','e8e8f0','e8e8f0','a8acb8',mains='c8ccd8'); s.rect('tete','devant',1,2,6,5,'1c2440'); s.rect('tete','devant',2,3,2,1,'8cc8f0'); s.rect('tete','devant',2,4,1,1,'5a90c8'); s.art('corps','devant','rgb./....',{'r':'e8483c','g':'5cc85c','b':'4a8ae8'},2,4); s.rect('corps',('devant',),1,7,6,2,'c8ccd8'); s.boite('BODY',-3,1,2,2,3,1 if 0 else 2,'C','b8bcc8'); s.encore('BODY',-3,4,2); s.encore('BODY',1,1,2); s.encore('BODY',1,4,2); s.boite('HEAD',3,-12,0,1,4,1,'B','c8ccd8'); s.paire('bras','e07028',3,1); s.paire('jambe','e07028',3,1); P(3,'Astronaute','Astronaut',s)
s=base('viking','f0c49c','6a4a30','4a3a2c','2c221a','d8862c',manches=False); yeux(s,4,c='3a78b8'); s.rect('tete','devant',0,5,8,3,'d8862c'); s.rect('tete','devant',3,6,2,1,'8a3a2c'); s.tout('cheveux','8c98a8',0,3); s.rect('cheveux','devant',3,3,2,2,'6a7684'); s.boite('HEAD',-6,-9,-1,2,2,2,'E','f2e8d0'); s.boites[-1]='HEAD -6 -9 -1 2 2 2 32 0'; s.encore('HEAD',4,-9,-1); s.boite('HEAD',-7,-12,-1,1,3,1,'A','f2e8d0'); s.encore('HEAD',6,-12,-1); s.rect('corps',('devant','dos','droite','gauche'),0,0,8,3,'b8a48c',16); s.rect('corps',('devant','dos','droite','gauche'),0,8,8,1,'2c221a'); P(3,'Viking','Viking',s)
s=base('explo','c88e62','d8c08c','8a7448','4a3424','3a2618'); yeux(s,4,c='3a5a2c'); s.tout('cheveux','b89a5c',0,1); s.rect('corps','devant',2,0,1,12,'6a4a2c'); s.rect('corps','devant',5,0,1,12,'6a4a2c'); s.rect('corps','devant',3,5,2,2,'c4303c'); s.boite('BODY',-3,1,2,2,4,2,'C','6a4a2c'); s.encore('BODY',-1,1,2); s.encore('BODY',1,1,2); s.boite('HEAD',-2,-10,-2,2,2,2,'B','b89a5c'); s.encore('HEAD',0,-10,-2); s.encore('HEAD',-2,-10,0); s.encore('HEAD',0,-10,0); s.boite('HEAD',-4,-9,-6,2,1,2,'A','a08448'); s.encore('HEAD',-2,-9,-6); s.encore('HEAD',0,-9,-6); s.encore('HEAD',2,-9,-6); P(3,'Exploratrice','Explorer',s)
s=base('alchimiste','8a5a3c','2f7a74','3a3448','24202c','1c1420'); yeux(s,4,c='1c1420'); s.art('tete','devant','gGg..gGg/ggg..ggg'.replace('..','bb',1),{'g':'d8a83a','G':'8cf0d0','b':'d8a83a'},0,3); s.rect('corps','devant',0,4,8,1,'6a4a2c'); s.art('corps','devant','r.v.b.',{'r':'e8483c','v':'5cc85c','b':'4a8ae8'},1,5); s.art('corps','devant','r.v.b.',{'r':'a82c28','v':'3c983c','b':'2c5ab8'},1,6); s.paire('bras','d8c08c',9,3); P(3,'Alchimiste','Alchemist',s)
s=base('samourai','e8b88c','a82c34','2a2632','1c1a22','1c1420',mains='3a3640'); yeux(s,4); s.tout('cheveux','a82c34',0,3); s.boite('HEAD',-1,-13,-5,2,3,1,'B','f2c23e'); s.boite('HEAD',-4,-12,-5,1,4,1,'A','f2c23e'); s.encore('HEAD',3,-12,-5); [s.rect(p,('devant','dos','droite','gauche'),0,y,8,1,'f2c23e') for p in('corps','brasD','brasG') for y in(2,5)]; s.rect('corps',('devant','dos','droite','gauche'),0,8,8,2,'1c1a22'); P(3,'Samoura\u00ef','Samurai',s)
s=base('gameur','f0c49c','2a2438','3a3f58','e8e8f0','6a3ab8'); yeux(s,4,c='2a8ac8'); s.tout('cheveux','1c1a26',0,1); s.boite('HEAD',-6,-6,-1,1,3,2,'A','38e0c8'); s.boites[-1]='HEAD -6 -6 -1 1 3 2 0 0'; s.encore('HEAD',5,-6,-1); s.rect('corps','devant',1,3,6,4,'2a2438'); s.art('corps','devant','o....o/oooooo/oKooKo/.WooW.',{'o':'e07028','K':'1c1420','W':'fff1dc'},1,3); s.rect('corps',('devant','dos','droite','gauche'),0,10,8,1,'38e0c8'); s.paire('bras','38e0c8',4,1); s.paire('jambe','38e0c8',8,1); P(3,'Gameuse','Gamer',s)
# ---- 4. Nuit etrange
s=base('vampire','dcd6e4','1c1a26','1c1a26','0f0e16','14121c'); yeux(s,4,c='d8283c'); s.art('tete','devant','.w..w.',{'w':'ffffff'},1,7); s.rect('tete','devant',2,6,4,1,'7a1c2c'); s.rect('corps','devant',2,0,4,8,'f0ecf4'); s.rect('corps','devant',3,1,2,2,'c4243a'); s.rect('tete','devant',3,2,2,1,'14121c'); [s.boite('BODY',-4,-2,1,2,2,1,'A','a81c30'),s.encore('BODY',2,-2,1)]; s.rect('corps','dos',0,0,8,12,'7a1428'); P(4,'Vampire','Vampire',s)
s=base('citrouille','e8862c','4a3a2c','3a4a2c','2a2018',mains='d8c08c'); [s.rect('tete',('devant','dos','droite','gauche'),x,0,1,8,'c8661c') for x in(1,4,7)]; s.art('tete','devant','.YY..YY./.YY..YY./......../Y.Y..Y.Y/.YYYYYY.',{'Y':'ffe27a'},0,2); s.boite('HEAD',-1,-11,-1,2,3,2,'B','4a7a34'); s.rect('corps',('devant','dos'),1,3,2,3,'c4543a'); s.rect('corps','devant',5,7,2,2,'d8a83a'); s.paire('jambe','d8c08c',8,1); s.paire('bras','d8c08c',9,3,20); P(4,'\u00c9pouvantail','Scarecrow',s)
s=base('fantome','eaf2fa','eaf2fa','dce8f4','c8d8ea'); s.rect('tete','devant',1,3,2,3,'2a3048'); s.rect('tete','devant',5,3,2,3,'2a3048'); s.rect('tete','devant',3,6,2,2,'2a3048'); s.rect('tete','devant',0,5,1,1,'f4b8c8'); s.rect('tete','devant',7,5,1,1,'f4b8c8'); s.boite('BODY',-1,12,-1 if 0 else 2,2,3,2,'C','eaf2fa'); P(4,'Petit fant\u00f4me','Little Ghost',s)
s=base('loup','6a6472','8a3038','3a4058','6a6472',mains='4a4652'); s.rect('tete','devant',2,5,4,3,'a8a2b0'); yeux(s,4,c='2a2030',b='ffd23a'); oreilles(s,'6a6472','2a2630'); museau(s,'a8a2b0'); s.boite('BODY',-1,8,2,2,2,2,'A','6a6472'); s.encore('BODY',-1,8,4); s.encore('BODY',-1,9,6); s.rect('corps','devant',2,0,4,5,'a8a2b0',18); s.paire('jambe','6a6472',7,5,16); P(4,'Loup-garou','Werewolf',s)
s=base('momie','d8caa4','d8caa4','d8caa4','c4b48c'); 
for p in PIECES:
    if p in('tete','corps','brasD','brasG','jambeD','jambeG'):
        for f in('devant','dos','droite','gauche'):
            for y in range(1,12,3): s.rect(p,f,0,y+(zlib.crc32((p+f).encode())+y)%2,8,1,'a8986c')
s.rect('tete','devant',0,3,8,3,'2a2420'); yeux(s,4,c='5cf0c8',b='2a2420'); s.boite('BODY',2,8,-3,1,4,1,'A','c4b48c'); s.boite('HEAD',3,-4,4,1,4,1,'B','c4b48c'); P(4,'Momie','Mummy',s)
s=base('demon','b83038','3a1c28','28141c','1c0e14','1c0e14',manches=False); yeux(s,4,c='ffe27a',b='1c0e14'); s.art('tete','devant','.wwwwww.',{'w':'fff1dc'},0,6); s.boite('HEAD',-5,-11,-2,1,4,1,'A','2a1a20'); s.encore('HEAD',4,-11,-2); s.boite('BODY',-1,8,2,2,2,2,'B','b83038'); s.encore('BODY',-1,9,4); s.encore('BODY',-1,7,6); s.boite('BODY',-6,1,2,2,2,2,'E','6a1c28'); s.encore('BODY',-4,2,2); s.encore('BODY',4,1,2); s.encore('BODY',2,2,2); P(4,'Diablotin','Imp',s)
s=base('plante','6aa84c','3c7a3c','4a5a2c','3a2e20',mains='8cc85c'); yeux(s,4,c='1c3a1c',b='f2f8d8'); s.rect('tete','haut',0,0,8,8,'4c8a3c',22); s.boite('HEAD',-1,-11,-1,2,2,1,'B','f06a9c'); s.boites[-1]='HEAD -1 -11 -1 2 2 1 24 0'; s.boite('HEAD',0,-9,-1,1,1,1,'A','3c7a3c'); s.boite('HEAD',-4,-10,1,1,2,2,'F','f2c23e'); s.encore('HEAD',3,-10,1); [s.rect('corps','devant',x,y,1,1,'f06a9c') for x,y in((1,2),(5,4),(3,8),(6,9))]; s.rect('tete','devant',2,6,4,1,'3c6a2c'); P(4,'Cr\u00e9ature des plantes','Plant Creature',s)
s=base('cosmos','2a2050','2a2050','2a2050','1c1638'); 
for p in('tete','corps','brasD','brasG','jambeD','jambeG'):
    for f in('devant','dos','droite','gauche'):
        for _ in range(5): s.rect(p,f,s.r.randint(0,8),s.r.randint(0,12),1,1,random.Random(int(s.r.randint(1e6))).choice(['ffffff','ffd98a','9ad8ff','f4a8f0']))
yeux(s,4,c='ffffff',b='9ad8ff'); s.boite('HEAD',-1,-12,0,2,2,2,'B','ffe27a'); s.boite('HEAD',-6,-7,-1,1,1,2,'A','f4a8f0'); s.encore('HEAD',5,-7,-1); s.rect('corps','devant',2,3,4,4,'6a3ab8'); s.rect('corps','devant',3,4,2,2,'f4a8f0'); P(4,'Voyageur des \u00e9toiles','Star Wanderer',s)
PACKS=[(1,801,'Fox Renards',('Famille Renard','Fox Family')),(2,802,'Fox Foret',('B\u00eates de la for\u00eat','Forest Friends')),(3,803,'Fox Aventuriers',('Aventuriers','Adventurers')),(4,804,'Fox Nuit',('Nuit \u00e9trange','Strange Night'))]
def sortir(dst):
    for k,idp,dos,nom in PACKS:
        L=[q for q in S_ if q[0]==k]; cles={'IDS_DISPLAY_NAME':nom}; F=[]
        for i,(_,fr,en,s) in enumerate(L):
            n=f'{(90000+k*100+i):08d}'; cles[f'IDS_DLCSKIN{n}_DISPLAYNAME']=(fr,en)
            F.append((0,f'dlcskin{n}.png',[('DISPLAYNAME',en),('DISPLAYNAMEID',f'IDS_DLCSKIN{n}_DISPLAYNAME'),('ANIM','0x40000'),('FREE','1')]+[('BOX',b) for b in s.boites],png(Image.fromarray(s.a,'RGBA'))))
        D=f'{dst}/{dos}'; os.makedirs(D,exist_ok=True); open(D+'/Skins.pck','wb').write(pck([(4,'0',[('PACKID',str(idp)),('PACKVERSION','0')],b''),(6,'localisation.loc',[],loc(cles))]+F)); open(D+'.txt','w').write(f'00000001\n{nom[0]}\n'); print(dos,len(F))
# ---- apercu en relief (face et dos), pour verifier les dessins
def apercu(s,dos=False,E=6):
    im=Image.new('RGBA',(26*E,42*E),(70,80,110,255)); a=Image.fromarray(s.a,'RGBA'); T=[]
    OFF={'HEAD':(0,0),'BODY':(0,0),'ARM0':(-5,2),'ARM1':(5,2),'LEG0':(-2,12),'LEG1':(2,12)}
    def bo(x,y,z,w,h,d,u,v,g=0):
        c=(u+d,v+d,u+d+w,v+d+h) if not dos else (u+2*d+w,v+d,u+2*d+2*w,v+d+h); t=a.crop(c); X=x if not dos else -x-w; T.append((-(z) if not dos else z+d,X-g,y-g,w+2*g,h+2*g,t))
    for n,(x,y,z) in {'tete':(-4,-8,-4),'corps':(-4,0,-2),'brasD':(-8,0,-2),'brasG':(4,0,-2),'jambeD':(-4,12,-2),'jambeG':(0,12,-2),'cheveux':(-4,-8,-4),'veste':(-4,0,-2)}.items(): u,v,w,h,d=PIECES[n]; bo(x,y,z,w,h,d,u,v,.4 if n in('cheveux','veste') else 0)
    for b in s.boites:
        m,*q=b.split(); x,y,z,w,h,d,u,v=map(int,q); bo(x+OFF[m][0],y+OFF[m][1],z,w,h,d,u,v)
    for _,x,y,w,h,t in sorted(T,key=lambda q:q[0]): t=t.resize((max(1,int(w*E)),max(1,int(h*E))),0); im.paste(t,(int((x+13)*E),int((y+16)*E)),t)
    return im
if __name__=='__main__':
    sortir(sys.argv[1]); M=Image.new('RGB',(16*160,4*256))
    for i,(k,fr,_,s) in enumerate(S_): c=(i%8)*2; M.paste(apercu(s).convert('RGB'),(c*160,(k-1)*256)); M.paste(apercu(s,True).convert('RGB'),(c*160+158,(k-1)*256))
    M.save('apercu_skins.png')
