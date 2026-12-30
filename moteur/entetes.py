# Copie seulement les en-tetes dont le code traduit a besoin. entetes.py dep.txt destination cpp mingw moteur cales
import os,shutil,sys
dep,dst,*R=sys.argv[1:]; P=sorted(zip([os.path.normpath(r)+'/' for r in R],('cpp','mingw','moteur','cales')),key=lambda q:-len(q[0])); n=0
for f in open(dep).read().replace('\\\n',' ').split()[1:]:
    f=os.path.normpath(f)
    for a,b in P:
        if f.startswith(a): d=os.path.join(dst,b,f[len(a):]); os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy(f,d); n+=1; break
print(n,'en-tetes')
