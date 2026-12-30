# Range les fichiers du moteur dans une seule ressource de l'appli. ranger.py dossier sortie
import os,struct,sys,zlib
d,s=sys.argv[1:]; b=b''; F=sorted(os.listdir(d))
for n in F:
    x=open(os.path.join(d,n),'rb').read(); z=zlib.compress(x,9); b+=n.encode().ljust(64,b'\0')+struct.pack('<II',len(x),len(z))+z
open(s,'wb').write(struct.pack('<II',zlib.crc32(b),len(F))+b); print(F)
