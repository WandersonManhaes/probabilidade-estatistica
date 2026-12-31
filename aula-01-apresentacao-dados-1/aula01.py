"""Aula 1 - Apresentação de dados: variáveis e tabelas: confere os exemplos e as questões e gera as figuras."""

from collections import Counter
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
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
    """Porcentagem arredondada pela regra do texto (5 arredonda para cima)."""
    exato = Decimal(100 * parte) / Decimal(total)
    return float(exato.quantize(Decimal(1).scaleb(-casas), ROUND_HALF_UP))


def tabela(dados, ordem):
    """Linhas (valor, n_i, %, N_i, % acumulada)."""
    c, n = Counter(dados), len(dados)
    simples = [c[v] for v in ordem]
    assert sum(simples) == n
    return [(v, a, pct(a, n), b, pct(b, n)) for v, a, b in zip(ordem, simples, accumulate(simples))]


# Dados fictícios: transporte e número de irmãos de 30 alunos
BRUTOS = """O1 P0 O2 B1 P3 O1 C0 O2 P1 B1 O4 P2 O1 B0 O3 P1 C0 O2
P1 B2 O1 P3 O0 B1 P2 O5 P1 C3 O2 B0""".split()
transporte = [x[0] for x in BRUTOS]
irmaos = [int(x[1:]) for x in BRUTOS]

print("--- Teoria e exemplos ---")
tt = tabela(transporte, "OPBC")
confere("transporte", [linha[:3] for linha in tt], [("O", 12, 40.0), ("P", 9, 30.0), ("B", 6, 20.0), ("C", 3, 10.0)])
ti = tabela(irmaos, range(6))
confere("irmãos: n_i", [x[1] for x in ti], [6, 11, 7, 4, 1, 1])
confere("irmãos: %", [x[2] for x in ti], [20.0, 36.7, 23.3, 13.3, 3.3, 3.3])
confere("irmãos: N_i", [x[3] for x in ti], [6, 17, 24, 28, 29, 30])
confere("irmãos: % acumulada", [x[4] for x in ti], [20.0, 56.7, 80.0, 93.3, 96.7, 100.0])
confere("soma das % arredondadas", round(sum(x[2] for x in ti), 1), 99.9)
confere("3", 30 + 20, 50)
confere("4", [360 * x[1] // 30 for x in tt], [144, 108, 72, 36])
confere("5", (100 - ti[2][4], sum(1 <= x <= 3 for x in irmaos), pct(22, 30)), (20.0, 22, 73.3))
acum = [5, 14, 26, 35, 40]
simples = [b - a for a, b in zip([0] + acum, acum)]
confere("6", (simples, [pct(x, 40) for x in simples]), ([5, 9, 12, 9, 5], [12.5, 22.5, 30.0, 22.5, 12.5]))
confere("7", (pct(18, 24), pct(21, 30), pct(39, 54)), (75.0, 70.0, 72.2))
confere("8", (pct(2, 7), pct(3, 7), round(2 * pct(2, 7) + pct(3, 7), 1)), (28.6, 42.9, 100.1))

print("\n--- Questões ---")
sangue = "O A A B O O A AB O A O B A O O A O A B O A O O A AB".split()
ts = tabela(sangue, ["O", "A", "B", "AB"])
confere("5", [(x[1], x[2], round(360 * x[1] / 25, 1)) for x in ts], [(11, 44.0, 158.4), (9, 36.0, 129.6), (3, 12.0, 43.2), (2, 8.0, 28.8)])
gols = [0] * 2 + [1] * 5 + [2] * 6 + [3] * 4 + [4] * 2 + [5]
tg = tabela(gols, range(6))
confere("6", ([x[2] for x in tg], [x[3] for x in tg], [x[4] for x in tg], sum(g >= 3 for g in gols)),
        ([10.0, 25.0, 30.0, 20.0, 10.0, 5.0], [2, 7, 13, 17, 19, 20], [10.0, 35.0, 65.0, 85.0, 95.0, 100.0], 7))
n = Fraction(18) / Fraction(30, 100)
confere("7", (n, n * Fraction(45, 100), 15 / n), (60, 27, Fraction(1, 4)))
confere("8", (35 * 360 // 90, 140 * 54 // 360), (140, 21))
confere("10", ((520 - 460) / (480 - 460), round(520 / 480, 3)), (3.0, 1.083))
ok = True
for n1 in range(1, 9):
    for n2 in range(1, 9):
        for a in range(n1 + 1):
            for b in range(n2 + 1):
                p1, p2, p = Fraction(a, n1), Fraction(b, n2), Fraction(a + b, n1 + n2)
                ok &= min(p1, p2) <= p <= max(p1, p2)
                ok &= (p == (p1 + p2) / 2) == (n1 == n2 or p1 == p2)
confere("11, em todos os grupos de até 8", ok)
confere("12, em tabelas de 3 categorias", all(abs(sum(pct(x, a + b + c) for x in (a, b, c)) - 100) <= 0.15 + 1e-9
                                              for a in range(1, 15) for b in range(1, 15) for c in range(1, 15)))

nomes, cores = ["Ônibus", "A pé", "Bicicleta", "Carro"], ["#1f77b4", "#2ca02c", "#ff7f0e", "#9467bd"]
fig1, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6))
barras = a1.bar(nomes, [x[1] for x in tt], color=cores, width=0.6)
a1.bar_label(barras)
a1.set(ylabel="número de alunos", ylim=(0, 13.5), title="Meio de transporte (30 alunos)")
a2.pie([x[1] for x in tt], labels=nomes, colors=cores, autopct=lambda v: f"{v:.0f}%", startangle=90, counterclock=False,
       wedgeprops={"ec": "white"}, textprops={"fontsize": 11})
a2.set_title("Os mesmos dados em setores")
fig1.tight_layout()

fig2, (b1, b2) = plt.subplots(1, 2, figsize=(11, 4.4))
barras = b1.bar(range(6), [x[1] for x in ti], width=0.5, color="tab:blue")
b1.bar_label(barras)
b1.set(xlabel="número de irmãos", ylabel="número de alunos", title="Frequência simples", ylim=(0, 12.5))
xs, ys = [-1] + list(range(6)) + [6], [0] + [100 * x[3] / 30 for x in ti] + [100]
b2.step(xs, ys, where="post", color="tab:red", lw=2)
b2.plot(range(6), ys[1:-1], "o", color="tab:red")
b2.plot([-1, 2], [80, 80], ls=":", color="gray")
b2.text(-0.9, 82, "80% têm até 2", fontsize=10)
b2.set(xlabel="número de irmãos", ylabel="% acumulada", title="Frequência acumulada", xlim=(-1, 6), ylim=(0, 108))
fig2.tight_layout()

fig3, eixos = plt.subplots(1, 2, figsize=(10, 4.2))
for ax, base, titulo in zip(eixos, (46, 0), ("Eixo cortado: engana", "Eixo desde o zero: correto")):
    barras = ax.bar(["Opção A", "Opção B"], [48, 52], color=["tab:gray", "tab:blue"], width=0.5)
    ax.bar_label(barras, fmt="%d%%")
    ax.set(ylim=(base, 53 if base else 60), title=titulo, ylabel="% das respostas")
confere("figura 3: alturas aparentes", (52 - 46) / (48 - 46), 3.0)
fig3.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
fig2.savefig(Path(__file__).with_name("figura-2.png"), dpi=120, bbox_inches="tight")
fig3.savefig(Path(__file__).with_name("figura-3.png"), dpi=120, bbox_inches="tight")
plt.show()
