# Ecrit les paquets .pck et .loc du jeu (gros-boutiste).
import struct
U=lambda v: struct.pack('>I',v)
def T(s): b=s.encode('utf-16-be'); return U(len(b)//2)+b+U(0)
def pck(fichiers):
    """fichiers : (type, nom, [(attribut, valeur)], octets)"""
    P=[]
    for _,_,A,_ in fichiers:
        for a,_ in A:
            if a not in P: P.append(a)
    o=U(3)+U(len(P))+b''.join(U(i)+T(p) for i,p in enumerate(P))+U(len(fichiers))
    o+=b''.join(U(len(x))+U(t)+T(n) for t,n,_,x in fichiers)
    for _,_,A,x in fichiers: o+=U(len(A))+b''.join(U(P.index(a))+T(v) for a,v in A)+x
    return o
FR=('fr-FR',); LANGS='cs-CS cs-CZ da-DA da-DK de-DE el-EL el-GR en-EN en-GB es-ES es-MX fi-FI fr-FR it-IT ja-JP ko-KR la-LAS nb-NO nl-NL no-NO pl-PL pt-BR pt-PT ru-RU sk-SK sv-SE sv-SV tr-TR zh-CHT zh-CN zh-HANS zh-HANT'.split()
def S(s): b=s.encode(); return struct.pack('>H',len(b))+b
def loc(cles):
    """cles : {cle: (francais, anglais)}"""
    K=list(cles); corps=[]
    for l in LANGS: corps.append(U(2)+b'\0'+S(l)+U(len(K))+b''.join(S(cles[k][0 if l in FR else 1]) for k in K))
    return U(2)+U(len(LANGS))+b'\0'+U(len(K))+b''.join(S(k) for k in K)+b''.join(S(l)+U(len(c)) for l,c in zip(LANGS,corps))+b''.join(corps)
def png(im,**k):
    import io; f=io.BytesIO(); im.save(f,'PNG',optimize=True,**k); return f.getvalue()
