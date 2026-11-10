"""Segundo smoke do GReaT (partição 0, classe 1, 21 positivos do treino), regra fixada em 19/10:
  etapa 1: 30 épocas, amostragem padrão, 60 linhas; critério: linhas válidas >= 50%;
  etapa 2 (se falhar): 100 épocas, amostragem padrão;
  etapa 3 (se falhar): 100 épocas, guided_sampling=True; se ainda falhar, PARAR e reportar.
Linha válida = as 100 colunas presentes e numéricas (sem NaN). Nomes de coluna c1..c100 (desvio registrado).
Grava results_v3/great_smoke2.json a cada etapa. Não usa validação nem teste. Classe 0 NÃO é rodada aqui.
Uso: python v3/great_smoke2.py
"""
import json, os, shutil, sys, time
from pathlib import Path

os.environ.setdefault("LOKY_MAX_CPU_COUNT", "2")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd
import torch

import run_5025 as R

OUT = R.OUT / "great_smoke2.json"
TREINO = R.OUT / "_great_smoke2_trainer"
LLM, BATCH, PREC, N_AMOSTRAS, LIMITE = "distilgpt2", 8, 2, 60, 0.5
MAX_LEN = 700          # medido: máx. 600 tokens por linha com c1..c100

assert not OUT.exists(), "great_smoke2.json já existe: não sobrescrever"
assert torch.cuda.is_available(), "GPU indisponível"
X, y, feats = R.carregar()
tr, va, te = R.particionar(X, y, 0)
dic = pd.read_csv(R.OUT / "dicionario_colunas_great.csv").set_index("nome_original")["codigo"]
df = pd.DataFrame(X[tr], columns=feats)[y[tr] == 1].reset_index(drop=True).rename(columns=dic.to_dict())
cols = list(df.columns)
assert len(df) == 21 and len(cols) == 100, (len(df), len(cols))

from be_great import GReaT
res = dict(protocolo="classe 1, partição 0; critério >= 50% de linhas válidas; ver docstring", llm=LLM,
           batch_size=BATCH, float_precision=PREC, max_length_amostragem=MAX_LEN, n_linhas_treino=len(df),
           n_amostras=N_AMOSTRAS, versoes=R.VERSOES, hash_script=R.HASH_SCRIPT, etapas=[], conclusao=None)


def salvar():
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")


def etapa(epocas, guiada):
    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
    torch.manual_seed(R.SEED0); np.random.seed(R.SEED0)
    g = GReaT(llm=LLM, batch_size=BATCH, epochs=epocas, float_precision=PREC,
              experiment_dir=str(TREINO), save_strategy="no", report_to=[])
    t0 = time.time(); g.fit(df); t_fit = time.time() - t0
    t0 = time.time()
    torch.manual_seed(R.SEED0 + 1); np.random.seed(R.SEED0 + 1)
    amostra = g.sample(N_AMOSTRAS, k=30, max_length=MAX_LEN, device="cuda", guided_sampling=guiada)
    t_amo = time.time() - t0
    num = amostra.reindex(columns=cols).apply(pd.to_numeric, errors="coerce")
    validas = int(((num.notna().all(axis=1)) & (len(amostra) > 0)).sum())
    e = dict(epocas=epocas, guided_sampling=guiada, tempo_treino_s=round(t_fit, 1), tempo_amostragem_s=round(t_amo, 1),
             vram_pico_torch_mb=int(torch.cuda.max_memory_allocated() / 2**20),
             vram_reservada_pico_mb=int(torch.cuda.max_memory_reserved() / 2**20),
             linhas_retornadas=int(len(amostra)), linhas_validas=validas, de=N_AMOSTRAS,
             taxa_validas=validas / N_AMOSTRAS, passou=validas / N_AMOSTRAS >= LIMITE, memoria=R.memoria_livre())
    res["etapas"].append(e); salvar()
    print(json.dumps(e, ensure_ascii=False), flush=True)
    del g; torch.cuda.empty_cache()
    return e["passou"]


for epocas, guiada in ((30, False), (100, False), (100, True)):
    if etapa(epocas, guiada):
        res["conclusao"] = f"APROVADO na etapa {len(res['etapas'])} ({epocas} épocas, guided={guiada})"
        break
else:
    res["conclusao"] = "REPROVADO nas 3 etapas: PARAR e reportar"
salvar()
shutil.rmtree(TREINO, ignore_errors=True)
print(res["conclusao"])
