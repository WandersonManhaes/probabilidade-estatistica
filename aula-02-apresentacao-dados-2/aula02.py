"""Aula 2 - Apresentação de dados: classes, histogramas e ramo e folhas: confere os exemplos e as questões e gera as figuras."""

import math
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as Fr
from itertools import accumulate
from pathlib import Path

import matplotlib.pyplot as plt


def confere(nome, obtido, esperado=True):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) <= 1e-9 * max(1, abs(esperado))
    else:
        ok = obtido == esperado
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def pct(parte, total, casas=1):
    """Porcentagem arredondada pela regra da Aula 1 (5 arredonda para cima)."""
    exato = Decimal(100 * parte) / Decimal(total)
    return float(exato.quantize(Decimal(1).scaleb(-casas), ROUND_HALF_UP))


def agrupa(dados, limites):
    """Frequência de cada classe [limites[i], limites[i+1])."""
    n = [sum(a <= x < b for x in dados) for a, b in zip(limites, limites[1:])]
    assert sum(n) == len(dados), "há dado fora das classes"
    return n


def ogiva(x, limites, freq):
    """Proporção estimada de dados menores que x, por interpolação."""
    ac = Fr(0)
    for a, b, k in zip(limites, limites[1:], freq):
        if x < b:
            return ac + (Fr(x) - a) / (Fr(b) - a) * Fr(k, sum(freq))
        ac += Fr(k, sum(freq))
    return ac


def inversa(p, limites, freq):
    """Valor abaixo do qual está a proporção p, por interpolação."""
    ac = Fr(0)
    for a, b, k in zip(limites, limites[1:], freq):
        f = Fr(k, sum(freq))
        if ac + f >= p:
            return a + (p - ac) / f * (b - a)
        ac += f


def ramos(dados):
    """Ramo e folhas de números inteiros."""
    return {r: [x % 10 for x in sorted(dados) if x // 10 == r] for r in range(min(dados) // 10, max(dados) // 10 + 1)}


# Dados fictícios: tempo de casa à escola, em minutos
T = [5, 7, 8, 9, 10, 11, 12, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 21, 22, 22,
     23, 25, 25, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 40, 42, 45, 47, 52, 55, 63]
L = list(range(0, 80, 10))
n = agrupa(T, L)

print("--- Teoria e exemplos ---")
confere("amplitude total", (len(T), max(T) - min(T)), (40, 58))
confere("número de classes", (round(math.sqrt(40), 1), round(1 + math.log2(40), 1)), (6.3, 6.3))
confere("n_i", n, [4, 12, 10, 7, 4, 2, 1])
confere("%", [pct(k, 40) for k in n], [10.0, 30.0, 25.0, 17.5, 10.0, 5.0, 2.5])
confere("% acumulada", [pct(k, 40) for k in accumulate(n)], [10.0, 40.0, 65.0, 82.5, 92.5, 97.5, 100.0])
alt = [0] + n + [0]
confere("Proposição 2", sum(10 * Fr(a + b, 2) for a, b in zip(alt, alt[1:])), 10 * sum(n))
for r, f in ramos(T).items():
    print(f"  {r} | {' '.join(map(str, f))}")
confere("ramo e folhas tem a forma do histograma", [len(f) for f in ramos(T).values()], n)
confere("1", (round((47.8 - 12.3) / 6, 1), 12 + 6 * 6 > 47.8), (5.9, True))
confere("3", (sum(t < 30 for t in T), sum(t >= 40 for t in T)), (26, 7))
confere("4", Fr(10, 40) / 10, Fr(25, 1000))
confere("5", [Fr(k, 100) / h for k, h in ((40, 1), (25, 1), (20, 2), (15, 5))], [Fr(40, 100), Fr(1, 4), Fr(1, 10), Fr(3, 100)])
confere("6", (float(100 * ogiva(35, L, n)), sum(t < 35 for t in T)), (73.75, 30))
confere("7", round(float(inversa(Fr(80, 100), L, n)), 1), 38.6)
A, B = [42, 48, 55, 59, 61, 64, 66, 70, 73, 81], [35, 40, 51, 62, 72, 75, 77, 80, 84, 91]
confere("8", (len(A), len(B), sum(x >= 70 for x in A), sum(x >= 70 for x in B)), (10, 10, 3, 6))
confere("8, folhas", (ramos(A)[6], ramos(B)[7]), ([1, 4, 6], [2, 5, 7]))
confere("9", (Fr(200 - 160, 160), Fr(160 - 200, 200)), (Fr(1, 4), Fr(-1, 5)))

print("\n--- Questões ---")
confere("4", round(5 * 0.04, 2), 0.2)
Q = [243, 251, 258, 260, 264, 269, 272, 275, 279, 280, 281, 283, 286, 288, 290, 294, 297, 301, 305, 308, 312, 319, 324, 336]
LQ = list(range(240, 350, 20))  # em décimos de grau
nq = agrupa(Q, LQ)
confere("5", (len(Q), nq, [pct(k, 24) for k in nq]), (24, [3, 6, 8, 5, 2], [12.5, 25.0, 33.3, 20.8, 8.3]))
confere("5, acumuladas", ([*accumulate(nq)], [pct(k, 24) for k in accumulate(nq)]), ([3, 9, 17, 22, 24], [12.5, 37.5, 70.8, 91.7, 100.0]))
confere("6", ramos(Q), {24: [3], 25: [1, 8], 26: [0, 4, 9], 27: [2, 5, 9], 28: [0, 1, 3, 6, 8], 29: [0, 4, 7], 30: [1, 5, 8], 31: [2, 9], 32: [4], 33: [6]})
confere("7", (round(float(100 * ogiva(290, LQ, nq)), 1), pct(sum(x < 290 for x in Q), 24), inversa(Fr(1, 4), LQ, nq)), (54.2, 58.3, 270))
confere("8", [Fr(k, 80) / h for k, h in ((16, 2), (24, 3), (20, 5), (20, 10))], [Fr(1, 10), Fr(1, 10), Fr(1, 20), Fr(1, 40)])
confere("9", (Fr(300, 250) - 1, Fr(270, 300) - 1, Fr(270, 250) - 1), (Fr(1, 5), Fr(-1, 10), Fr(2, 25)))
confere("11", all((h1 * d1 + h2 * d2) / Fr(h1 + h2) - Fr(d1 + d2, 2) == Fr((h1 - h2) * (d1 - d2), 2 * (h1 + h2))
                  for h1 in range(1, 6) for h2 in range(1, 6) for d1 in range(6) for d2 in range(6)))

AZUL, VERM = "tab:blue", "tab:red"


def histo(ax, limites, alturas, **kw):
    ax.bar(limites[:-1], alturas, width=[b - a for a, b in zip(limites, limites[1:])], align="edge", ec="white", **{"color": AZUL, **kw})


fig1, eixos = plt.subplots(1, 3, figsize=(14, 4))
for ax, h, texto in zip(eixos, (2, 10, 35), ("2 min: só ruído", "10 min: a forma aparece", "35 min: a forma se perde")):
    lim = list(range(0, 70 + (h > 30), h)) + ([70] if h < 30 else [])
    lim = sorted(set(lim))
    histo(ax, lim, agrupa(T, lim))
    ax.set(title=f"Classes de {texto}", xlabel="tempo (min)", xlim=(0, 70))
eixos[0].set_ylabel("número de alunos")
fig1.tight_layout()

LD = [0, 10, 20, 30, 40, 70]
nd = agrupa(T, LD)
confere("figura 2", (nd, round(100 * 7 / 40 / 30, 2)), ([4, 12, 10, 7, 7], 0.58))
fig2, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.3))
histo(a1, LD, nd, color=[AZUL] * 4 + [VERM])
a1.set(title="Errado: altura = frequência", ylabel="número de alunos", xlabel="tempo (min)")
histo(a2, LD, [100 * k / 40 / (b - a) for k, a, b in zip(nd, LD, LD[1:])], color=[AZUL] * 4 + [VERM])
a2.set(title="Certo: altura = densidade", ylabel="% dos alunos por minuto", xlabel="tempo (min)")
a2.text(55, 0.7, "área = 17,5%", ha="center", color=VERM, fontsize=11)
fig2.tight_layout()

fig3, (b1, b2) = plt.subplots(1, 2, figsize=(12, 4.5))
histo(b1, L, n, alpha=0.6)
b1.plot(range(-5, 80, 10), alt, "o-", color=VERM, lw=2)
b1.set(title="Histograma e polígono de frequências", xlabel="tempo (min)", ylabel="número de alunos", xticks=range(0, 80, 10))
b2.plot(L, [0] + [100 * k / 40 for k in accumulate(n)], "o-", color=VERM, lw=2)
b2.plot([0, 35, 35], [73.75, 73.75, 0], ls=":", color="black")
b2.text(1, 76, "73,75% abaixo de 35 min", fontsize=10)
b2.set(title="Ogiva", xlabel="tempo (min)", ylabel="% acumulada", xlim=(0, 70), ylim=(0, 105), xticks=range(0, 80, 10))
fig3.tight_layout()

consumo = [62, 118, 141, 138, 132, 125, 74, 127, 135, 142, 139, 88]
fig4, ax = plt.subplots(figsize=(10, 4))
ax.plot(range(12), consumo, "o-", color=AZUL, lw=2)
ax.set_xticks(range(12), "jan fev mar abr mai jun jul ago set out nov dez".split())
ax.set(ylabel="consumo (m³)", ylim=(0, 160), title="Consumo mensal de água (dados fictícios)")
for m, t in ((0, "férias"), (6, "recesso"), (11, "férias")):
    ax.annotate(t, (m, consumo[m]), xytext=(0, -16), textcoords="offset points", ha="center", fontsize=10, color=VERM)
fig4.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
