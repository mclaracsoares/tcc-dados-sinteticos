"""PrivBayes (DataSynthesizer) e, depois, GReaT. Registrados em run_5025.METODOS por registrar()."""
import json, warnings

import pandas as pd


def registrar(METODOS, Gerador, _Neural, SEED0, NEURAL, OUT, CONTINUAS):

    class PrivBayes(Gerador):
        """PrivBayes via DataSynthesizer (modo correlated attribute). k=1, histogram_bins=20,
        category_threshold=20; epsilon 'inf' = epsilon 0 da biblioteca (sem ruído DP).
        A descrição (rede + distribuições) fica em disco: reiniciar não reajusta."""
        nome = "privbayes"
        grade = [{"epsilon": e, "k": 1} for e in (1, 10, "inf")]
        device = "cpu"

        def ajustar(self, params):
            import os
            os.cpu_count = lambda: 4      # o Pool() da biblioteca abre cpu_count processos (16 esgotou a memória virtual)
            from DataSynthesizer.DataDescriber import DataDescriber
            pasta = OUT / "cache_privbayes"
            pasta.mkdir(parents=True, exist_ok=True)
            eps = 0 if params["epsilon"] == "inf" else params["epsilon"]
            cat = {c: (c not in CONTINUAS) for c in self.feats}
            mods = {}
            for classe in (0, 1):
                tag = f"p{self.p}_eps{params['epsilon']}_k{params['k']}_classe{classe}"
                desc = pasta / f"{tag}.json"
                if not desc.exists():
                    csv = pasta / f"{tag}.csv"
                    self._classe(classe).to_csv(csv, index=False)
                    d = DataDescriber(histogram_bins=20, category_threshold=20)
                    with warnings.catch_warnings():
                        warnings.simplefilter("ignore")
                        d.describe_dataset_in_correlated_attribute_mode(
                            str(csv), k=params["k"], epsilon=eps,
                            attribute_to_is_categorical=cat, seed=SEED0 + self.p + classe)
                    d.save_dataset_description_to_file(str(desc))
                    csv.unlink()
                mods[classe] = desc
            return mods

        def amostrar(self, mod, classe, n, semente):
            from DataSynthesizer.DataGenerator import DataGenerator
            g = DataGenerator()
            g.generate_dataset_in_correlated_attribute_mode(n, str(mod), seed=semente)
            return g.synthetic_dataset[self.feats].astype(float)

    METODOS["privbayes"] = PrivBayes

    class GreatPool(Gerador):
        """GReaT (distilgpt2, nomes c1..c100, float_precision=2, amostragem guiada com separador ', ', temperature 1.0).
        Pools da partição 0 em great_pools/, das demais em great_pools/p{p}/. Usa pools PRÉ-GERADOS (v3/great_pools.py -> results_v3/great_pools/): 829 linhas por classe;
        a prevalência real usa as 21 primeiras linhas positivas (subconjunto do mesmo pool)."""
        nome = "great"
        grade = [{"amostrador": "virgula", "temperatura": 1.0, "float_precision": 2, "max_length": 700}]
        device = "cuda (pool pre-gerado)"

        def ajustar(self, params):
            dic = pd.read_csv(OUT / "dicionario_colunas_great.csv").set_index("codigo")["nome_original"].to_dict()
            pools = {}
            for c in (0, 1):
                d = pd.read_csv(OUT / "great_pools" / ("" if self.p == 0 else f"p{self.p}") / f"pool_classe{c}.csv").rename(columns=dic)[self.feats]
                assert len(d) == 829, (c, len(d))
                pools[c] = d
            return pools

        def amostrar(self, mod, classe, n, semente):
            return mod.iloc[:n].copy()

    METODOS["great"] = GreatPool
