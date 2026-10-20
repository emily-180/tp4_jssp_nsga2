import csv
import json
import random

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.callback import Callback
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize

from comum import decodificar, ler_instancia

INSTANCIA = "instancias/ft06.txt"
FATOR_PRAZO = 1.3
SEMENTE_PESOS = 2026
SEMENTE_NSGA = 1
POP, GERACOES = 150, 400


def preparar(caminho):
    rotas, m = ler_instancia(caminho)
    n = len(rotas)
    prazos = [int(FATOR_PRAZO * sum(d for _, d in r)) for r in rotas]
    rng = random.Random(SEMENTE_PESOS)
    pesos = [rng.choice([1, 2, 4]) for _ in range(n)]
    return rotas, m, prazos, pesos


def chaves_para_sequencia(x, n, m):
    ordem = np.argsort(x, kind="stable")
    return [int(i) // m for i in ordem]


def avaliar(rotas, m, prazos, pesos, seq):
    ms, inicio = decodificar(rotas, m, seq)
    termino = [max(inicio[(j, k)] + d for k, d in r) for j, r in enumerate(rotas)]
    atraso = sum(pesos[j] * max(0, termino[j] - prazos[j]) for j in range(len(rotas)))
    return ms, atraso, termino, inicio


class JSSPBiobjetivo(ElementwiseProblem):
    def __init__(self, rotas, m, prazos, pesos):
        self.rotas, self.m, self.prazos, self.pesos = rotas, m, prazos, pesos
        self.n = len(rotas)
        super().__init__(n_var=self.n * m, n_obj=2, xl=0.0, xu=1.0)

    def _evaluate(self, x, out, *args, **kwargs):
        seq = chaves_para_sequencia(x, self.n, self.m)
        ms, atraso, _, _ = avaliar(self.rotas, self.m, self.prazos, self.pesos, seq)
        out["F"] = [ms, atraso]


class Historico(Callback):
    
    def __init__(self):
        super().__init__()
        self.pontos = []

    def notify(self, algorithm):
        for f in algorithm.pop.get("F"):
            self.pontos.append((int(f[0]), int(f[1])))


def nao_dominados(pontos):
    pts = sorted(set(pontos))
    return [p for p in pts
            if not any(q[0] <= p[0] and q[1] <= p[1] and q != p for q in pts)]


def dominador(p, frente):
    for q in frente:
        if q[0] <= p[0] and q[1] <= p[1] and q != p:
            return q
    return None


if __name__ == "__main__":
    rotas, m, prazos, pesos = preparar(INSTANCIA)
    problema = JSSPBiobjetivo(rotas, m, prazos, pesos)
    hist = Historico()
    res = minimize(problema, NSGA2(pop_size=POP, eliminate_duplicates=True),
                   ("n_gen", GERACOES), seed=SEMENTE_NSGA, callback=hist, verbose=False)


    frente_final = {}
    for x, f in zip(res.X, res.F):
        chave = (int(f[0]), int(f[1]))
        frente_final.setdefault(chave, x)
    frente = sorted(frente_final)

   
    solucoes = []
    for i, (ms, at) in enumerate(frente, 1):
        seq = chaves_para_sequencia(frente_final[(ms, at)], problema.n, m)
        _, _, termino, inicio = avaliar(rotas, m, prazos, pesos, seq)
        solucoes.append({"id": f"S{i}", "makespan": ms, "atraso": at, "termino": termino,
                         "atrasados": [j for j in range(problema.n) if termino[j] > prazos[j]],
                         "agenda": {f"J{j}-M{k}": t for (j, k), t in inicio.items()}})

    todos = sorted(set(hist.pontos))
    json.dump({"prazos": prazos, "pesos": pesos, "frente": solucoes, "avaliados": todos},
              open("resultados/nsga2_ft06.json", "w"), indent=1)

    print("Prazos:", prazos)
    print("Pesos: ", pesos)
    print(f"Solucoes distintas avaliadas: {len(todos)}")
    print("Fronteira de Pareto (makespan, atraso ponderado):")
    for s in solucoes:
        print(f"  {s['id']}: {s['makespan']:>3}  {s['atraso']:>4}   jobs atrasados: {s['atrasados']}")
