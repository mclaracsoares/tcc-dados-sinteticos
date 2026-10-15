"""
TCC - Finalização da Etapa 1 + Etapas 2 e 3 do plano

1. Aplica as decisões de descarte já tomadas:
   - "praticamente vazias" (>=70% faltante): IBS_NASL, KFK_BLOOD
   - baixa relevância (variam muito, não explicam nenhum desfecho, segundo
     o cruzamento entropia x informação mútua): LID_KB, GIPO_K, NA_KB,
     TRENT_S_n, fibr_ter_03, R_AB_2_n, n_r_ecg_p_04, n_r_ecg_p_03, n_p_ecg_p_07
   Sobram 100 das 111 features de entrada.

2. Recodifica pressão arterial = 0 mmHg (S_AD_KBRIG, D_AD_KBRIG, S_AD_ORIT,
   D_AD_ORIT) como faltante -- valor fisiologicamente impossível.

3. Imputa TODOS os faltantes restantes com MICE (IterativeImputer), rodado
   numa única matriz com as 100 colunas padronizadas juntas (contínuas e
   categóricas/ordinais). É assim que o MICE funciona de verdade: cada
   coluna é prevista a partir de TODAS as outras, então separar contínuas
   de categóricas em imputações independentes jogaria fora informação útil
   (ex.: AGE pode ajudar a prever um sintoma categórico faltante, e
   vice-versa). Justificativa de usar MICE uniformemente (em vez de
   KNN nas de baixa ausência e MICE só nas de alta, como cogitado antes):
   o teste da etapa anterior mostrou que KNN falha nas colunas de alta
   ausência -- manter o método mais robusto em todas as colunas evita essa
   inconsistência e simplifica o pipeline.
   Depois da imputação, colunas categóricas/ordinais são arredondadas pro
   inteiro mais próximo e limitadas ao intervalo observado (evita gerar
   categoria inválida, ex.: DLIT_AG = 2.37).

4. Normalização linear (z-score, via StandardScaler) SÓ nas colunas
   contínuas (não-categóricas) -- é a "normalização linear não categórico"
   do plano.

5. "Conversão em categóricos": verificado na documentação oficial do UCI
   (archive.ics.uci.edu/dataset/579) que NENHUMA feature de entrada
   remanescente é nominal com mais de 2 categorias -- toda variável com
   mais de 2 categorias é ORDINAL (tem ordem natural: gravidade, duração,
   contagem de eventos), e toda variável marcada "Nominal" no dataset é,
   na prática, binária (0/1). Ou seja: não existe one-hot encoding
   necessário para nenhuma feature de entrada. Só formalizamos o dtype
   inteiro nessas colunas.
   Exceção/nuance: ZSN_A (insuf. cardíaca crônica na anamnese) é
   "parcialmente ordenada" (duas linhas de gravidade que convergem em 4) --
   tratada aqui como ordinal simples (0..4), uma simplificação comum.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.experimental import enable_iterative_imputer  # noqa: F401
from sklearn.impute import IterativeImputer
from sklearn.preprocessing import StandardScaler

# Usa o arquivo ao lado deste script; no sandbox, aceita o caminho de upload
# somente quando ele realmente aponta para um arquivo.
_SANDBOX_INPUT = Path("/mnt/user-data/uploads/MI.data")
_SANDBOX_OUTDIR = Path("/mnt/user-data/outputs")
_LOCAL_INPUT = Path(__file__).resolve().parent / "MI.data"
INPUT_PATH = _SANDBOX_INPUT if _SANDBOX_INPUT.is_file() else _LOCAL_INPUT
OUT_DIR = _SANDBOX_OUTDIR if _SANDBOX_OUTDIR.exists() else Path(".")
OUT_DIR.mkdir(parents=True, exist_ok=True)

COLUMN_NAMES = [
    "ID", "AGE", "SEX", "INF_ANAM", "STENOK_AN", "FK_STENOK", "IBS_POST", "IBS_NASL",
    "GB", "SIM_GIPERT", "DLIT_AG", "ZSN_A", "nr11", "nr01", "nr02", "nr03", "nr04",
    "nr07", "nr08", "np01", "np04", "np05", "np07", "np08", "np09", "np10",
    "endocr_01", "endocr_02", "endocr_03", "zab_leg_01", "zab_leg_02", "zab_leg_03",
    "zab_leg_04", "zab_leg_06", "S_AD_KBRIG", "D_AD_KBRIG", "S_AD_ORIT", "D_AD_ORIT",
    "O_L_POST", "K_SH_POST", "MP_TP_POST", "SVT_POST", "GT_POST", "FIB_G_POST",
    "ant_im", "lat_im", "inf_im", "post_im", "IM_PG_P", "ritm_ecg_p_01",
    "ritm_ecg_p_02", "ritm_ecg_p_04", "ritm_ecg_p_06", "ritm_ecg_p_07", "ritm_ecg_p_08",
    "n_r_ecg_p_01", "n_r_ecg_p_02", "n_r_ecg_p_03", "n_r_ecg_p_04", "n_r_ecg_p_05",
    "n_r_ecg_p_06", "n_r_ecg_p_08", "n_r_ecg_p_09", "n_r_ecg_p_10", "n_p_ecg_p_01",
    "n_p_ecg_p_03", "n_p_ecg_p_04", "n_p_ecg_p_05", "n_p_ecg_p_06", "n_p_ecg_p_07",
    "n_p_ecg_p_08", "n_p_ecg_p_09", "n_p_ecg_p_10", "n_p_ecg_p_11", "n_p_ecg_p_12",
    "fibr_ter_01", "fibr_ter_02", "fibr_ter_03", "fibr_ter_05", "fibr_ter_06",
    "fibr_ter_07", "fibr_ter_08", "GIPO_K", "K_BLOOD", "GIPER_Na", "Na_BLOOD",
    "ALT_BLOOD", "AST_BLOOD", "KFK_BLOOD", "L_BLOOD", "ROE", "TIME_B_S", "R_AB_1_n",
    "R_AB_2_n", "R_AB_3_n", "NA_KB", "NOT_NA_KB", "LID_KB", "NITR_S", "NA_R_1_n",
    "NA_R_2_n", "NA_R_3_n", "NOT_NA_1_n", "NOT_NA_2_n", "NOT_NA_3_n", "LID_S_n",
    "B_BLOK_S_n", "ANT_CA_S_n", "GEPAR_S_n", "ASP_S_n", "TIKL_S_n", "TRENT_S_n",
    "FIBR_PREDS", "PREDS_TAH", "JELUD_TAH", "FIBR_JELUD", "A_V_BLOK", "OTEK_LANC",
    "RAZRIV", "DRESSLER", "ZSN", "REC_IM", "P_IM_STEN", "LET_IS",
]
OUTCOME_COLS = COLUMN_NAMES[112:124]
FEATURE_COLS = COLUMN_NAMES[1:112]
CONTINUOUS_COLS = [
    "AGE", "S_AD_KBRIG", "D_AD_KBRIG", "S_AD_ORIT", "D_AD_ORIT",
    "K_BLOOD", "Na_BLOOD", "ALT_BLOOD", "AST_BLOOD", "KFK_BLOOD", "L_BLOOD", "ROE",
]

DISCARTE_QUASE_VAZIAS = ["IBS_NASL", "KFK_BLOOD"]
DISCARTE_BAIXA_RELEVANCIA = [
    "LID_KB", "GIPO_K", "NA_KB", "TRENT_S_n", "fibr_ter_03",
    "R_AB_2_n", "n_r_ecg_p_04", "n_r_ecg_p_03", "n_p_ecg_p_07",
]
DISCARTE_TOTAL = DISCARTE_QUASE_VAZIAS + DISCARTE_BAIXA_RELEVANCIA
BP_COLS = ["S_AD_KBRIG", "D_AD_KBRIG", "S_AD_ORIT", "D_AD_ORIT"]

df = pd.read_csv(INPUT_PATH, header=None, names=COLUMN_NAMES, na_values="?")
for c in COLUMN_NAMES:
    df[c] = pd.to_numeric(df[c], errors="coerce")

print(f"Descartando {len(DISCARTE_TOTAL)} colunas: {DISCARTE_TOTAL}")
kept_features = [c for c in FEATURE_COLS if c not in DISCARTE_TOTAL]
print(f"Restam {len(kept_features)} features de entrada (de 111 originais)")

# ---------------------------------------------------------------------------
# Recodifica pressão arterial = 0 como faltante
# ---------------------------------------------------------------------------
n_zeros_antes = {c: int((df[c] == 0).sum()) for c in BP_COLS}
for c in BP_COLS:
    df[c] = df[c].replace(0, np.nan)
print(f"\nZeros recodificados como faltante (pressão arterial): {n_zeros_antes}")

CONTINUOUS_KEPT = [c for c in CONTINUOUS_COLS if c in kept_features]
CATEG_KEPT = [c for c in kept_features if c not in CONTINUOUS_KEPT]
print(f"\n{len(CONTINUOUS_KEPT)} colunas contínuas mantidas: {CONTINUOUS_KEPT}")
print(f"{len(CATEG_KEPT)} colunas categóricas/ordinais/binárias mantidas")

pct_faltante_pos_recod = (df[kept_features].isna().sum() / len(df) * 100).round(2)
print("\nColunas com >=30% de ausência após recodificação (vão se beneficiar mais do MICE):")
print(pct_faltante_pos_recod[pct_faltante_pos_recod >= 30].sort_values(ascending=False))

# ---------------------------------------------------------------------------
# Imputação MICE (IterativeImputer) sobre a matriz padronizada inteira
# ---------------------------------------------------------------------------
X = df[kept_features].copy()
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

imputer = IterativeImputer(random_state=42, max_iter=30, sample_posterior=False)
X_imputed_scaled = imputer.fit_transform(X_scaled)

X_imputed = pd.DataFrame(
    scaler.inverse_transform(X_imputed_scaled), columns=kept_features, index=df.index
)

# Categóricas/ordinais: arredonda pro inteiro mais próximo e limita ao intervalo observado
for c in CATEG_KEPT:
    obs_min, obs_max = df[c].min(), df[c].max()
    X_imputed[c] = X_imputed[c].round().clip(lower=obs_min, upper=obs_max).astype(int)

# Contínuas: só garante que não geramos valores fisiologicamente impossíveis
# (ex.: contagem de leucócitos negativa) -- limita ao intervalo observado
for c in CONTINUOUS_KEPT:
    obs_min, obs_max = df[c].min(), df[c].max()
    X_imputed[c] = X_imputed[c].clip(lower=obs_min, upper=obs_max)

print(f"\nFaltantes após imputação: {X_imputed.isna().sum().sum()} (esperado: 0)")

# ---------------------------------------------------------------------------
# Normalização linear (z-score) só das colunas contínuas
# ---------------------------------------------------------------------------
scaler_final = StandardScaler()
X_final = X_imputed.copy()
X_final[CONTINUOUS_KEPT] = scaler_final.fit_transform(X_imputed[CONTINUOUS_KEPT])

print("\nConferência pós-normalização (média ~0, desvio-padrão ~1) nas contínuas:")
print(X_final[CONTINUOUS_KEPT].agg(["mean", "std"]).round(3))

# ---------------------------------------------------------------------------
# Monta base final: ID + features tratadas (imputadas, categóricas com dtype
# inteiro, contínuas normalizadas) + os 12 desfechos originais (sem alteração)
# ---------------------------------------------------------------------------
base_final = pd.concat([df[["ID"]], X_final, df[OUTCOME_COLS]], axis=1)
base_final.to_csv(OUT_DIR / "base_tratada_normalizada.csv", index=False)

print(f"\nBase final: {base_final.shape[0]} linhas x {base_final.shape[1]} colunas")
print(f"({len(kept_features)} features tratadas + ID + 12 desfechos)")
print("\nArquivo salvo: base_tratada_normalizada.csv")