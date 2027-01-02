# 48 skins originaux de Fox Craft 360, dessines ici de zero (64x64, avec formes en relief).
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
        u,v=uv if isinstance(uv,tuple) else {'A':(0,0),'B':(24,0),'C':(56,16),'C2':(56,24),'D':(56,32),'D2':(56,40),'E':(32,0),'F':(56,0)}[uv]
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
# ---- 5. Hiver enchante
def blocs(s,x,y,z,h,uv,c,bande=None):  # 4 x h x 4, en quatre morceaux ; bande : (ligne, couleur)
    s.boite('HEAD',x,y,z,2,h,2,uv,c); u,v=map(int,s.boites[-1].split()[-2:])
    if bande: s.a[v+2+bande[0],u:u+8]=H(bande[1])
    for q in((x+2,y,z),(x,y,z+2),(x+2,y,z+2)): s.encore('HEAD',*q)
def echarpe(s,c,raie=None,uv='D',x=1):
    for p in('corps','veste'): s.tout(p,c,0,2)
    s.boite('BODY',x,1,-3,2,5,1,uv,c)
    if raie:
        u,v=map(int,s.boites[-1].split()[-2:]); s.a[v+3,u:u+6]=H(raie); s.a[v+5,u:u+6]=H(raie)
        for p in('corps','veste'):
            for f in('devant','dos','droite','gauche'): [s.rect(p,f,i,0,1,2,raie) for i in range(1,8,3)]
def bord(s):  # grand bord de chapeau 12 x 12, de la couleur du pantalon
    for x in(-6,-2,2):
        for z in(-6,-2,2):
            if (x,z)!=(-2,-2): s.boites.append(f'HEAD {x} -9 {z} 4 1 4 0 16')
TOUR=('devant','dos','droite','gauche')
s=renard('bonnet','e07028','fff1dc','3a2430','2f6f8f','3c4a5e','5a3a28'); s.tout('cheveux','b8323e',0,2); s.tout('cheveux','f6f0e4',2,1); s.boite('HEAD',-1,-11,-1,2,2,2,'C','f6f0e4'); echarpe(s,'f2c23e','d8952a'); [s.art('corps',f,'w...w.../.w.w.w.w/..w...w.',{'w':'dff2fc'},0,8) for f in TOUR]; P(5,'Renard au bonnet','Cosy Fox',s)
s=base('neige','f4f8fc','f4f8fc','f4f8fc','dfe9f2'); s.art('tete','devant','.KK..KK./.KK..KK./......../K......K/.K.KK.K.',{'K':'1c1a26'},0,3); s.boite('HEAD',-1,-4,-7,2,1,2,'A','f08a2c'); s.encore('HEAD',-1,-4,-5); [s.rect('corps','devant',3,y,2,2,'1c1a26') for y in(3,6,9)]; s.paire('bras','6a4a30',4,8,12); s.tout('cheveux','22202c',0,1); blocs(s,-2,-13,-2,5,'B','22202c',(4,'c4303c')); echarpe(s,'c4303c','f6f0e4',x=2); P(5,'Bonhomme de neige','Snowman',s)
s=base('lutin','f0c49c','3c8a4a','f2ede2','2f6a3a','a8602c'); yeux(s,4,c='3a8a4a'); s.rect('tete','devant',0,5,1,1,'f09a8c'); s.rect('tete','devant',7,5,1,1,'f09a8c'); s.rect('tete','devant',3,6,2,1,'a84a44'); [s.paire('jambe','c4303c',y,1) for y in(0,2,4,6,8)]; s.tout('cheveux','3c8a4a',0,2); s.tout('cheveux','c4303c',2,1); blocs(s,-2,-11,-2,3,'B','3c8a4a'); s.boite('HEAD',-1,-14,0,2,3,2,'C','347a42'); s.boite('HEAD',-1,-14,2,2,2,2,'A','f2c23e'); s.boite('HEAD',-6,-6,-1,2,2,1,'E','f0c49c'); s.encore('HEAD',4,-6,-1); [s.tout(p,'c4303c',0,1) or [s.rect(p,f,i,1,1,1,'c4303c') for f in TOUR for i in range(0,8,2)] for p in('corps','veste')]; s.rect('corps',TOUR,0,8,8,1,'2a201c'); s.rect('corps','devant',3,8,2,1,'f2c23e'); s.paire('bras','c4303c',9,1); P(5,'Lutin','Elf',s)
s=bete('renne','8a5c3a','e0c09a','b02f3a','4a3a30','2a2018'); museau(s,'e0c09a','3a2420'); s.boite('HEAD',-4,-14,0,1,6,1,'B','d8c4a0'); s.encore('HEAD',3,-14,0); s.boite('HEAD',-6,-13,0,2,1,1,'A','d8c4a0'); s.encore('HEAD',4,-13,0); s.encore('HEAD',-6,-10,0); s.encore('HEAD',4,-10,0)
for i,(c,a,b) in enumerate((('ffd23a',(-6,-12),(3,-15)),('5ce06a',(5,-12),(-4,-15)),('4ab4ff',(-6,-9),(2,-12)),('ff5a6a',(5,-9),(-3,-12)))): s.boite('HEAD',a[0],a[1],0,1,1,1,(56,16+2*i),c); s.encore('HEAD',b[0],b[1],0)
s.rect('corps',TOUR,0,3,8,1,'f6f0e4'); s.rect('corps',TOUR,0,9,8,1,'f6f0e4'); [s.art('corps',f,'w.w..w.w/.w....w./w.w..w.w',{'w':'f6f0e4'},0,5) for f in('devant','dos')]; s.paire('bras','f6f0e4',3,1); s.boite('BODY',-1,9,2,2,2,1,'F','e0c09a'); P(5,'Renne aux guirlandes','Festive Reindeer',s)
s=base('noel','f0c49c','c4303c','b82a36','1c1a26','f4f4f8',mains='1c1a26'); yeux(s,4,c='3a78b8'); s.rect('tete','devant',1,3,2,1,'f4f4f8'); s.rect('tete','devant',5,3,2,1,'f4f4f8'); s.rect('tete','devant',0,5,8,3,'f4f4f8'); s.rect('tete','devant',3,5,2,1,'e89a84'); s.rect('tete','devant',3,6,2,1,'8a3a3a'); s.rect('tete',('droite','gauche'),0,5,8,3,'f4f4f8'); s.boite('HEAD',-3,-1,-5,3,4,1,'D','f4f4f8'); s.encore('HEAD',0,-1,-5); s.tout('cheveux','c4303c',0,1); s.tout('cheveux','f4f4f8',1,2); blocs(s,-2,-11,-2,3,'B','c4303c'); s.boite('HEAD',0,-13,0,2,2,2,'C','b82a36'); s.boite('HEAD',2,-12,1,2,2,2,'A','f4f4f8'); s.rect('corps','devant',3,0,2,12,'f4f4f8'); s.rect('corps',TOUR,0,7,8,2,'1c1a26'); s.rect('corps','devant',3,7,2,2,'f2c23e'); s.rect('corps',TOUR,0,11,8,1,'f4f4f8'); s.paire('bras','f4f4f8',8,2); s.paire('jambe','f4f4f8',8,1); P(5,'P\u00e8re No\u00ebl','Santa Claus',s)
s=base('pingouin','28323f','28323f','28323f','f0a030'); s.rect('tete','devant',1,3,2,5,'f4f8fc'); s.rect('tete','devant',5,3,2,5,'f4f8fc'); s.rect('tete','devant',1,6,6,2,'f4f8fc'); s.rect('tete','devant',2,4,1,1,'14141c'); s.rect('tete','devant',5,4,1,1,'14141c'); s.boite('HEAD',-1,-4,-6,2,1,2,'E','f0a030'); s.rect('corps','devant',1,0,6,12,'f4f8fc'); [s.rect('jambe'+q,'devant',0 if q=='G' else 1,0,3,4,'f4f8fc') for q in 'DG']; s.boite('HEAD',-6,-6,-1,2,3,2,'A','e85a8a'); s.encore('HEAD',4,-6,-1); s.rect('cheveux','haut',0,3,8,2,'e85a8a'); s.rect('cheveux',('droite','gauche'),3,0,2,3,'e85a8a'); echarpe(s,'3ab0b8','dff2fc',x=-3); s.boite('BODY',-1,10,2,2,2,1,'F','28323f'); P(5,'Pingouin','Penguin',s)
s=base('epices','b8743c','b8743c','b8743c','b8743c'); s.rect('tete','haut',0,0,8,8,'fbf4ea'); [s.art('tete',f,'wwwwwwww/w.ww.ww.',{'w':'fbf4ea'}) for f in TOUR]; s.art('tete','devant','.ww..ww./.Kw..Kw./......../w......w/.wwwwww.',{'w':'fbf4ea','K':'2a1c18'},0,3); s.rect('tete','devant',0,5,1,1,'f09aa4'); s.rect('tete','devant',7,5,1,1,'f09aa4')
for b in('bras','jambe'):
    for q in 'DG': [s.rect(b+q,f,i,y+(i%2),1,1,'fbf4ea') for f in TOUR for i in range(4) for y in(8,)]
s.art('corps','devant','.ccCCcc./.cc..cc.',{'c':'c4303c','C':'8a1f2a'}); [s.rect('corps','devant',3,y,2,2,c,3) for y,c in((3,'5cc06a'),(6,'f2c23e'),(9,'5ab4e8'))]; s.rect('corps','dos',0,10,8,1,'fbf4ea'); s.rect('corps',('droite','gauche'),0,10,8,1,'fbf4ea'); s.boite('HEAD',-1,-10,-1,2,2,2,'A','c4303c'); s.boite('HEAD',-3,-9,-3,2,1,2,'B','fbf4ea'); s.encore('HEAD',1,-9,1); P(5,"Pain d'\u00e9pices",'Gingerbread',s)
s=base('givre','bcdcf0','2c4a8a','263f78','dff2fc','22305c'); yeux(s,4,c='2aa8e8'); s.rect('tete','devant',3,6,2,1,'5a7ab8'); s.rect('tete','droite',0,3,5,5,'22305c'); s.rect('tete','gauche',3,3,5,5,'22305c'); s.rect('tete','dos',0,0,8,8,'22305c'); s.tout('cheveux','9fe4ff',1,1); s.boite('HEAD',-1,-14,-5,2,6,1,'B','c8f2ff'); s.boite('HEAD',-3,-12,-5,1,4,1,'A','9fe4ff'); [s.encore('HEAD',*q) for q in((2,-12,-5),(-5,-11,-3),(4,-11,-3),(-5,-10,1),(4,-10,1))]; s.boite('BODY',-7,-3,-1,2,2,2,'C','c8f2ff'); s.encore('BODY',5,-3,-1); s.rect('corps','devant',3,0,2,3,'bcdcf0'); s.rect('corps',TOUR,0,7,8,1,'9fe4ff'); s.art('corps','devant','.w.ww.w./..wwww../.ww..ww.',{'w':'9fe4ff'},0,8); s.rect('corps','dos',0,0,8,12,'9fc8ec'); s.art('corps','dos','...ww.../.w.ww.w./..wwww../wwwwwwww/..wwww../.w.ww.w./...ww...',{'w':'f4fcff'},0,2); s.paire('bras','9fe4ff',8,2); [s.rect('jambe'+q,f,x,y,1,1,'c8f2ff') for q in 'DG' for f in TOUR for x,y in((0,2),(2,4),(1,6),(3,7))]; P(5,'Sorci\u00e8re du givre','Frost Sorceress',s)
# ---- 6. Soir d'Halloween
s=renard('citr','3c384a','ece4f4','1c1a26','dc7a1e','3c5c2c','2a3c20',yeux_='ffb43a'); [s.rect('corps',f,x,0,1,12,'b85c14') for f in TOUR for x in(0,3,7)]; s.rect('corps','devant',0,2,8,9,'dc7a1e'); s.art('corps','devant','.Y....Y./YYY..YYY/......../Y..YY..Y/YYYYYYYY/.YY..YY.',{'Y':'ffe27a'},0,3); [s.tout(p,'4a7a34',0,1) or [s.rect(p,f,i,1,1,1,'4a7a34') for f in TOUR for i in(0,3,4,7)] for p in('corps','veste')]; s.paire('bras','b85c14',8,2); s.boite('HEAD',-1,-11,-1,2,3,2,'C','4a7a34'); s.boite('HEAD',1,-10,-1,2,1,1,'D','5c9440'); P(6,'Renard citrouille','Pumpkin Fox',s)
s=base('os','ece6d4','22202c','22202c','14121a',mains='ece6d4'); s.art('tete','devant','KKK..KKK/KoK..KoK/KKK..KKK',{'K':'1c1822','o':'ff8c2a'},0,2); s.art('tete','devant','...KK.../K.K..K.K/.K.KK.K.',{'K':'3a3440'},0,5); s.rect('corps','devant',2,0,4,7,'f4f0e8'); s.art('corps','devant','.oo./.oo./..../.oo./.oo./.oo.',{'o':'e8742a'},2,0); s.rect('corps','devant',0,2,1,1,'a24ad8'); s.rect('corps','devant',4,8,1,1,'f2c23e'); s.rect('corps','devant',4,10,1,1,'f2c23e'); bord(s); blocs(s,-2,-14,-2,5,'B','22202c',(4,'a24ad8')); s.paire('bras','f4f0e8',9,1); P(6,'Squelette chic','Dapper Skeleton',s)
s=base('chat','2a2834','2a2834','6a35a0','2a2834'); yeux(s,4,c='1c1420',b='a8f04c'); s.rect('tete','devant',1,3,2,1,'a8f04c'); s.rect('tete','devant',5,3,2,1,'a8f04c'); s.rect('tete','devant',0,6,1,1,'8a88a0'); s.rect('tete','devant',7,6,1,1,'8a88a0'); museau(s,'45424f','f08aa4'); bord(s); s.boites.append('HEAD -2 -12 -2 4 3 4 0 16'); s.boite('HEAD',-1,-15,-1,2,3,2,'B','5a2a8c'); s.boite('HEAD',0,-17,0,2,2,2,'C','4c2278'); s.boite('HEAD',-1,-11,-3,2,2,1,'D','f2c23e'); PAL['i']='f08aa4'; s.boite('HEAD',-5,-12,-3,3,3,1,'A','2a2834','.../.i./.i.'); s.encore('HEAD',2,-12,-3); s.tout('corps','f08a2c',0,1); s.tout('veste','f08a2c',0,1); s.boite('BODY',-1,1,-4,2,2,2,'F','f2c23e'); s.boite('BODY',-1,8,2,2,2,2,'D2','2a2834'); s.encore('BODY',-1,7,4); s.encore('BODY',-1,5,5); s.encore('BODY',-1,3,5); P(6,'Chat noir','Black Cat',s)
s=base('faux','15131c','2a2735','2a2735','1c1a24',mains='ece6d4'); s.rect('tete','devant',1,2,6,6,'ece6d4'); s.art('tete','devant','KKKKKK/KcKKcK/KK..KK/..KK../.K..K.',{'K':'15131c','c':'5cf0ff'},1,3); s.tout('cheveux','2a2735',0,99); X,Y,_,_=s.face('cheveux','devant'); s.a[Y+2:Y+8,X+1:X+7]=0; s.rect('corps',TOUR,0,7,8,1,'b89a5c'); s.rect('corps','devant',5,8,1,3,'b89a5c'); s.tout('veste','211f2a',0,3); s.boite('HEAD',-1,-10,2,2,2,2,'A','2a2735'); s.boite('BODY',5,-10,2,1,7,1,'B','7a5636'); s.encore('BODY',5,-3,2); s.encore('BODY',5,4,2); s.boite('BODY',3,-12,2,3,2,1,'C','c8d0dc'); s.encore('BODY',0,-12,2); s.boite('BODY',-3,-12,2,3,1,1,'D','e4eaf2'); s.boite('BODY',-5,-11,2,2,1,1,(56,36),'e4eaf2'); P(6,'Faucheuse','Grim Reaper',s)
s=base('savant','ecc4a0','eef2f4','3a4050','2a2018','dfe3e8',mains='58c46a'); yeux(s,4,c='2a8a4a'); s.rect('tete','devant',3,6,2,1,'8a3a3a'); s.rect('tete','devant',1,3,2,1,'a8acb4'); s.rect('tete','devant',5,3,2,1,'a8acb4'); s.rect('cheveux',TOUR,0,1,8,1,'5a4030'); s.boite('HEAD',-3,-8,-6,2,2,2,'D','4a3428','nn/nn'); s.encore('HEAD',1,-8,-6); s.a[34:36,58:60]=H('8cff9a'); s.boite('HEAD',-6,-8,-1,2,4,2,'A','dfe3e8'); s.encore('HEAD',4,-8,-1); s.boite('HEAD',-5,-11,0,2,3,2,'B','eef0f4'); [s.encore('HEAD',*q) for q in((3,-11,0),(-2,-11,1),(1,-12,-1),(-1,-11,3))]; s.rect('corps','devant',2,0,4,8,'4a5a7a'); s.rect('corps','devant',3,0,2,1,'f4f0e8'); s.rect('corps','devant',3,1,2,5,'d8483c'); s.rect('corps','devant',3,8,2,4,'3a4050'); s.rect('corps','devant',6,5,2,1,'b8c0c8'); s.rect('corps','devant',6,4,1,1,'e8483c'); [s.rect(p,f,x,y,w,h,'7ce85a') for p,f,x,y,w,h in(('corps','devant',0,8,2,2),('corps','devant',1,10,1,1),('brasG','devant',1,5,2,2),('corps','dos',4,4,3,2),('corps','dos',5,6,1,2),('corps','dos',1,9,2,1))]; s.rect('jambeD',TOUR,0,0,4,3,'eef2f4'); s.rect('jambeG',TOUR,0,0,4,3,'eef2f4'); P(6,'Savant fou','Mad Scientist',s)
s=base('chauve','5c4250','5c4250','3a2a36','2a1e28',mains='3a2a36'); s.rect('tete','devant',1,5,6,3,'8a6878'); yeux(s,4,c='1c1420',b='ffd23a'); s.art('tete','devant','.KKKK./.w..w.',{'K':'2a1420','w':'ffffff'},1,6); s.boite('HEAD',-1,-4,-5,2,1,1,'E','2a1e28'); PAL['i']='e88aa0'; s.boite('HEAD',-5,-13,-1,3,5,1,'B','5c4250','..i/.ii/.ii/.ii/...'); s.encore('HEAD',2,-13,-1); s.rect('corps','devant',2,1,4,9,'8a6878',16); [s.rect('corps',TOUR,i,10,1,1,'3a2a36') for i in range(0,8,2)]; s.boite('BODY',2,1,2,3,6,1,'A','8a3a5c'); s.a[1,0:8]=H('3a2230'); s.a[1:7,0]=H('3a2230'); s.a[1:7,4]=H('3a2230'); [s.encore('BODY',*q) for q in((5,-1,2),(8,-3,2),(-5,1,2),(-8,-1,2),(-11,-3,2))]; P(6,'Chauve-souris','Bat',s)
s=base('araignee','ccb4dc','241530','241530','14101c','16121e'); yeux(s,4,c='d8283c',b='ffd0d8'); [s.rect('tete','devant',x,2,1,1,'e83850',3) for x in(1,3,4,6)]; s.rect('tete','devant',3,6,2,1,'6a1c4a'); s.rect('tete','droite',0,3,5,5,'16121e'); s.rect('tete','gauche',3,3,5,5,'16121e'); s.rect('tete','dos',0,0,8,8,'16121e'); [s.art('corps',f,'w......w/.w....w./wwwwwwww/..w..w../...ww.../wwwwwwww/...ww.../..w..w../wwwwwwww/.w....w./w......w',{'w':'6a5490'},0,1) for f in('devant','dos')]; s.rect('corps','devant',3,0,2,2,'ccb4dc'); s.paire('bras','9a8ab8',8,1); s.paire('jambe','9a8ab8',3,1); s.paire('jambe','9a8ab8',7,1); s.tout('cheveux','f2c23e',0,1); s.boite('HEAD',-1,-12,-5,2,4,1,'B','f2c23e'); s.a[2:4,25:27]=H('d8283c'); s.boite('HEAD',-4,-11,-5,1,3,1,'C','f2c23e'); s.encore('HEAD',3,-11,-5)
s.boite('BODY',3,1,2,3,1,1,'A','7a4a9a'); [s.encore('BODY',*q) for q in((6,-1,2),(3,6,2),(6,7,2),(-6,1,2),(-9,-1,2),(-6,6,2),(-9,7,2))]; s.boite('BODY',9,-5,2,1,5,1,'F','643a84'); [s.encore('BODY',*q) for q in((-10,-5,2),(9,7,2),(-10,7,2))]; P(6,'Reine araign\u00e9e','Spider Queen',s)
s=base('bonbon','fbf4ea','f08a2c','ffd23a','f0b82a',mains='ffd23a'); s.tout('tete','f08a2c',7,1); s.art('tete','devant','..wwww../.wwggww./.wgKKgw./.wgKKgw./..wggw..',{'w':'ffffff','g':'8a4ad8','K':'1c1420'},0,1); [s.rect('tete','devant',x,y,1,1,'d8b8f0',3) for x,y in((1,1),(6,1),(0,2),(7,2),(0,3),(7,3),(0,4),(7,4),(1,5),(6,5))]; s.art('tete','devant','KwKwwKwK',{'K':'5a1c3a','w':'ffffff'},0,6); s.tout('corps','f8b04a',0,1); s.paire('jambe','f8b04a',0,1); [s.rect('corps',f,x,y,2,1,c,3) for f,x,y,c in(('devant',1,3,'e85a8a'),('devant',5,5,'5cc8e8'),('devant',2,8,'8ce05a'),('dos',5,3,'5cc8e8'),('dos',1,6,'e85a8a'),('dos',4,9,'8a4ad8'))]; s.boite('HEAD',-4,-11,0,1,3,1,'A','f4f0e8'); s.encore('HEAD',3,-10,0); s.encore('HEAD',3,-11,0); PAL.update({'r':'e83850','v':'ffffff'}); s.boite('HEAD',-5,-14,0,3,3,1,'B','e83850','rvv/vrv/vvr'); s.encore('HEAD',2,-14,0); s.boite('BODY',-1,9,2,2,2,2,'D','8a4ad8'); s.encore('BODY',-1,8,4); P(6,'Monstre \u00e0 bonbons','Candy Monster',s)
PACKS=[(1,801,'Fox Renards',('Famille Renard','Fox Family')),(2,802,'Fox Foret',('B\u00eates de la for\u00eat','Forest Friends')),(3,803,'Fox Aventuriers',('Aventuriers','Adventurers')),(4,804,'Fox Nuit',('Nuit \u00e9trange','Strange Night')),(5,805,'Fox Hiver',('Hiver enchant\u00e9','Winter Magic')),(6,806,'Fox Halloween',("Soir d'Halloween",'Halloween Night'))]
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
    sortir(sys.argv[1]); M=Image.new('RGB',(16*160,len(PACKS)*256))
    for i,(k,fr,_,s) in enumerate(S_): c=(i%8)*2; M.paste(apercu(s).convert('RGB'),(c*160,(k-1)*256)); M.paste(apercu(s,True).convert('RGB'),(c*160+158,(k-1)*256))
    M.save('apercu_skins.png')
