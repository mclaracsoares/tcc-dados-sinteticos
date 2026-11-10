"""Arquivamento (SEM análise) dos resultados da Regressão Logística, que não consta na metodologia (seção 3.7) e está FORA do trabalho.
Move (não apaga) para results_v3/_arquivo_LR_nao_usar/: JSONs de unidades *__logistic__*, e as tabelas/figuras derivadas antigas que misturavam LR e MLP
(serão regeneradas só com os 4 modelos oficiais). Reexecutar é inofensivo (pula o que já foi movido)."""
import shutil
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
R = RAIZ / "results_v3"; ARQ = R / "_arquivo_LR_nao_usar"
mov = []
def mover(src, rel):
    if src.exists():
        dst = ARQ / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        assert not dst.exists(), dst
        shutil.move(str(src), str(dst)); mov.append(rel)
for f in sorted((R / "unidades").glob("*__logistic__*.json")):
    mover(f, f"unidades/{f.name}")
for f in sorted((R / "adasyn_posproc" / "unidades").glob("*__logistic__*.json")):
    mover(f, f"adasyn_posproc/unidades/{f.name}")
for n in ("resultados_50_25_25_v3.csv", "tabela_consolidada.md", "tabela_final11.md", "tabela_final11_media_dp.csv",
          "tabela_final11_pareada_exploratoria.csv", "tabela_parametros_escolhidos.csv", "tabela_parametros_escolhidos.md",
          "tabela_particao0.csv", "tabela_particao0_great_e_baseline.csv", "tabela_pedido_grid_limiar.csv", "tabela_pedido_limiar_05.csv",
          "tabela_por_particao.csv", "tabela_repeticoes_media_dp.csv", "tabelas_para_analise.md", "tabelas_para_analise.xlsx",
          "adasyn_posproc/adasyn_posproc.md", "adasyn_posproc/adasyn_posproc_media_dp.csv", "adasyn_posproc/adasyn_posproc_por_particao.csv"):
    mover(R / n, n)
for f in sorted((RAIZ / "figures").glob("kappa_teste_11particoes_*.png")):
    mover(f, f"figures/{f.name}")
mover(RAIZ / "tcc_resultados_v3.zip", "tcc_resultados_v3_antigo_com_LR.zip")
(ARQ / "LEIA-ME.txt").write_text("Regressão Logística: DESCARTADA (não consta na metodologia, seção 3.7). Arquivos movidos aqui só por arquivamento; "
                                 "NÃO usar, NÃO citar, sem análise. Também estão aqui as tabelas antigas que misturavam LR e MLP.\n", encoding="utf8")
print(len(mov), "arquivos movidos")
