import os
from cryptography.fernet import Fernet

f = Fernet(open(os.path.join(os.environ["TEMP"], "chave.key"), "rb").read())
PULAR = {"windows", "program files", "program files (x86)", "programdata", "appdata"}

for d in "CDEFGH":
    for raiz, subs, arqs in os.walk(d + ":\\"):
        subs[:] = [s for s in subs if s.lower() not in PULAR]
        for n in arqs:
            if n.endswith(".vnc"):
                c = os.path.join(raiz, n)
                try:
                    open(c[:-4], "wb").write(f.decrypt(open(c, "rb").read()))
                    os.remove(c)
                except:
                    pass

print("restaurado")
