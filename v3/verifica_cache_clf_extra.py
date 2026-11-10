"""Confere que os conjuntos sintéticos de todas as partições/configs/prevalências estão em cache (nada é regerado)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_5025 as R
falta, ok = [], 0
for m, cl in R.METODOS.items():
    if m in ("real", "adasyn"):
        continue
    for p in range(11):
        g = cl.__new__(cl); g.p = p
        for gp in cl.grade:
            for prev in cl.prevalencias:
                a = g._arq(gp, prev)
                (ok := ok + 1) if a.exists() else falta.append(a.name)
print("em cache:", ok - len(falta), "de", ok, "| faltando:", falta)
