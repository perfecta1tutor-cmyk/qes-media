import sys, importlib
from kit import *
for m in sys.argv[1].split(","): importlib.import_module(m)
SH.sort(key=lambda x: x[0]); a = sys.argv[2:]
sheet([float(x) for x in a[1:]], a[0])
