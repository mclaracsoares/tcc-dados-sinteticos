"""Amostrador guiado do GReaT com o MESMO separador do treino.
Motivo (leitura do código do be-great 0.0.14): o treino monta cada linha como "c1 is 0.5, c7 is 1, ..." (separador
", ", great_dataset.py), mas _guided_sample monta o contexto com "; " e para a geração no ";". O contexto na
amostragem fica fora da distribuição de treino. Esta função replica _guided_sample trocando só o separador
("; " -> ", ") e o token de parada (";" -> ","). Extração do valor idêntica à da biblioteca.
"""
import random, re

import pandas as pd
import torch


def guiado_virgula(g, n_amostras, temperatura, max_valor_tokens=30):
    g._resolve_device("cuda")
    g.model.eval()
    tok, dev = g.tokenizer, g.device
    parada = tok.encode(",")[0]
    linhas, brutos = [], []
    for _ in range(n_amostras):
        nomes = list(g.columns); random.shuffle(nomes)
        texto, valores, bruto_l = "", {}, {}
        for f in nomes:
            prompt = f"{texto}{f} is"
            ent = tok(prompt, return_tensors="pt").to(dev)
            with torch.no_grad():
                saida = g.model.generate(ent["input_ids"], max_length=ent["input_ids"].shape[1] + max_valor_tokens,
                                         temperature=temperatura, do_sample=True, pad_token_id=tok.eos_token_id,
                                         eos_token_id=parada)
            bruto = tok.decode(saida[0], skip_special_tokens=True)[len(prompt):].strip()
            bruto_l[f] = bruto[:80]
            cortes = [bruto.find(d) for d in (";", ",", "\n") if bruto.find(d) != -1]
            valor = bruto[:min(cortes)].strip() if cortes else bruto[:30].strip()
            while valor and not (valor[-1].isalnum() or valor[-1] in ".-"):
                valor = valor[:-1]
            m = re.search(r"-?\d+\.?\d*", valor)
            valores[f] = m.group(0) if m else valor
            texto += f"{f} is {valores[f]}, "
        linhas.append({f: valores.get(f, "") for f in g.columns})
        brutos.append(dict(texto_contexto=texto, saida_bruta_por_coluna=bruto_l))
    d = pd.DataFrame(linhas)
    for c in g.columns:
        d[c] = pd.to_numeric(d[c], errors="coerce")
    d.attrs["brutos"] = brutos      # texto bruto gerado (antes da extração numérica), uma entrada por linha
    return d
