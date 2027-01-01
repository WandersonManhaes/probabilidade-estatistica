"""Aula 4 - Medidas de dispersão: confere os exemplos e as questões e gera as figuras."""

import statistics
from fractions import Fraction as Fr
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def confere(nome, obtido, esperado=True):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) <= 1e-9 * max(1, abs(esperado))
    else:
        ok = obtido == esperado
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def agrupa(dados, limites):
    """Frequência de cada classe [limites[i], limites[i+1])."""
    n = [sum(a <= x < b for x in dados) for a, b in zip(limites, limites[1:])]
    assert sum(n) == len(dados), "há dado fora das classes"
    return n


def media(dados, pesos=None):
    """Média simples ou ponderada, em fração exata."""
    pesos = pesos or [1] * len(dados)
    return sum(Fr(str(p)) * Fr(str(x)) for p, x in zip(pesos, dados)) / sum(Fr(str(p)) for p in pesos)


def expande(tabela):
    """Lista de dados a partir de {valor: frequência}."""
    return [x for x, k in tabela.items() for _ in range(k)]


def variancia(dados, pesos=None):
    """Média dos quadrados menos o quadrado da média."""
    return media([Fr(str(x)) ** 2 for x in dados], pesos) - media(dados, pesos) ** 2


def dp(dados, pesos=None, casas=2):
    return round(float(variancia(dados, pesos)) ** 0.5, casas)


def dma(dados):
    m = media(dados)
    return sum(abs(x - m) for x in dados) / len(dados)


def reune(n1, m1, v1, n2, m2, v2):
    """Parcelas da variância dentro dos grupos e entre eles."""
    m = media([m1, m2], [n1, n2])
    return media([v1, v2], [n1, n2]), media([(Fr(str(m1)) - m) ** 2, (Fr(str(m2)) - m) ** 2], [n1, n2])


# Dados fictícios: tempo de casa à escola, em minutos
T = [5, 7, 8, 9, 10, 11, 12, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 21, 22, 22,
     23, 25, 25, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 40, 42, 45, 47, 52, 55, 63]
L = list(range(0, 80, 10))
n = agrupa(T, L)

print("--- Teoremas, em 500 sorteios ---")
s = np.random.default_rng(4)
ok = dict.fromkeys(("Teorema 1", "Teorema 2", "Teorema 3", "Questão 10", "Questão 11", "Questão 12"), True)
for _ in range(500):
    x, y = s.exponential(5, s.integers(2, 15)), s.normal(8, 3, s.integers(2, 15))
    v, m, k = x.var(), x.mean(), len(x)
    ok["Teorema 1"] &= np.isclose(v, (x**2).mean() - m**2)
    ok["Teorema 2"] &= abs(x - m).mean() <= x.std() + 1e-12 and x.std() <= np.ptp(x) / 2 + 1e-12
    z = np.concatenate([x, y])
    dentro = (k * v + len(y) * y.var()) / len(z)
    entre = (k * (m - z.mean()) ** 2 + len(y) * (y.mean() - z.mean()) ** 2) / len(z)
    ok["Teorema 3"] &= np.isclose(z.var(), dentro + entre)
    ok["Questão 10"] &= np.isclose(v, ((x[:, None] - x) ** 2).sum() / (2 * k * k))
    ok["Questão 11"] &= np.isclose(np.append(x, m).var(), k / (k + 1) * v)
    ok["Questão 12"] &= v <= (x.max() - m) * (m - x.min()) + 1e-9
for nome, r in ok.items():
    confere(nome, bool(r))

print("\n--- Exemplos ---")
F = [2, 0, 3, 2, 8]
confere("1", (media(F), max(F) - min(F), dma(F), float(variancia(F)), dp(F)), (3, 8, 2, 7.2, 2.68))
confere("2", (sum(x * x for x in F), Fr(81, 5) - 9), (81, Fr(36, 5)))
I, II = [498, 500, 502, 500, 500], [490, 510, 505, 495, 500]
confere("3", [(media(k), float(variancia(k)), dp(k)) for k in (I, II)], [(500, 1.6, 1.26), (500, 50.0, 7.07)])
irm = expande({0: 6, 1: 11, 2: 7, 3: 4, 4: 1, 5: 1})
confere("4", (sum(x * x for x in irm), variancia(irm), dp(irm)), (116, Fr(1364, 900), 1.23))
pm = [a + 5 for a in L[:-1]]
confere("5, classes", (sum(k * m * m for k, m in zip(n, pm)), round(float(variancia(pm, n)), 2), dp(pm, n, 1)), (36000, 210.94, 14.5))
confere("5, exato", (sum(x * x for x in T), round(float(variancia(T)), 2), dp(T, casas=1)), (33990, 196.95, 14.0))
m, d = float(media(T)), float(variancia(T)) ** 0.5
confere("5, faixas", (round(m - d, 1), round(m + d, 1), [sum(abs(x - m) <= k * d for x in T) for k in (1, 2)]), (11.5, 39.6, [27, 38]))
confere("6", (Fr("1.8") * 3, Fr("1.1") * 400), (Fr("5.4"), 440))
dentro, entre = reune(20, 6, 2.25, 30, 7.5, 1)
confere("7", (float(dentro), float(entre), round(float(dentro + entre) ** 0.5, 2)), (1.5, 0.54, 1.43))
confere("8", (25 * 10, 25 * (9 + 100)), (250, 2725))
confere("9", (float(media(F[:-1])), float(variancia(F[:-1])), dp(F[:-1])), (1.75, 1.1875, 1.09))
confere("10", (statistics.stdev(F), round(float(np.std(F)), 2)), (3.0, 2.68))

print("\n--- Questões ---")
D = [3, 7, 5, 9, 6]
confere("2", (media(D), max(D) - min(D), float(dma(D)), variancia(D)), (6, 6, 1.6, 4))
confere("3", [float(variancia(k)) for k in ([10] * 4, [9, 10, 10, 11], [8, 10, 10, 12], [8, 8, 12, 12])], [0.0, 0.5, 2.0, 4.0])
confere("4", 300**2, 90000)
gols = expande({0: 5, 1: 8, 2: 4, 3: 2, 4: 1})
confere("5", (sum(x * x for x in gols), float(variancia(gols)), dp(gols)), (58, 1.21, 1.1))
confere("6", (float(variancia([1, 3, 5, 7, 9], [6, 14, 16, 10, 4])), dp([1, 3, 5, 7, 9], [6, 14, 16, 10, 4])), (5.0176, 2.24))
P, Q = [4, 5, 6, 5, 5], [2, 8, 5, 3, 7]
confere("7", [(media(k), float(variancia(k)), dp(k)) for k in (P, Q)], [(5, 0.4, 0.63), (5, 5.2, 2.28)])
confere("8", (40 * 148, Fr(488, 40), float(Fr(5920 - 144 + 400, 40) - Fr(488, 40) ** 2)), (5920, Fr("12.2"), 5.56))
confere("9", (reune(10, 20, 4, 10, 30, 4), round(29**0.5, 2)), ((4, 25), 5.39))

AZUL, VERM, VERDE, CINZA = "tab:blue", "tab:red", "tab:green", "0.5"


def pontos(ax, dados, y, cor, passo=0.16):
    pilha = {}
    for v in sorted(dados):
        ax.plot(v, y + passo * pilha.get(v, 0), "o", color=cor, ms=11)
        pilha[v] = pilha.get(v, 0) + 1


conj = {"A": [4, 5, 5, 5, 5, 5, 5, 6], "B": [1, 5, 5, 5, 5, 5, 5, 9], "C": [1, 1, 1, 1, 9, 9, 9, 9]}
confere("figura 1", [(media(k), max(k) - min(k), float(variancia(k))) for k in conj.values()], [(5, 2, 0.25), (5, 8, 4.0), (5, 8, 16.0)])
fig1, eixos = plt.subplots(1, 3, figsize=(13, 3.2), sharey=True)
for ax, (nome, k), cor in zip(eixos, conj.items(), (AZUL, VERDE, VERM)):
    pontos(ax, k, 0.12, cor)
    ax.axvline(5, color=CINZA, ls="--", lw=1.2, zorder=0)
    ax.set(xlim=(0, 10), ylim=(0, 1.15), yticks=[], xticks=range(0, 11, 1))
    ax.set_title(f"{nome}: amplitude {max(k) - min(k)}, desvio padrão {dp(k, casas=1)}".replace(".", ","), fontsize=12)
    for lado in ("top", "left", "right"):
        ax.spines[lado].set_visible(False)
fig1.tight_layout()

fig2, ax = plt.subplots(figsize=(10, 5))
ax.axvline(3, color=VERM, lw=2)
ax.text(3.05, 5.15, "média = 3", color=VERM, fontsize=12)
for v, base in ((0, 0), (2, 3.4), (8, 0)):
    e = abs(v - 3)
    ax.add_patch(plt.Rectangle((min(v, 3), base), e, e, color=AZUL, alpha=0.3, ec=AZUL, lw=1.5))
    ax.text((v + 3) / 2, base + e / 2, f"{e * e}", ha="center", va="center", fontsize=15, color=AZUL)
ax.text(1.85, 3.9, "dois\niguais", ha="right", va="center", fontsize=10, color=CINZA)
ax.plot([0, 2, 8], [0, 3.4, 0], "o", color="black", ms=8)
ax.set(xlim=(-0.5, 8.6), ylim=(-0.15, 5.5), aspect="equal", yticks=[], xticks=range(9), xlabel="faltas")
ax.set_title("Áreas: 9 + 1 + 0 + 1 + 25 = 36; média: 7,2", fontsize=12)
fig2.tight_layout()

fig3, ax = plt.subplots(figsize=(10, 4))
ax.axvspan(m - 2 * d, m + 2 * d, color="gold", alpha=0.22, label="até 2 desvios padrão: 95%")
ax.axvspan(m - d, m + d, color="orange", alpha=0.35, label="até 1 desvio padrão: 67,5%")
ax.axvline(m, color=VERM, lw=2.5, label="média")
pontos(ax, T, 0.3, AZUL, 0.5)
ax.set(xlim=(-5, 70), ylim=(0, 3), yticks=[], xlabel="tempo (min)")
ax.legend(fontsize=10, loc="upper right")
fig3.tight_layout()

fig4, ax = plt.subplots(figsize=(10, 2.6))
for base, larg, cor, t in ((0, dentro, AZUL, "dentro das turmas: 1,50"), (dentro, entre, VERM, "entre: 0,54")):
    ax.barh(0, float(larg), left=float(base), color=cor, alpha=0.75, height=0.6)
    ax.text(float(base + larg / 2), 0, t, ha="center", va="center", color="white", fontsize=12)
ax.set(yticks=[], xlabel="variância das 50 notas (total: 2,04)", xlim=(0, 2.1))
for lado in ("top", "left", "right"):
    ax.spines[lado].set_visible(False)
fig4.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
