"""Sensibilidade (26/10): ADASYN no cenário C com o MESMO pós-processamento dos outros geradores (categóricas arredondadas e
valores limitados ao intervalo do treino). A versão principal (executada em results_v3/unidades/) NÃO tinha pós-processamento
(exceção entre os métodos). Mesma grade, mesmas partições 0-10, mesmos classificadores e seleções; o run_5025.py (congelado) é só importado.
Saídas em results_v3/adasyn_posproc/ (unidades/ + tabela); nada existente é sobrescrito. Reiniciar pula as unidades feitas."""
import json, sys, time, traceback
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_5025 as R

SAIDA = R.OUT / "adasyn_posproc"
UN = SAIDA / "unidades"
UN.mkdir(parents=True, exist_ok=True)


class AdasynPos(R.Adasyn):
    nome = "adasyn_pos"

    def gerar(self, params, prev):
        Xs, ys = super().gerar(params, prev)
        return R.pos_proc(pd.DataFrame(Xs, columns=self.feats), self.Xtr, self.feats), ys


def main():
    X, y, feats = R.carregar()
    for p in range(11):
        tr, va, te = R.particionar(X, y, p)
        Xtr, ytr, Xva, yva, Xte, yte = X[tr], y[tr], X[va], y[va], X[te], y[te]
        ger = AdasynPos(Xtr, ytr, feats, p)
        for modelo in ("mlp",):      # LR descartada em 29/10 (fora da metodologia)
            f = UN / f"adasyn_pos__C__auto__{modelo}__p{p}.json"
            if f.exists():
                continue
            try:
                r = R.executar_unidade("adasyn_pos", "C", "auto", modelo, p, ger, Xtr, ytr, Xva, yva, Xte, yte)
                f.with_suffix(".tmp").write_text(json.dumps(r, ensure_ascii=False), encoding="utf8")
                f.with_suffix(".tmp").replace(f)
                print("OK", f.stem, r["tempo_s"], "s", flush=True)
            except Exception:
                (SAIDA / (f.stem + "_erro.txt")).write_text(traceback.format_exc(), encoding="utf8")
                print("ERRO", f.stem, flush=True)


def comparar():
    M = ["kappa", "auc", "f1", "sensibilidade", "especificidade", "acuracia"]
    lin = []
    for versao, d, nome in (("principal (sem pós-proc.)", R.UNIDADES, "adasyn"), ("sensibilidade (com pós-proc.)", UN, "adasyn_pos")):
        for f in sorted(d.glob(f"{nome}__C__auto__*__p*.json")):
            r = json.loads(f.read_text(encoding="utf8"))
            for sel in ("grid_limiar", "limiar_05"):
                s = r[sel]
                lin.append(dict(versao=versao, selecao=sel, modelo=r["modelo"], particao=r["particao"],
                                dif_kappa_val_menos_teste=s["dif_kappa_val_menos_teste"], val_kappa=s["val_kappa"],
                                **{f"teste_{m}": s[f"teste_{m}"] for m in M}, limiar=s["limiar"],
                                gen_params=json.dumps(s["gen_params"]), hash_script=r["hash_script"]))
    L = pd.DataFrame(lin)
    L.to_csv(SAIDA / "adasyn_posproc_por_particao.csv", index=False)
    ms = lambda s: f"{s.mean():.3f} ± {s.std(ddof=1):.3f}"
    ag = []
    for k, g in L.groupby(["selecao", "modelo", "versao"]):
        ag.append(dict(selecao=k[0], modelo=k[1], versao=k[2], n_particoes=g.particao.nunique(),
                       kappa_val=ms(g.val_kappa), kappa_teste=ms(g.teste_kappa), n_kappa_teste_pos=int((g.teste_kappa > 0).sum()),
                       auc_teste=ms(g.teste_auc), f1_teste=ms(g.teste_f1), sens_teste=ms(g.teste_sensibilidade),
                       espec_teste=ms(g.teste_especificidade), dif_kappa_val_teste=ms(g.dif_kappa_val_menos_teste)))
    A = pd.DataFrame(ag)
    A.to_csv(SAIDA / "adasyn_posproc_media_dp.csv", index=False)
    c = list(A.columns)
    md = "\n".join(["| " + " | ".join(c) + " |", "|" + "---|" * len(c)] + ["| " + " | ".join(str(v) for v in r) + " |" for r in A.itertuples(index=False)])
    (SAIDA / "adasyn_posproc.md").write_text(
        "# ADASYN (cenário C): versão principal x sensibilidade com pós-processamento — 11 partições\n\n"
        "Média ± desvio (ddof=1) entre as partições 0-10. Principal = executada, sem pós-processamento (categóricas não inteiras, sem corte). "
        "Sensibilidade = categóricas arredondadas e valores limitados ao intervalo do treino (igual aos demais geradores). Mesma grade e seleções. "
        "Sem ranking nem IC (~10 positivos no teste).\n\n" + md + "\n", encoding="utf8")
    print(md)


if __name__ == "__main__":
    t0 = time.time()
    if "--so-comparar" not in sys.argv:
        main()
    comparar()
    print(f"{time.time() - t0:.0f}s")
