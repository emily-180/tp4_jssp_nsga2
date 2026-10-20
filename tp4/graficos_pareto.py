
import csv
import json

import matplotlib.pyplot as plt

d = json.load(open("resultados/nsga2_ft06.json"))
frente = [(s["id"], s["makespan"], s["atraso"]) for s in d["frente"]]
pts_frente = {(ms, at) for _, ms, at in frente}
dominadas = [tuple(p) for p in d["avaliados"] if tuple(p) not in pts_frente]

EXEMPLOS = [(57, 123), (60, 95), (63, 91), (65, 65), (68, 69)]


def quem_domina(p):
    cand = [(i, ms, at) for i, ms, at in frente if ms <= p[0] and at <= p[1] and (ms, at) != p]
    return max(cand, key=lambda c: c[1])[0] if cand else None


linhas = [(i, ms, at, "Não") for i, ms, at in frente]
for k, p in enumerate(EXEMPLOS, 1):
    assert p in dominadas, p
    linhas.append((f"D{k}", p[0], p[1], f"Sim, por {quem_domina(p)}"))
linhas.sort(key=lambda l: (l[1], l[2]))
with open("resultados/tabela_dominancia.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Solucao", "Makespan", "Atraso ponderado", "Dominada?"])
    w.writerows(linhas)
for l in linhas:
    print(l)


AZUL, LARANJA, VERDE, CINZA = "#2f6fdb", "#e8590c", "#17803d", "#5f665f"
fig, ax = plt.subplots(figsize=(11, 6.6))
ax.scatter([p[0] for p in dominadas], [p[1] for p in dominadas], s=22, color=AZUL, alpha=0.30,
           label=f"Dominadas ({len(dominadas)} avaliadas pelo NSGA-II)", zorder=2)
ax.scatter([p[0] for p in EXEMPLOS], [p[1] for p in EXEMPLOS], s=70, facecolor="white",
           edgecolor=AZUL, linewidth=2, zorder=3)
for k, p in enumerate(EXEMPLOS, 1):
    ax.annotate(f"D{k}", p, textcoords="offset points", xytext=(7, 5), color=AZUL,
                fontsize=10, fontweight="bold")
xs, ys = [f[1] for f in frente], [f[2] for f in frente]
ax.step(xs, ys, where="post", color=LARANJA, linewidth=1.5, linestyle="--", alpha=0.7, zorder=3)
ax.scatter(xs, ys, s=95, color=LARANJA, edgecolor="white", linewidth=1.5,
           label="Fronteira de Pareto (não dominadas)", zorder=4)
for i, ms, at in frente:
    ax.annotate(i, (ms, at), textcoords="offset points", xytext=(-8, -17), color=LARANJA,
                fontsize=11, fontweight="bold")

ax.scatter([59], [85], s=330, facecolor="none", edgecolor=VERDE, linewidth=2.5, zorder=5,
           label="Solução escolhida (S5)")
ax.set_xlabel("Makespan (objetivo 1, minimizar)", fontsize=12)
ax.set_ylabel("Atraso total ponderado (objetivo 2, minimizar)", fontsize=12)
ax.set_title("ft06: makespan × atraso ponderado (NSGA-II)", fontsize=14, fontweight="bold")
ax.set_xlim(53, 76)
ax.set_ylim(40, 260)
ax.grid(alpha=0.3)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.11), ncol=3, fontsize=10, frameon=False)
fora = sum(1 for p in dominadas if p[0] > 76 or p[1] > 260)
ax.text(0.0, -0.22, f"{fora} soluções dominadas com valores maiores ficaram fora da área do gráfico.",
        transform=ax.transAxes, fontsize=9, color=CINZA)
fig.tight_layout()
fig.savefig("resultados/fronteira_pareto.png", dpi=200)
print("ok")
