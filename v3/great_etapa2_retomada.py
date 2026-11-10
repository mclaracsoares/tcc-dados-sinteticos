"""Etapa 2: testa a retomada do checkpoint. Treina a classe 1 (6 épocas, 3 passos por época, checkpoint por época),
MATA o processo no meio da 4ª época (logo após o checkpoint da 3ª) e reinicia. Esperado: o reinício retoma de
checkpoint-9, termina em 18 passos e leva ~metade do tempo; a época interrompida é refeita (perda <= 1 época).
Grava results_v3/great_retomada_teste.json. Uso: python v3/great_etapa2_retomada.py  (o worker é chamado por ele)"""
import json, shutil, subprocess, sys, time
from pathlib import Path

import great_lib as L
R = L.R
PASTA = R.OUT / "_great_retomada_teste"
SAIDA = R.OUT / "great_retomada_teste.json"
EPOCAS = 6

if len(sys.argv) > 1 and sys.argv[1] == "worker":
    df, *_ = L.dados(classe=1)
    g, tr = L.treinar(df, epocas=EPOCAS, batch_dev=8, accum=1, pasta=PASTA, semente=R.SEED0, checkpoint=True)
    (PASTA / f"worker_{sys.argv[2]}.json").write_text(json.dumps(tr), encoding="utf8")
    sys.exit(0)

assert not SAIDA.exists(), "great_retomada_teste.json já existe"
shutil.rmtree(PASTA, ignore_errors=True); PASTA.mkdir(parents=True)
cmd = lambda n: [sys.executable, str(Path(__file__)), "worker", n]

t0 = time.time(); p1 = subprocess.Popen(cmd("1"))
alvo = PASTA / "checkpoint-9"
while not (alvo / "trainer_state.json").exists() and p1.poll() is None:
    time.sleep(0.2)
assert p1.poll() is None, "o worker terminou antes do checkpoint-9"
time.sleep(2.5)                                           # já dentro da 4ª época
t_kill = time.time() - t0
subprocess.run(["taskkill", "/F", "/T", "/PID", str(p1.pid)], capture_output=True)
p1.wait()
cks_apos_kill = sorted(d.name for d in PASTA.glob("checkpoint-*"))
est = json.loads((alvo / "trainer_state.json").read_text())
ck_info = dict(checkpoints_apos_kill=cks_apos_kill, passo_global_no_checkpoint=est["global_step"],
               epoca_no_checkpoint=est["epoch"])

t1 = time.time(); p2 = subprocess.run(cmd("2")); t_res = time.time() - t1
w2 = json.loads((PASTA / "worker_2.json").read_text())
res = dict(config=dict(classe=1, epocas=EPOCAS, passos_por_epoca=3, batch=8), segundos_ate_o_kill=round(t_kill, 1),
           **ck_info, reinicio=dict(codigo_saida=p2.returncode, tempo_total_processo_s=round(t_res, 1), **w2),
           passou=bool(p2.returncode == 0 and w2["retomou_de"] == "checkpoint-9" and w2["passos_totais"] == 3 * EPOCAS
                       and w2["n_logs"] == 3 * EPOCAS))
SAIDA.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
print(json.dumps(res, ensure_ascii=False, indent=1))
shutil.rmtree(PASTA, ignore_errors=True)                  # checkpoints pesam ~1 GB
sys.exit(0 if res["passou"] else 4)
