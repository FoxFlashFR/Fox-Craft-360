# Fabrique les 6 packs de textures originaux de Fox Craft 360.
# Dessins de depart : Pixel Perfection CE (XSSheep et contributeurs, CC BY-SA 4.0), transformes ici ; le reste est dessine ici. Rien ne vient du jeu.
import re,os,sys,colorsys,struct,random,zlib
import numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from pck import *
ICI=os.path.dirname(os.path.abspath(__file__)); A=ICI+'/PixelPerfectionCE/assets/minecraft/textures/'
T_=open(ICI+'/../appli/textures_table.h').read()
CASES=[(int(p),int(x),int(y),int(l),int(h),n,ns) for p,x,y,l,h,n,ns in re.findall(r'\{(\d),(\d+),(\d+),(\d+),(\d+),"([^"]*)","([^"]*)"\}',T_)]
SEULES=re.findall(r'\{"((?:maj|jeu)/[^"]*)","([^"]*)"\}',T_)
hx=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],float)/255
def rgba(im): return np.asarray(im.convert('RGBA'),float)/255
def img(a): return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'),'RGBA')
def lum(c): return c[...,0]*.3+c[...,1]*.59+c[...,2]*.11
def hsv(c):
    M=c.max(-1); m=c.min(-1); d=M-m; h=np.zeros_like(M); k=d>1e-6
    r,g,b=c[...,0],c[...,1],c[...,2]
    a=k&(M==r); h[a]=((g-b)[a]/d[a])%6; a2=k&(M==g)&~a; h[a2]=(b-r)[a2]/d[a2]+2; a3=k&~a&~a2; h[a3]=(r-g)[a3]/d[a3]+4
    return h*60,np.where(M>0,d/np.maximum(M,1e-6),0),M
def rgb(h,s,v):
    h=(h/60)%6; i=np.floor(h).astype(int); f=h-i; p=v*(1-s); q=v*(1-f*s); t=v*(1-(1-f)*s); o=np.zeros(h.shape+(3,))
    for k,(a,b,c) in enumerate(((v,t,p),(q,v,p),(p,v,t),(p,q,v),(t,p,v),(v,p,q))):
        m=i==k; o[m]=np.stack([a[m],b[m],c[m]],-1)
    return o
def degrade(l,stops):
    x=[s[0] for s in stops]; C=np.array([hx(s[1]) for s in stops]); return np.stack([np.interp(l,x,C[:,k]) for k in range(3)],-1)
BATI=re.compile(r'^(planks|stonebrick|brick$|nether_brick|red_nether|end_brick|purpur|quartz|concrete_(?!powder)|wool|hardened|iron_block|gold_block|diamond_block|emerald_block|lapis_block|redstone_block|coal_block|bookshelf|stoneslab|sandstone|red_sandstone|prismarine_|smooth_|obsidian|glowstone|furnace|workbench|noteblock|jukebox|dispenser|dropper|piston|tnt|hay|melon|pumpkin|cobble)')
COULEUR=re.compile(r'^(wool|concrete|hardened_clay_st|glazed|glass_|coral)')
def bords(a): return a.shape[0]==a.shape[1] and a[...,3].min()>.99
def contour(a):
    al=np.pad(a[...,3]>.5,1); return (a[...,3]>.5)&~(al[:-2,1:-1]&al[2:,1:-1]&al[1:-1,:-2]&al[1:-1,2:])
def automne(a,n,g):
    c=a[...,:3]; h,s,v=hsv(c); vert=(h>58)&(h<175)&(s>.12)&(g!='objet'); h=np.where(vert,14+(h-58)*.26,h); s=np.where(vert,np.minimum(1,s*1.25+.08),np.minimum(1,s*1.08)); v=np.where(vert,np.minimum(1,v*1.12),v)
    a[...,:3]=np.clip(rgb(h,s,v)*[1.05,.97,.86],0,1); return a
def neon(a,n,g):
    c=a[...,:3]; h,s,v=hsv(c); l=lum(c); gris=s<.17; base=258 if 'nether' not in n else 330; h2=np.where(gris,base,h); s2=np.where(gris,.62,np.minimum(1,.55+s*.6)); m=l.mean(); clair=l>m+.6*l.std()+.02
    v2=np.where(clair,np.minimum(1,.32+v*.85),.05+v*.42)
    if g=='objet': v2=np.minimum(1,.15+v*.95); s2=np.where(gris,.35,s2)
    if g=='bete': v2=np.where(clair,np.minimum(1,.3+v*.8),.08+v*.5)
    o=rgb(h2,s2,v2)
    if g=='bloc' and bords(a) and BATI.match(n) and a.shape[0]==16:
        k=(c*(.2+s[...,None])).mean((0,1)); H,S,_=colorsys.rgb_to_hsv(*k); t=np.array(colorsys.hsv_to_rgb(H if S>.12 else .52,.8,1)); o[0,:]=o[-1,:]=t; o[:,0]=o[:,-1]=t; o[1,1:-1]=o[1,1:-1]*.6+t*.35; o[-2,1:-1]=o[-2,1:-1]*.6+t*.35; o[1:-1,1]=o[1:-1,1]*.6+t*.35; o[1:-1,-2]=o[1:-1,-2]*.6+t*.35
    a[...,:3]=o; return a
def froid(a,n,g):
    c=a[...,:3]; l=lum(c); k={'objet':.34,'bete':.5}.get(g,.66); k=.36 if COULEUR.match(n) else k; a[...,:3]=c*(1-k)+degrade(np.clip(l*1.12+.04,0,1),[(0,'0a1c3a'),(.3,'2f6697'),(.62,'93c8e8'),(.85,'e3f5ff'),(1,'ffffff')])*k
    if g=='bloc' and re.match(r'(grass_side$|grass_side_overlay|leaves|log_\w+$|pumpkin_(side|face)|cactus_side|hay_block_side|bookshelf|tnt_side|mycel_side|dirt_podzol_side|melon_side|workbench_(side|front)|furnace_(side|front)|stonebrick|brick$)',n) and not n.endswith('_top') and a.shape[:2]==(16,16):
        r=random.Random(zlib.crc32(n.encode())); p=2
        for x in range(16):
            p=min(5,max(1,p+r.choice((-1,0,0,1)))); q=p+(r.random()<.16)*r.randint(1,3)
            for y in range(q):
                if a[y,x,3]>.4 or 'leaves' not in n: 
                    if a[y,x,3]>.1 or n!='grass_side_overlay': a[y,x]=[.93,.98,1,max(a[y,x,3],0 if 'leaves' in n else 1)] if y<p-1 else [.74,.9,1,1]
    return a
def bd(a,n,g):
    c=a[...,:3]; h,s,v=hsv(c); s=np.where(s>.1,np.minimum(1,s*1.45+.08),s*.7); N=5; q=np.clip(np.round((v*1.12)*N)/N,0,1); o=rgb(np.round(h/12)*12,s,q); H,L=a.shape[:2]; y,x=np.mgrid[:H,:L]; pt=((x+(y//4%2)*2)%4<1)&(y%4<1)&(v>.25)&(v<.92); 
    if g=='bloc': o[pt]=o[pt]*.72
    if g=='bloc' and bords(a) and H==16 and BATI.match(n): o[-1,:]=o[:,-1]=hx('17131f'); o[0,:-1]=np.minimum(1,o[0,:-1]*1.2+.08); o[:-1,0]=np.minimum(1,o[:-1,0]*1.2+.08)
    if a[...,3].min()<.5 and H<=32: k=contour(a); o[k]=o[k]*.18
    a[...,:3]=o; return a
def mauve(a,n,g):
    c=a[...,:3]; h,s,v=hsv(c); gris=s<.13
    h2=np.where((h>=58)&(h<175),296+(h-58)*.22,np.where((h>=8)&(h<58),168+(h-8)*.5,np.where((h>=175)&(h<262),28+(h-175)*.25,h+25)))
    if g=='objet': h2=np.where((h>=58)&(h<175),h2,h)
    s2=np.where(gris,.2,np.minimum(1,s*.95)); h2=np.where(gris,262,h2); a[...,:3]=rgb(h2%360,s2,np.minimum(1,v*1.06)); return a
def carnet(a,n,g):
    c=a[...,:3]; l=lum(c); lo,hi=(l[a[...,3]>.4].min(),l[a[...,3]>.4].max()) if (a[...,3]>.4).any() else (0,1); k=.62 if g!='objet' else .5; k=.36 if COULEUR.match(n) else k; se=degrade(np.clip(l*1.15+.05,0,1),[(0,'24150c'),(.35,'855a34'),(.65,'d2b07a'),(.9,'f5e6bf'),(1,'fffaea')]); o=c*(1-k)+se*k
    if min(a.shape[:2])>=8:
        gx=np.abs(np.roll(l,-1,1)-l); gy=np.abs(np.roll(l,-1,0)-l); e=np.clip((np.maximum(gx,gy)-.1)*3.2,0,.62)[...,None]; o=o*(1-e)+hx('2a1a12')*e
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; 
    if g=='bloc': o=o*np.where((x+y)%5==0,.95,1)[...,None]
    if a[...,3].min()<.5 and a.shape[0]<=32: q=contour(a); o[q]=o[q]*.45
    a[...,:3]=o; return a
F=lambda **k:k
THEMES=[
 F(id=2273,cle='Automne',f=automne,nom=('Automne des renards','Fox Autumn'),d=("For\u00eats rousses, herbe dor\u00e9e et ciel d'octobre. Un pack original Fox Craft.",'Red forests, golden grass and an October sky. An original Fox Craft pack.'),feu=['d4581c','e8a12a','c8371f','d98a2b','a8622c'],herbe='c9a23f',ciel='e9b98a',brume='f3d9b4',eau='2f7f86',aube=('8a2f3a','ffc24a'),lave=None),
 F(id=2274,cle='Neon',f=neon,nom=('Nuit n\u00e9on','Neon Night'),d=("Le monde s'\u00e9teint, les couleurs s'allument. Un pack original Fox Craft.",'The world goes dark and the colours light up. An original Fox Craft pack.'),feu=['19e6b0','ff4fd8','23b8ff','8b5cff','ffb52e'],herbe='22e0c0',ciel='2a1a66',brume='3a2480',eau='2f5bff',aube=('7a12a8','ff3fb4'),lave=None),
 F(id=2275,cle='Froid',f=froid,nom=('Grand froid','Deep Freeze'),d=("Du givre partout et un souffle d'air glac\u00e9. Un pack original Fox Craft.",'Frost everywhere and a breath of icy air. An original Fox Craft pack.'),feu=['cfeaf5','b4dcee','dff3fb','a5d3ea','c2e2ee'],herbe='d6eef6',ciel='bfe3f7',brume='e6f5fc',eau='4aa6dd',aube=('5a7fc0','ffd9ec'),lave=None),
 F(id=2276,cle='BD',f=bd,nom=('Planche de BD','Comic Page'),d=("Gros traits noirs, couleurs franches et points d'imprimerie. Un pack original Fox Craft.",'Thick black lines, bold colours and print dots. An original Fox Craft pack.'),feu=['3fbf2f','2f9e44','7fd13b','55b030','b5c92e'],herbe='6fd136',ciel='38c4ff',brume='c8f0ff',eau='1f8bff',aube=('ff4d4d','ffe14d'),lave=None),
 F(id=2277,cle='Mauve',f=mauve,nom=('Plan\u00e8te mauve','Purple Planet'),d=("Une autre plan\u00e8te, for\u00eats roses et ciel p\u00eache. Un pack original Fox Craft.",'Another planet, with pink forests and a peach sky. An original Fox Craft pack.'),feu=['d45bd0','b04fe0','f07ab8','8f5be8','e89a5a'],herbe='b45ad6',ciel='ffb3a1',brume='ffd8cf',eau='38d6a4',aube=('7a2fa8','ff9a6a'),lave=None),
 F(id=2278,cle='Carnet',f=carnet,nom=("Carnet d'aventure","Adventurer's Notebook"),d=("Dessin\u00e9 \u00e0 l'encre sur du vieux papier. Un pack original Fox Craft.",'Drawn in ink on old paper. An original Fox Craft pack.'),feu=['a89a55','94884c','b8a866','9c8a4a','b0935a'],herbe='b9a765',ciel='efe0b8',brume='f6ecd0',eau='7fa39a',aube=('9a5a32','f0cf8a'),lave=None)]
# ---- dessins a nous
def dessin(t,pal):
    L=[l for l in t.strip('\n').split('\n')]; a=np.zeros((len(L),len(L[0]),4))
    for y,l in enumerate(L):
        for x,k in enumerate(l):
            if k in pal: a[y,x,:3]=hx(pal[k]); a[y,x,3]=1
    return a
RENARD='''
.OO..........OO.
.OKO........OKO.
.OKKO......OKKO.
.OOOOOOOOOOOOOO.
.OOOOOOOOOOOOOO.
OOOOOOOOOOOOOOOO
OOOEEOOOOOOEEOOO
OOOEEOOOOOOEEOOO
OOWWWOOOOOOWWWOO
OWWWWWOOOOWWWWWO
.WWWWWWNNWWWWWW.
..WWWWWNNWWWWW..
...WWWWWWWWWW...
....WWWWWWWW....
......WWWW......
................'''
P_R={'O':'e2702a','K':'3a2430','E':'1c1420','W':'fff3e2','N':'1c1420'}
CREUX='''
................
.##..........##.
.###........###.
.####......####.
................
................
..###......###..
..####....####..
...###....###...
................
.......##.......
..#....##....#..
..##..####..##..
...####..####...
....##....##....
................'''
PATTE='''
................
....##....##....
...####..####...
...####..####...
.#..##....##..#.
###..........###
###...####...###
.#...######...#.
....########....
...##########...
...##########...
...##########...
....###..###....
................
................
................'''
def masque(t): return np.array([[c=='#' for c in l] for l in t.strip('\n').split('\n')])
def src(p,ns):
    for q in ns.split('|'):
        f=A+('item/' if p else 'block/')+q.strip('!')+'.png'
        if os.path.exists(f): return Image.open(f).convert('RGBA'),q
    return None,None
ALIAS={'cocoa_0':'cocoa_stage0','cocoa_1':'cocoa_stage1','cocoa_2':'cocoa_stage2','seagrass_carried':'seagrass',**{f'carrots_stage_{i}':f'carrots_stage{i}' for i in range(4)},**{f'potatoes_stage_{i}':f'potatoes_stage{i}' for i in range(4)},**{f'beetroots_stage_{i}':f'beetroots_stage{i}' for i in range(4)},'chorus_flower_plant':'chorus_plant','kelp_b':'kelp_plant','kelp_c':'kelp_plant','kelp_d':'kelp_plant','kelp_top_b':'kelp','kelp_top_c':'kelp','kelp_top_d':'kelp','coral_layered_top_red':'fire_coral_block','coral_layered_top_yellow':'horn_coral_block'}
def panneau(c,m=None):
    a=np.ones((16,16,4)); c=hx(c); a[...,:3]=c; a[0,:,:3]=a[-1,:,:3]=a[:,0,:3]=a[:,-1,:3]=c*.62; a[1,1:-1,:3]=a[1:-1,1,:3]=np.minimum(1,c*1.2)
    r=np.random.RandomState(5); a[2:-2,2:-2,:3]*=(.94+.1*r.rand(12,12))[...,None]
    if m: a[6:10,6:10,:3]=hx(m); a[6,6:10,:3]=np.minimum(1,hx(m)*1.3)
    return a
def vitre(c,forme):
    a=panneau(c); a[...,3]=.75; y,x=np.mgrid[:16,:16]; k={'los':abs(x-7.5)/4+abs(y-7.5)/5.5<1,'car':(abs(x-7.5)<4)&(abs(y-7.5)<4),'tri':(y>4)&(y<12)&(abs(x-7.5)<(12-y)*.7)}[forme]; a[k,:3]=np.minimum(1,hx(c)*1.45); a[k,3]=.9; return a
def baton(v):
    a=np.zeros((16,16,4)); r=random.Random(v); x=7
    for y in range(1,15): a[y,x]=[.72,.7,.66,1]; a[y,x+1]=[.5,.48,.45,1]; x+=r.choice((-1,0,0,1))
    for y,s in ((5,1),(9,-1)): 
        for i in range(4): a[y-i//2,min(15,max(0,8+s*i))]=[.66,.64,.6,1]
    return a if v==1 else np.rot90(a).copy()
def dragon():
    a=np.zeros((16,16,4)); y,x=np.mgrid[:16,:16]; d=np.hypot(x-7.5,y-7.5); a[d<6.5]=[.42,.1,.6,1]; a[d<4.8]=[.7,.25,.9,1]; a[d<2.8]=[1,.72,1,1]; return a
TEINTES=set('grass_side_overlay tallgrass leaves leaves_opaque fern waterlily stem_straight stem_bent leaves_spruce leaves_spruce_opaque vine grass_top double_plant_fern_top double_plant_grass_top leaves_acacia leaves_acacia_fast double_plant_fern_bottom double_plant_grass_bottom leaves_big_oak leaves_big_oak_fast leaves_birch leaves_birch_fast'.split())
EXTRA={(0,96,128):lambda:np.pad(panneau('9a7a58')[4:10,4:10],((5,5),(5,5),(0,0))),(0,80,144):lambda:panneau('b9813f','d9c9a0'),(0,96,144):lambda:panneau('24383c','4fd0a8'),(0,128,176):lambda:vitre('5fb8c8','los'),(0,144,416):lambda:vitre('c8a94a','car'),(0,160,416):lambda:vitre('45b878','tri'),(0,32,416):lambda:baton(1),(0,48,416):lambda:baton(2),(0,0,480):lambda:panneau('f2f4f8'),(0,32,480):lambda:panneau('a8aebc'),(0,176,368):lambda:dessin(RENARD,P_R),(1,48,176):lambda:dessin(RENARD,P_R)}
def anneau(im,n): # n images de cote l'une sous l'autre
    l=im.width; k=im.height//l; b=Image.new('RGBA',(l,l*n)); [b.paste(im.crop((0,i*k//n*l,l,(i*k//n+1)*l)),(0,i*l)) for i in range(n)]; return b
ANIM=[('blocks/fire_0','fire_0',32,16,1),('blocks/fire_1','fire_1',32,16,1),('blocks/lava','lava_still',32,16,2),('blocks/lava_flow','lava_flow',32,32,4),('blocks/portal','nether_portal',32,16,1),('blocks/water','water_still',32,16,2),('blocks/water_flow','water_flow',32,32,1),('blocks/prismarine_rough','prismarine',4,16,60),('blocks/sea_lantern','sea_lantern',5,16,5),('blocks/magma','magma',3,16,16),('blocks/cauldron_water','water_still',32,16,2),('blocks/kelp_a','kelp_plant',10,16,4),('blocks/kelp_top_a','kelp',10,16,4),('blocks/seagrass','seagrass',10,16,4),('blocks/seagrass_doubletall_bottom','tall_seagrass_bottom',10,16,3),('blocks/seagrass_doubletall_top','tall_seagrass_top',10,16,3),('items/clock','clock',64,16,1),('items/compass','compass',32,16,1)]
TAILLES={}
def taille_de(n): return TAILLES.get(n)
def eau(im,t,k=.72):
    a=rgba(im); l=lum(a[...,:3]); l=(l-l.min())/(np.ptp(l)+1e-6); c=hx(t['eau']); a[...,:3]=np.clip(c*(.72+.5*l[...,None])+.12*l[...,None],0,1); a[...,3]=k; return a
def eclate(t,sources,objets=False): pass
def fabrique(t):
    f=t['f']; G={}; pl=[Image.new('RGBA',(256,544)),Image.new('RGBA',(256,272))]
    TR=lambda a,n,g:img(f(a.copy(),n,g))
    for p,x,y,l,h,n,ns in CASES:
        im,q=src(p,ns)
        if im is None:
            al=ALIAS.get(n)
            if n=='dragonFireball': im=img(dragon())
            elif n=='leather_horse_armor_detail': im=Image.new('RGBA',(16,16))
            elif n.startswith('redstone_dust'):
                a=np.zeros((16,16,4)); r=np.random.RandomState(3); Y,X=np.mgrid[:16,:16]; m=(abs(Y-7.5)<2.2) if 'line' in n else (abs(Y-7.5)<2.2)|(abs(X-7.5)<2.2); m&=r.rand(16,16)<.82; a[m]=[1,1,1,1]; a[...,:3]*=(.6+.4*r.rand(16,16))[...,None]; pl[p].paste(img(a),(x,y)); continue
            elif al: im=Image.open(A+f'block/{al}.png').convert('RGBA'); q=al
            else: print('manque',n); continue
        im=im.crop((0,0,im.width,im.width*h//l)); im=im.resize((l,h),0) if im.width!=l else im; a=rgba(im)
        g='objet' if p else 'bloc'
        if n.startswith('water') and n!='waterlily': pl[p].paste(img(eau(im,t)),(x,y)); continue
        if ns.startswith('!'): m=(a[...,:3]*a[...,3:]).sum((0,1))/max(a[...,3].sum(),1); a[...,:3]=a[...,:3]*a[...,3:]+m*.45*(1-a[...,3:]); a[...,3]=1
        gris=n in TEINTES
        if gris:
            l0=lum(a[...,:3]); w=a[...,3]>.4; mo=l0[w].mean(); k={'grass_top':.72,'grass_side_overlay':.7,'leaves_opaque':.55,'leaves_spruce_opaque':.55}.get(n,.55 if ns.startswith('!') else .66); l0=np.clip(k+(l0-mo)*min(1.5,.115/(l0[w].std()+1e-3)),.12,1); a[...,:3]=l0[...,None]
        if n.startswith('pumpkin_face') or n in('pumpkin_jack',):
            c=masque(CREUX); on=any(k in n for k in('_on','lit','jack')); base=a.copy(); so,_=src(0,'pumpkin_side'); base=rgba(so) if so else base; base[c,:3]=hx('ffd75a') if on else hx('4a2410'); base[c,3]=1; h2=np.roll(c,1,0)&~c; base[h2,:3]*=.75; a=base
        elif n.startswith('glazed_terracotta_'):
            C={'white':'eceef2','orange':'f08c2c','magenta':'c452b8','light_blue':'5cb8e8','yellow':'f6c93a','lime':'8ccc34','pink':'f29bb8','gray':'5c6470','silver':'a4a8a8','cyan':'2a9aa4','purple':'8a48bc','blue':'4452b4','brown':'8a5c38','green':'64882c','red':'c43c34','black':'2c2a34'}; k=n[18:]; b=hx(C[k]); r=np.random.RandomState(zlib.crc32((k+t['cle']).encode())); q8=r.randint(0,4,(8,8)); q8=np.maximum(q8,q8.T); m=np.block([[q8,q8[:,::-1]],[q8[::-1],q8[::-1,::-1]]]); pal=[b,b*.62,np.minimum(1,b*.55+.45),hx('fff3e2') if lum(b)<.6 else hx('3a2c44')]; a=np.ones((16,16,4)); a[...,:3]=np.array(pal)[m]; pa=masque(PATTE); a[pa[::1]&(m!=3),:3]=np.minimum(1,b*.35+.62)
        elif n in('workbench_front','workbench_side') : a=a.copy(); k=rgba(img(dessin(RENARD,P_R)).resize((8,8),0)); z=k[...,3]>.5; a[5:13,4:12][z]=k[z] if n.endswith('front') else a[5:13,4:12][z]
        o=a if gris else rgba(TR(a,n,g))
        if gris and f is bd: q=np.round(a[...,0]*6)/6; o[...,:3]=q[...,None]; k=contour(a) if a[...,3].min()<.5 else np.zeros((16,16),bool); o[k,:3]*=.3
        if gris and f is neon: l0=a[...,0]; o[...,:3]=np.where(l0>l0.mean()+.05,np.minimum(1,l0*1.35),l0*.42)[...,None]
        if gris and f is froid and n!='grass_top': fz=froid(a.copy(),n,'bloc'); k=(fz[...,2]>.95)&(fz[...,0]>.7); o[k]=fz[k]
        pl[p].paste(img(o),(x,y))
    for (p,x,y),d in EXTRA.items(): a=d(); a=a if a.shape[:2]==(16,16) else np.pad(a,((0,16-a.shape[0]),(0,16-a.shape[1]),(0,0))); pl[p].paste(TR(a,'x','objet' if p else 'bloc'),(x,y))
    so,_=src(1,'clock_00'); pl[1].paste(TR(rgba(so),'clock','objet'),(96,64)) if so else 0
    so=anneau(Image.open(A+'item/compass.png').convert('RGBA'),1) if os.path.exists(A+'item/compass.png') else src(1,'compass_00')[0]; so and pl[1].paste(TR(rgba(so),'compass','objet'),(96,48))
    for (x,y),q in {(208,32):'fishing_rod_cast',(160,160):'quartz'}.items():
        so,_=src(1,q); so and pl[1].paste(TR(rgba(so),q,'objet'),(x,y))
    G['res/items.png']=(pl[1],None); G['res/terrain.png']=(pl[0],None)
    red=lambda im,k:im.resize((max(1,im.width>>k),max(1,im.height>>k)),Image.BOX)
    def mip(im,k): # moyenne par case, sans baver d'une case sur l'autre (tailles multiples de 2)
        a=rgba(im); 
        for _ in range(k): H,L=a.shape[:2]; b=a.reshape(H//2,2,L//2,2,4); w=b[...,3:]; s=w.sum((1,3)); c=(b[...,:3]*w).sum((1,3))/np.maximum(s,1e-6); c=np.where(s>0,c,b[...,:3].mean((1,3))); a=np.concatenate([c,s/4],-1)
        return img(a)
    G['res/terrainMipMapLevel2.png']=(mip(pl[0],1),None); G['res/terrainMipMapLevel3.png']=(mip(pl[0],2),None)
    for n,q,nb,l,d in ANIM:
        b=n.split('/')[1]; dos='item/' if n[0]=='i' else 'block/'
        if os.path.exists(A+dos+q+'.png'): im=Image.open(A+dos+q+'.png').convert('RGBA')
        elif q=='compass':
            F_=[Image.open(A+f'item/compass_{i:02d}.png').convert('RGBA') for i in range(32)]; im=Image.new('RGBA',(16,512)); [im.paste(z,(0,16*i)) for i,z in enumerate(F_)]
        im=anneau(im,nb); im=im.resize((l,l*nb),0) if im.width!=l else im
        o=img(eau(im,t,1 if 'cauldron' in b else .72)) if 'water' in b else TR(rgba(im),b,'objet' if n[0]=='i' else 'anim')
        G[f'res/textures/{n}.png']=(o,'' if b.startswith(('fire','portal','clock','compass')) else ''.join(f'{i}*{d},' for i in range(nb)))
        if b in('water','water_flow','lava','lava_flow'): G[f'res/textures/{n}MipMapLevel2.png']=(mip(o,1),None); G[f'res/textures/{n}MipMapLevel3.png']=(mip(o,2),None)
    # couleurs selon le climat : le jeu y prend l'herbe (chaud et sec a gauche, froid et humide a droite), les feuilles et l'eau
    Y,X=np.mgrid[:256,:256]/255.; h1=hx(t['herbe']); fr=[hx(c) for c in t['feu']]
    def carte(a,b,c): m=a*(1-X[...,None])+b*X[...,None]; m=m*(1-Y[...,None]*.35)+c*Y[...,None]*.35; return img(np.dstack([m,np.ones((256,256))]))
    G['res/misc/grasscolor.png']=(carte(np.minimum(1,h1*1.08),h1*.93,np.minimum(1,h1*.7+fr[1]*.3)),None)
    G['res/misc/foliagecolor.png']=(carte(fr[0],fr[1],fr[3]),None)
    G['res/misc/watercolor.png']=(Image.new('RGBA',(256,256),(255,255,255,255)),None)
    for i in range(10): G[f'res/textures/destroy_stage_{i}.png']=(Image.open(A+f'block/destroy_stage_{i}.png').convert('RGBA'),None)
    for fi,ns in SEULES:
        n=fi[4:]+'.png'; s=TAILLES.get(n)
        if not s: continue
        for q in ns.split('|'):
            if not os.path.exists(A+q+'.png'): continue
            im=Image.open(A+q+'.png').convert('RGBA')
            if im.width%s[0] or im.width<s[0]: break
            k=im.width//s[0]; im=im.resize((s[0],im.height//k),0) if k>1 else im
            if im.height>s[1] and rgba(im)[s[1]:,:,3].max()>.03: break
            c=Image.new('RGBA',s); c.paste(im.crop((0,0,s[0],min(s[1],im.height))),(0,0)); a=rgba(c); z='objet' if 'armor' in n else 'bete'
            G[n]=((c if 'environment/rain' in n or 'pumpkinblur' in n else TR(a,n,z)),None); break
    return G,pl
def couleurs(t):
    c={}; fe=t['feu']; H=t['herbe']; q=lambda s,k:''.join('%02x'%int(min(255,max(0,int(s[i:i+2],16)*k))) for i in(0,2,4))
    c.update(Foliage_Evergreen=fe[2],Foliage_Birch=fe[1],Foliage_Default=fe[0],Foliage_Mesa=fe[3],Foliage_Swampland=fe[4],Grass_Common=H,Grass_Mesa=q(H,.95),Grass_Swamp1=q(H,.72),Grass_Swamp2=q(H,.85),Tile_WaterLily=fe[0],Tile_StemMin=fe[0],Tile_StemMax=fe[1])
    B='Ocean Plains Desert ExtremeHills Forest Taiga Swampland River Hell FrozenOcean FrozenRiver IcePlains IceMountains MushroomIsland MushroomIslandShore Beach DesertHills ForestHills TaigaHills ExtremeHillsEdge Jungle JungleHills JungleEdge DeepOcean StoneBeach ColdBeach BirchForest BirchForestHills RoofedForest ColdTaiga ColdTaigaHills MegaTaiga MegaTaigaHills ExtremeHillsPlus Savanna SavannaPlateau Mesa MesaPlateauF MesaPlateau'.split()
    for i,b in enumerate(B): c['Sky_'+b]=q(t['ciel'],1+.05*((i%5)-2)/2); c['Water_'+b]='ffffff'
    c.update(Sky_Dawn_Dark=t['aube'][0],Sky_Dawn_Bright=t['aube'][1],Default_Fog_Colour=t['brume'],In_Cloud_Base_Colour='ffffff',In_Cloud_Fog_Colour=t['brume'],Under_Water_Clear_Colour=q(t['eau'],.25),Under_Water_Fog_Colour=q(t['eau'],.9),Particle_DripWater=t['eau'],Cauldron_Water=t['eau'],Material_Grass=H,Material_Plant=fe[0],Material_Water=t['eau'])
    return U(1)+U(len(c))+b''.join(S(k)+bytes.fromhex('00'+v) for k,v in c.items())
# ---- petite scene en relief pour l'apercu
def scene(t,pl,L=290,H=144):
    CASE={n:(x,y) for p,x,y,l,h,n,_ in CASES if p==0}; tn=lambda im,c:img(rgba(im)*np.array(list(hx(c))+[1]))
    def tu(n): x,y=CASE[n]; return pl[0].crop((x,y,x+16,y+16))
    g=t['herbe']; fe=t['feu']; gs=tu('grass_side'); gs=Image.alpha_composite(gs,tn(tu('grass_side_overlay'),g)); lv=lambda n,c:Image.alpha_composite(Image.new('RGBA',(16,16),tuple(int(v*110) for v in hx(c))+(255,)),tn(tu(n),c))
    w=img(eau(Image.open(A+'block/water_still.png').convert('RGBA').crop((0,0,16,16)),t,1)); B={'g':(tn(tu('grass_top'),g),gs),'d':(tu('dirt'),)*2,'s':(tu('stone'),)*2,'l':(tu('log_oak_top'),tu('log_oak')),'f':(lv('leaves',fe[0]),)*2,'h':(lv('leaves_birch',fe[1]),)*2,'p':(tu('planks_oak'),)*2,'b':(tu('stonebrick'),)*2,'w':(w,w),'c':(tu('pumpkin_top'),tu('pumpkin_face_off')),'k':(tu('bookshelf'),tu('bookshelf')),'o':(tu('diamond_ore'),)*2,'i':(tu('gold_ore'),)*2,'t':(tu('workbench_top'),tu('workbench_front')),'v':(tu('brick'),)*2,'G':(tu('glowstone'),)*2,'W':(tu('wool_colored_red'),)*2}
    M={}; r=random.Random(t['id'])
    N=10
    for x in range(N+3):
        for z in range(N):
            ht=1+(x+z<5)+(x<3 and z<2)
            for y in range(ht): M[x,y,z]='g' if y==ht-1 else r.choice('ssdoi')
    for x in range(6,9):
        for z in range(6,11): M[x,0,z]='w'
    def arbre(x,z,f,y0):
        for y in range(3): M[x,y0+y,z]='l'
        for dx in(-1,0,1):
            for dz in(-1,0,1):
                for dy in(2,3):
                    if (dx or dz or dy==3) : M.setdefault((x+dx,y0+dy,z+dz),f)
        M[x,y0+4,z]=f
    arbre(4,2,'f',1); arbre(9,3,'h',1)
    for x in range(1,4):
        for z in range(6,9):
            for y in range(1,4):
                if x in(1,3) or z in(6,8) or y==3: M[x,y,z]='v' if y==3 else 'p' if (x,z) not in((1,6),(3,6),(1,8),(3,8)) else 'b'
    M[3,1,9]='c'; M[5,1,7]='t'; M[11,1,6]='k'; M[11,2,6]='G'; M[12,1,8]='W'; M[10,1,9]='c'
    e=5; IM=Image.new('RGBA',(460,300)); px=IM.load(); S2=e*2
    c1=Image.new('RGB',(L,H),tuple(int(v*255) for v in hx(t['ciel'])))
    def pose(q,ox,oy,ma,k):
        q=np.asarray(q); 
        for j in range(ma[1]):
            for i in range(ma[0]): pass
    T1={}
    def faces(b):
        if b in T1: return T1[b]
        hau,cot=(rgba(z) for z in B[b]); im=np.zeros((S2+S2//2+S2//2,2*S2//1,4)); W=S2; 
        for X in range(2*W):
            for Y in range(2*W):
                u=(X+.5)/W-1; v=(Y+.5)/W*2  # losange du haut : largeur 2W, hauteur W
                a=(u+v)/2; c_=(v-u)/2
                if 0<=a<1 and 0<=c_<1: p=hau[int(c_*16),int(a*16)].copy(); s=1
                elif X<W: a=(X+.5)/W; h_=(Y+.5)/W-(.5+a/2); 
                if not(0<=(u+v)/2<1 and 0<=(v-u)/2<1):
                    if X<W: a=(X+.5)/W; h_=(Y+.5)/W-(.5+a/2); s=.8
                    else: a=(X+.5)/W-1; h_=(Y+.5)/W-(1-a/2); s=.6
                    if not 0<=h_<1: continue
                    p=cot[int(h_*16),int(a*16)].copy()
                if Y<im.shape[0]: im[Y,X,:3]=p[:3]*s; im[Y,X,3]=1 if p[3]>.4 else 0
        T1[b]=img(im); return T1[b]
    for (x,y,z),b in sorted(M.items(),key=lambda q:(q[0][0]+q[0][2]+q[0][1],q[0][1])):
        f_=faces(b); IM.alpha_composite(f_,(210+(x-z)*S2,70+(x+z)*S2//2-y*S2))
    bx=IM.getbbox(); IM=IM.crop(bx); c1.paste(IM,((L-IM.width)//2,(H-IM.height)//2+6),IM); return c1.convert('RGBA'),faces('g')
def icone(t,cube):
    im=Image.new('RGBA',(64,64),tuple(int(v*255) for v in hx(t['ciel']))+(255,)); c=cube.crop(cube.getbbox()); k=c.resize((c.width*2,c.height*2),0); im.alpha_composite(k,((64-k.width)//2,8)); r=img(t['f'](dessin(RENARD,P_R),'x','objet')).resize((32,32),0); im.alpha_composite(r,(31,33)); return im
def tailles():  # noms et tailles attendus par le jeu (liste seule)
    for l in open(ICI+'/tailles.txt'):
        n,x,y=l.split(); TAILLES[n]=(int(x),int(y))
def sortir(dst,seul=None):
    tailles()
    for t in THEMES:
        if seul and t['cle']!=seul: continue
        G,pl=fabrique(t); ap,cube=scene(t,pl); ic=icone(t,cube); D=f"{dst}/Fox {t['cle']}"; os.makedirs(D+'/Data',exist_ok=True)
        info=pck([(2,'icon.png',[],png(ic)),(2,'comparison.png',[],png(ap))])
        LO=loc({'IDS_DISPLAY_NAME':t['nom'],'IDS_TP_DESCRIPTION':t['d'],'IDS_X16_X16INFO_DISPLAYNAME':('','')})
        open(D+'/TexturePack.pck','wb').write(pck([(4,'0',[('PACKID',str(t['id'])),('PACKVERSION','0')],b''),(6,'languages.loc',[],LO),(5,'x16/x16Info.pck',[('PACKID','0'),('DATAPATH','x16Data.pck')],info)]))
        open(D+'/Data/x16Data.pck','wb').write(pck([(4,'0',[],b''),(9,'colours.col',[],couleurs(t))]+[(2,n,[('ANIM',a)] if a is not None else [],png(i)) for n,(i,a) in G.items()]))
        open(D+'.txt','w').write(f"00000001\n{t['nom'][0]}\n"); print(t['cle'],len(G),os.path.getsize(D+'/Data/x16Data.pck'))
if __name__=='__main__': sortir(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else None)
