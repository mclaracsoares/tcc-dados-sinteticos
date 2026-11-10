"""Piloto VAE (TVAE) e GAN (CTGAN): fold externo 0, SOMENTE treino externo.
Critérios: estabilidade da loss e média/desvio das contínuas (sintético x real do treino).
Não usa o fold de teste nem AUC/F1."""
import sys, time, warnings, json
import numpy as np, pandas as pd, torch, nbformat
from sklearn.model_selection import StratifiedKFold
from sdv.metadata import SingleTableMetadata
from sdv.single_table import TVAESynthesizer, CTGANSynthesizer
warnings.filterwarnings("ignore")
PROJ, OUT = sys.argv[1], sys.argv[2]
nb = nbformat.read(f"{PROJ}/tcc_pipeline.ipynb", 4)
ns = {}
exec(nb.cells[7].source, ns); exec(nb.cells[9].source.split("print(")[0], ns)
COLUMN_NAMES, OUTCOME_COLS, CONTINUOUS_COLS = ns["COLUMN_NAMES"], ns["OUTCOME_COLS"], ns["CONTINUOUS_COLS"]
df = pd.read_csv(f"{PROJ}/data/base_tratada_normalizada.csv")
feat = [c for c in df.columns if c not in ["ID"] + OUTCOME_COLS]
X, y = df[feat].values, df["JELUD_TAH"].astype(int).values
outer = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
tr, te = next(iter(outer.split(X, y)))           # fold 0; 'te' NÃO é usado
Xtr, ytr = pd.DataFrame(X[tr], columns=feat), y[tr]
cont = [c for c in feat if c in CONTINUOUS_COLS]
print("device:", torch.cuda.get_device_name(0), "| fold0 treino:", len(ytr), "pos:", int(ytr.sum()), "| contínuas:", len(cont))

def meta_for(d):
    m = SingleTableMetadata(); m.detect_from_dataframe(d)
    for c in feat: m.update_column(c, sdtype="numerical")
    return m

def run(metodo, classe, batch, epocas, semente=42):
    Xc = Xtr[ytr == classe].reset_index(drop=True)
    torch.manual_seed(semente + classe); np.random.seed(semente + classe)
    m = meta_for(Xc)
    S = (TVAESynthesizer if metodo == "VAE" else CTGANSynthesizer)(m, epochs=epocas, batch_size=batch, cuda=True, verbose=False)
    t0 = time.time(); S.fit(Xc); seg = time.time() - t0
    amostra = S.sample(num_rows=len(Xc))
    L = S.get_loss_values()
    col = "Loss" if "Loss" in L else "Generator Loss"
    v = L[col].values; k = max(1, len(v) // 5); fim = v[-k:]
    d_mean = (amostra[cont].mean() - Xc[cont].mean()).abs().mean()
    d_std = np.abs(np.log((amostra[cont].std() + 1e-9) / (Xc[cont].std() + 1e-9))).mean()
    d_all = (amostra[feat].mean() - Xc[feat].mean()).abs().mean()
    d_allstd = np.abs(np.log((amostra[feat].std() + 1e-9) / (Xc[feat].std() + 1e-9))).mean()
    r = dict(metodo=metodo, classe=classe, n_real=len(Xc), batch=batch, epocas=epocas, tempo_s=round(seg, 1),
             loss_final=round(float(v[-1]), 4), loss_cv_ult20pct=round(float(fim.std() / (abs(fim.mean()) + 1e-9)), 4),
             loss_min=round(float(v.min()), 4), d_media_cont=round(float(d_mean), 4), d_logstd_cont=round(float(d_std), 4),
             d_media_todas=round(float(d_all), 4), d_logstd_todas=round(float(d_allstd), 4))
    r["score_momentos"] = round(r["d_media_cont"] + r["d_logstd_cont"], 4)
    print(r, flush=True); return r

rows = []
print("== fit curto (10 épocas) para medir tempo em cuda ==", flush=True)
run("VAE", 1, 10, 10); run("GAN", 1, 10, 10)
def reg(r):
    rows.append(r); pd.DataFrame(rows).to_csv(f"{OUT}/piloto_gerativos_fold0.csv", index=False)
for metodo in ("VAE", "GAN"):
    reg(run(metodo, 0, 500, 300))                       # classe 0 fixa (definido pela autora)
    for batch in (10, 20):
        for ep in (500, 1000):
            reg(run(metodo, 1, batch, ep))
pd.DataFrame(rows).to_csv(f"{OUT}/piloto_gerativos_fold0.csv", index=False)
