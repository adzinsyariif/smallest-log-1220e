from os import getenv as g,listdir as l
from re import*
i,o=[g(f"MAKEFUN_{k}PUT_DIR",f"/{k.lower()}put")for k in("IN","OUT")];n=l(i)[0]
open(f"{o}/{n[:-2]}out","w").write(str(sum(map(int,findall(r"took=(\d{1,30})ms",open(i+"/"+n).read())))))
