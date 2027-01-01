"""Aula 3 - Medidas de posição: confere os exemplos e as questões e gera as figuras."""

from fractions import Fraction as Fr
from pathlib import Path
from statistics import median, multimode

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


def inversa(p, limites, freq):
    """Valor abaixo do qual está a proporção p, por interpolação."""
    ac = Fr(0)
    for a, b, k in zip(limites, limites[1:], freq):
        f = Fr(k, sum(freq))
        if ac + f >= p:
            return a + (p - ac) / f * (b - a)
        ac += f


def media(dados, pesos=None):
    """Média simples ou ponderada, em fração exata."""
    pesos = pesos or [1] * len(dados)
    return sum(Fr(str(p)) * Fr(str(x)) for p, x in zip(pesos, dados)) / sum(Fr(str(p)) for p in pesos)


def expande(tabela):
    """Lista de dados a partir de {valor: frequência}."""
    return [x for x, k in tabela.items() for _ in range(k)]


# Dados fictícios: tempo de casa à escola, em minutos
T = [5, 7, 8, 9, 10, 11, 12, 12, 13, 14, 15, 15, 16, 17, 18, 19, 20, 21, 22, 22,
     23, 25, 25, 26, 27, 28, 30, 31, 33, 34, 35, 37, 38, 40, 42, 45, 47, 52, 55, 63]
L = list(range(0, 80, 10))
n = agrupa(T, L)

print("--- Teoremas, em 500 sorteios ---")
s = np.random.default_rng(3)
t1 = t2 = mk = True
for _ in range(500):
    x = s.exponential(5, s.integers(2, 15))
    c, m, md = s.uniform(0, 15), x.mean(), np.median(x)
    t1 &= np.isclose(((x - c) ** 2).sum(), ((x - m) ** 2).sum() + len(x) * (m - c) ** 2)
    t2 &= abs(x - md).sum() <= abs(x - c).sum() + 1e-9
    k = s.uniform(0.2, 4)
    mk &= (x >= k * m).mean() <= 1 / k + 1e-12
confere("Teorema 1", bool(t1))
confere("Teorema 2", bool(t2))
confere("Questão 10", bool(mk))
confere("resistência", (media([2, 3, 4, 5, 6]), media([2, 3, 4, 5, 106]), median([2, 3, 4, 5, 106])), (4, 24, 4))

print("\n--- Exemplos ---")
F = [2, 0, 3, 2, 8]
confere("1", (media(F), median(F), multimode(F), round(float(media(F + [1])), 2), median(F + [1])), (3, 2, [2], 2.67, 2))
irm = expande({0: 6, 1: 11, 2: 7, 3: 4, 4: 1, 5: 1})
confere("2", (len(irm), sum(irm), round(float(media(irm)), 2), median(irm), multimode(irm)), (30, 46, 1.53, 1, [1]))
pm = [a + 5 for a in L[:-1]]
confere("3, estimativas", (n, media(pm, n), inversa(Fr(1, 2), L, n)), ([4, 12, 10, 7, 4, 2, 1], Fr(105, 4), 24))
confere("3, exatas", (sum(T), float(media(T)), median(T)), (1022, 25.55, 22.5))
confere("Proposição 2", abs(media(pm, n) - media(T)) <= 5)
sal = [1800, 1900, 2000, 2100, 2200, 14000]
confere("4", (media(sal), median(sal)), (4000, 2050))
confere("5", media([7, 5, 6.5], [1, 2, 2]), 6)
confere("6", (media([6, 7.5], [20, 30]), media([6, 7.5])), (Fr("6.9"), Fr("6.75")))
confere("7", (Fr("1.8") * 20 + 32, Fr("1.1") * 2500 + 50), (68, 2800))
confere("8", Fr("6.4") + Fr("4.5") / 25, Fr("6.58"))
confere("9", media([60, 120], [1, 0.5]), 80)
casas = [0, 1, 2, 3, 14]
soma = lambda c: sum(abs(x - c) for x in casas)
confere("10", (median(casas), media(casas), soma(2), soma(4), min(soma(c / 10) for c in range(141))), (2, 4, 16, 20, 16))

print("\n--- Questões ---")
D = [4, 7, 5, 7, 10, 3]
confere("2", (media(D), median(D), multimode(D)), (6, 6, [7]))
x, y = (1, 3, 4), (2, 0, 5)
confere("4", (sum(x), sum(a * a for a in x), sum(x) ** 2, sum(a * b for a, b in zip(x, y)), sum(x) * sum(y), sum(2 * a - 1 for a in x)), (8, 26, 64, 22, 56, 13))
gols = expande({0: 5, 1: 8, 2: 4, 3: 2, 4: 1})
confere("5", (len(gols), float(media(gols)), median(gols), multimode(gols)), (20, 1.3, 1, [1]))
nt = [6, 14, 16, 10, 4]
confere("6", (float(media([1, 3, 5, 7, 9], nt)), float(inversa(Fr(1, 2), [0, 2, 4, 6, 8, 10], nt))), (4.68, 4.625))
confere("7", media([2500, 3400], [8, 1]), 2600)
confere("8", media([6, 7, 7.75], [3, 3, 4]), 7)
confere("9", (float(media([8, 6], [10, 40])), float(media([7.5, 5.5], [40, 10]))), (6.4, 7.1))
confere("12", (media([1, 4, 9]), media([1, 2, 3]) ** 2), (Fr(14, 3), 4))

AZUL, VERM, VERDE, CINZA = "tab:blue", "tab:red", "tab:green", "0.5"
fig1, ax = plt.subplots(figsize=(10, 2.9))
pilha = {}
for v in sorted(F):
    pilha[v] = pilha.get(v, 0) + 1
    ax.plot(v, 0.22 + 0.42 * (pilha[v] - 1), "o", ms=22, color=AZUL)
ax.plot([-0.6, 8.6], [0, 0], color="black", lw=4)
ax.plot(3, -0.2, "^", ms=24, color=VERM)
for v in range(9):
    ax.text(v, -0.17, v if v != 3 else "", ha="center", va="top", fontsize=11)
ax.text(3, -0.72, "média = 3", ha="center", color=VERM, fontsize=12)
ax.text(5.5, 0.55, "desvios à esquerda: −3, −1 e −1\ndesvio à direita: +5", ha="center", fontsize=10, color=CINZA)
ax.set(xlim=(-0.8, 8.8), ylim=(-0.85, 1))
ax.axis("off")
fig1.tight_layout()

fig2, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4))
c = np.linspace(0, 8, 400)
quad = sum((v - c) ** 2 for v in F)
dist = sum(abs(v - c) for v in F)
a1.plot(c, quad, color=VERM, lw=2.5)
a1.plot(3, sum((v - 3) ** 2 for v in F), "o", color="black")
a1.set(title="Soma dos quadrados: mínima na média, 3", xlabel="c", ylim=(0, 150))
a2.plot(c, dist, color=AZUL, lw=2.5)
a2.plot(2, sum(abs(v - 2) for v in F), "o", color="black")
a2.set(title="Soma das distâncias: mínima na mediana, 2", xlabel="c", ylim=(0, 30))
fig2.tight_layout()

fig3, eixos = plt.subplots(1, 3, figsize=(13, 3.6))
formas = (([1, 3, 7, 10, 7, 3, 1], "Simétrica"), ([9, 12, 8, 5, 3, 2, 1, 1], "Cauda à direita"), ([1, 1, 2, 3, 5, 8, 12, 9], "Cauda à esquerda"))
for ax, (k, t) in zip(eixos, formas):
    lim = list(range(len(k) + 1))
    m, md = float(media([a + 0.5 for a in lim[:-1]], k)), float(inversa(Fr(1, 2), lim, k))
    ax.bar(lim[:-1], k, width=1, align="edge", color=AZUL, alpha=0.45, ec="white")
    ax.axvline(m, color=VERM, lw=2.5, label="média")
    ax.axvline(md, color=VERDE, lw=2.5, ls="--", label="mediana")
    ax.set(title=t, xticks=[], yticks=[])
    print(f"  {t}: média {m:.2f}, mediana {md:.2f}")
    confere("figura 3", {"Simétrica": abs(m - md) < 1e-9, "Cauda à direita": m > md, "Cauda à esquerda": m < md}[t])
eixos[0].legend(loc="upper right", fontsize=10)
fig3.tight_layout()

fig4, ax = plt.subplots(figsize=(10, 4))
ax.bar(L[:-1], n, width=10, align="edge", color=AZUL, alpha=0.45, ec="white")
ax.plot(T, [0.25] * len(T), "|", color="black", ms=12)
ax.axvline(25.55, color=VERM, lw=2.5, label="média: 25,55")
ax.axvline(22.5, color=VERDE, lw=2.5, ls="--", label="mediana: 22,5")
ax.set(xlabel="tempo (min)", ylabel="número de alunos", xticks=L)
ax.legend(fontsize=11)
fig4.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
fig4.savefig(Path(__file__).with_name("figura-4.png"), dpi=120, bbox_inches="tight")
plt.show()
