# Fabrique les packs et les range dans appli/packs.bin
import os,sys,struct,zlib,shutil
ICI=os.path.dirname(os.path.abspath(__file__)); DST=os.path.abspath(sys.argv[1]); sys.path.insert(0,ICI); os.chdir(ICI); import textures,skins
D=ICI+'/sortie'; os.makedirs(D,exist_ok=True); textures.sortir(D); skins.sortir(D); F=[]
for r,_,f in sorted(os.walk(D)):
    for n in sorted(f): p=os.path.join(r,n); F.append((os.path.relpath(p,D),open(p,'rb').read()))
b=b''.join(struct.pack('<II',len(n.encode()),len(x))+n.encode()+x for n,x in F); open(DST,'wb').write(struct.pack('<II',zlib.crc32(b),len(F))+b); print(len(F),len(b))
