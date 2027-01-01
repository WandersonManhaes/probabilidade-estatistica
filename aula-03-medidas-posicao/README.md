# Aula 3 – Medidas de posição

**Conteúdo:** somatório, média simples e ponderada, moda, mediana, medidas em tabelas e em classes, propriedades e escolha da medida adequada.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- calcular média, moda e mediana de dados soltos, em tabelas e em classes;
- usar o somatório e suas propriedades;
- calcular e interpretar médias ponderadas;
- explicar o que cada medida resume e o que ela esconde;
- escolher a medida adequada ao problema.

**A pergunta da aula.** Tabelas e gráficos mostram a distribuição inteira. Às vezes, precisamos de **um só número** que diga em torno de onde estão os dados. Há mais de uma resposta razoável, e elas podem ser bem diferentes.

## 1. Somatório

O símbolo $`\sum`$ abrevia uma soma:

```math
\sum_{i=1}^{n}x_i=x_1+x_2+\cdots+x_n .
```

Lê-se: soma de $`x_i`$, com $`i`$ de 1 até $`n`$. As propriedades são as da adição:

```math
\sum(x_i+y_i)=\sum x_i+\sum y_i,\qquad\sum c\,x_i=c\sum x_i,\qquad\sum_{i=1}^n c=n\,c .
```

Quando não há dúvida, omitimos os limites.

**Duas armadilhas.** Em geral, $`\sum x_i^2\ne\left(\sum x_i\right)^2`$ e $`\sum x_iy_i\ne\left(\sum x_i\right)\left(\sum y_i\right)`$. Com $`x=(1,2)`$, por exemplo, $`1+4=5`$, mas $`3^2=9`$.

## 2. Média

### Definição

A **média aritmética** de $`x_1,\dots,x_n`$ é

```math
\bar x=\frac1n\sum_{i=1}^{n}x_i .
```

Lê-se "x barra". Ela tem a mesma unidade dos dados e só faz sentido para variáveis quantitativas.

**Leitura 1: repartir igualmente.** Se todos os valores fossem iguais a $`\bar x`$, a soma seria a mesma, $`n\bar x`$.

**Leitura 2: equilíbrio.** Ponha um peso igual sobre uma régua na posição de cada dado. A régua se equilibra apoiada em $`\bar x`$.

![A média é o ponto de equilíbrio](figura-1.png)

### Teorema 1

*(a) A soma dos desvios em relação à média é zero: $`\sum(x_i-\bar x)=0`$.*

*(b) Para todo número $`c`$,*

```math
\sum(x_i-c)^2=\sum(x_i-\bar x)^2+n\,(\bar x-c)^2 .
```

*Logo, a média é o número que torna mínima a soma dos quadrados das distâncias aos dados.*

**Demonstração.** (a) $`\sum x_i-\sum\bar x=n\bar x-n\bar x=0`$.

(b) Escreva $`x_i-c=(x_i-\bar x)+(\bar x-c)`$ e eleve ao quadrado:

```math
\sum(x_i-c)^2=\sum(x_i-\bar x)^2+2(\bar x-c)\sum(x_i-\bar x)+\sum(\bar x-c)^2 .
```

O termo do meio é zero, por (a), e o último é $`n(\bar x-c)^2\ge0`$, nulo só quando $`c=\bar x`$. $`\blacksquare`$

O item (a) é o equilíbrio em forma de conta: o que sobra de um lado compensa o que falta do outro.

### Proposição 1 (mudar de unidade)

*Se $`y_i=a\,x_i+b`$ para todo $`i`$, então $`\bar y=a\,\bar x+b`$.*

**Demonstração.** $`\bar y=\frac1n\sum(ax_i+b)=a\cdot\frac1n\sum x_i+\frac{nb}n=a\bar x+b`$. $`\blacksquare`$

## 3. Média ponderada

Quando os valores não têm a mesma importância, cada um recebe um **peso** $`p_i\ge0`$, com soma positiva:

```math
\bar x_p=\frac{\sum p_i\,x_i}{\sum p_i}.
```

A média simples é o caso de pesos iguais. Há dois usos muito comuns.

**Tabelas de frequências.** Se o valor $`x_i`$ aparece $`n_i`$ vezes, os pesos são as frequências:

```math
\bar x=\frac1n\sum n_i\,x_i=\sum f_i\,x_i .
```

**Juntar grupos.** Se um grupo de $`n_1`$ elementos tem média $`\bar x_1`$ e outro, de $`n_2`$, tem média $`\bar x_2`$, a média de todos é

```math
\bar x=\frac{n_1\bar x_1+n_2\bar x_2}{n_1+n_2},
```

porque $`n_1\bar x_1`$ e $`n_2\bar x_2`$ são as somas dos grupos. **A média das médias** só está certa quando os grupos têm o mesmo tamanho.

## 4. Moda

A **moda** é o valor mais frequente. Pode haver duas (distribuição **bimodal**) ou mais. Se todos os valores têm a mesma frequência, diz-se que não há moda (**amodal**).

É a única das três medidas que serve para variáveis **nominais**: a moda do transporte dos 30 alunos da Aula 1 é ônibus. Em dados contínuos ou muito variados, a moda do rol quase não informa, pois os valores mal se repetem. Usa-se então a **classe modal**, a de maior densidade (se as amplitudes são iguais, a de maior frequência).

## 5. Mediana

### Definição

Ordene os dados: $`x_{(1)}\le x_{(2)}\le\cdots\le x_{(n)}`$. A **mediana** é o valor central:

```math
Md=x_{\left(\frac{n+1}2\right)}\quad(n\text{ ímpar}),\qquad Md=\frac{x_{\left(\frac n2\right)}+x_{\left(\frac n2+1\right)}}2\quad(n\text{ par}).
```

Pelo menos metade dos dados é menor ou igual a $`Md`$, e pelo menos metade é maior ou igual. Com valores repetidos, não se pode dizer "metade **menor** que a mediana": nos dados $`1,2,2,2,5`$, a mediana é 2, e só um dado é menor.

### Teorema 2

*A mediana torna mínima a soma das distâncias aos dados, $`S(c)=\sum|x_i-c|`$.*

**Demonstração.** Junte os dados em pares: o menor com o maior, o segundo com o penúltimo, e assim por diante. Para um par $`a\le b`$, $`|a-c|+|b-c|\ge b-a`$, com igualdade exatamente quando $`c`$ está em $`[a,b]`$. A mediana está em **todos** esses intervalos, que são encaixados, e torna mínima a soma de cada par. Se $`n`$ é ímpar, sobra o dado central, que contribui com $`|Md-c|\ge0`$, e com zero quando $`c=Md`$. $`\blacksquare`$

Compare: a média minimiza a soma dos quadrados, e a mediana, a das distâncias. Como o quadrado pune mais os erros grandes, a média se desloca para perto dos valores extremos.

![O que cada medida torna mínimo](figura-2.png)

### Resistência

Nos dados $`2,3,4,5,6`$, média e mediana são 4. Troque o 6 por 106. A mediana continua 4. A média vai para 24, longe de todos os dados. Dizemos que a mediana é **resistente** a valores discrepantes, e a média, não.

### Forma da distribuição

- **Simétrica:** média e mediana coincidem. Se há um só pico, a moda também fica no centro.
- **Cauda longa à direita:** em geral, a média fica à direita da mediana. É o caso típico de rendas e preços de imóveis.
- **Cauda longa à esquerda:** em geral, o contrário.

São tendências, e não teoremas: há exceções, sobretudo com poucos dados.

![Média e mediana em três formas](figura-3.png)

## 6. Dados em classes

Quando só temos a tabela em classes, os valores individuais se perderam. Calculamos **estimativas**.

**Média:** suponha que os dados de cada classe estejam, em média, no ponto médio $`m_i`$:

```math
\bar x\approx\frac1n\sum n_i\,m_i .
```

**Mediana:** é o valor em que a ogiva atinge 50%. Se a classe $`[a,a+h)`$ é a primeira cuja acumulada chega a 50%, $`F_a`$ é a proporção acumulada até $`a`$ e $`f`$ é a frequência relativa da classe,

```math
Md\approx a+\frac{0{,}5-F_a}f\cdot h .
```

É a interpolação da Aula 2, lida ao contrário.

### Proposição 2

*Com classes de mesma amplitude $`h`$, o erro da média estimada é no máximo $`\frac h2`$.*

**Demonstração.** Cada dado está a uma distância de no máximo $`\frac h2`$ do ponto médio de sua classe. A diferença entre as médias é a média dessas diferenças, e seu módulo não passa de $`\frac h2`$. $`\blacksquare`$

## 7. Qual usar?

| Situação | Medida |
|---|---|
| importa o **total** (consumo, custo, produção) | média |
| há valores discrepantes ou cauda longa, e se quer o caso típico | mediana |
| categoria ou tamanho mais procurado | moda |
| dados ordinais | mediana ou moda |
| dois picos bem separados | nenhuma sozinha: descreva os grupos |

**Uma medida de posição nunca basta.** As notas $`5,5,5,5`$ e $`0,0,10,10`$ têm a mesma média e a mesma mediana. O que as distingue é a **dispersão**, assunto da próxima aula.

## 8. Exemplos resolvidos

Os dados dos exemplos e das questões são fictícios.

**Exemplo 1 (dados soltos).** As faltas de 5 alunos no mês foram $`2,0,3,2,8`$. Calcule as três medidas. O que muda se entra um sexto aluno, com 1 falta?

Rol: $`0,2,2,3,8`$. Média: $`\frac{15}5=3`$. Mediana: 2. Moda: 2. Com o sexto, o rol é $`0,1,2,2,3,8`$, a média é $`\frac{16}6\approx2{,}67`$, e a mediana, $`\frac{2+2}2=2`$.

**Exemplo 2 (tabela de frequências).** Calcule as medidas do número de irmãos dos 30 alunos da Aula 1.

| Irmãos $`x_i`$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| $`n_i`$ | 6 | 11 | 7 | 4 | 1 | 1 |

$`\sum n_ix_i=0+11+14+12+4+5=46`$, e $`\bar x=\frac{46}{30}\approx1{,}53`$ irmão. A moda é 1. Com $`n=30`$, a mediana é a média do 15º e do 16º dados. As acumuladas são $`6,17,\dots`$: ambos valem 1, e a mediana é 1.

**Exemplo 3 (classes e valores exatos).** Para os 40 tempos de casa à escola da Aula 2, compare as medidas estimadas pela tabela com as exatas.

| Tempo (min) | $`n_i`$ | $`m_i`$ | $`n_im_i`$ |
|---|---|---|---|
| $`[0,10)`$ | 4 | 5 | 20 |
| $`[10,20)`$ | 12 | 15 | 180 |
| $`[20,30)`$ | 10 | 25 | 250 |
| $`[30,40)`$ | 7 | 35 | 245 |
| $`[40,50)`$ | 4 | 45 | 180 |
| $`[50,60)`$ | 2 | 55 | 110 |
| $`[60,70)`$ | 1 | 65 | 65 |
| **Total** | **40** | | **1050** |

Estimativas: média $`\frac{1050}{40}=26{,}25`$ min. Até 20 min, há 40% dos dados, e a mediana está em $`[20,30)`$: $`20+\frac{0{,}5-0{,}4}{0{,}25}\cdot10=24`$ min. A classe modal é $`[10,20)`$.

Com os dados originais, a soma é 1022, e a média, $`25{,}55`$ min. A mediana é $`\frac{22+23}2=22{,}5`$ min. Os erros são $`0{,}7`$ e $`1{,}5`$ min. A cauda à direita puxa a média para além da mediana.

![As medidas dos tempos](figura-4.png)

**Exemplo 4 (salários).** Uma firma paga, em reais, 1800, 1900, 2000, 2100, 2200 e 14 000. O anúncio de emprego diz: "salário médio de 4000 reais". É mentira?

A conta está certa: $`\frac{24\,000}6=4000`$. Mas cinco das seis pessoas ganham cerca de metade disso ou menos. A mediana, 2050 reais, descreve melhor quem trabalha lá. A média só responde à pergunta do contador: 6 vezes 4000 é a folha de pagamento.

**Exemplo 5 (média ponderada).** As provas têm pesos 1, 2 e 2. Com notas 7 e 5 nas duas primeiras, quanto é preciso tirar na terceira para ficar com média 6?

$`\frac{1\cdot7+2\cdot5+2x}5=6`$ dá $`2x=13`$ e $`x=6{,}5`$.

**Exemplo 6 (juntar turmas).** A turma A, de 20 alunos, tem média $`6{,}0`$, e a B, de 30, tem $`7{,}5`$. Qual é a média geral?

$`\frac{20\cdot6+30\cdot7{,}5}{50}=\frac{345}{50}=6{,}9`$. A média das médias daria $`6{,}75`$, errada, porque B pesa mais.

**Exemplo 7 (mudança de unidade).** A média das temperaturas de um mês foi 20 °C. Quanto é em °F? Se todos os salários de uma empresa, de média 2500 reais, recebem 10% mais 50 reais, qual é a nova média?

$`F=1{,}8C+32`$, e a média é $`36+32=68`$ °F. A nova média dos salários é $`1{,}1\cdot2500+50=2800`$ reais. Não foi preciso conhecer os dados.

**Exemplo 8 (corrigir um dado).** A média de 25 notas era $`6{,}4`$. Descobriu-se que um $`9{,}4`$ foi digitado como $`4{,}9`$. Qual é a média correta?

A soma aumenta $`4{,}5`$, e a média, $`\frac{4{,}5}{25}=0{,}18`$: $`6{,}58`$.

**Exemplo 9 (velocidade média).** Um carro percorre 60 km a 60 km/h e mais 60 km a 120 km/h. Qual é a velocidade média?

Não é 90. Os tempos são 1 h e 0,5 h, e $`\frac{120}{1{,}5}=80`$ km/h. Os pesos corretos são os **tempos**, e o trecho lento dura mais.

**Exemplo 10 (ponto de encontro).** Cinco casas ficam nos quilômetros 0, 1, 2, 3 e 14 de uma estrada. Onde pôr um ponto de ônibus para que a soma das distâncias a pé seja a menor possível?

Pelo Teorema 2, na mediana, o km 2: $`2+1+0+1+12=16`$ km. Na média, o km 4, a soma seria $`4+3+2+1+10=20`$ km.

## 9. Erros comuns

- **Esquecer de ordenar** antes de achar a mediana.
- **Dizer que a mediana é** $`\frac{n+1}2`$. Essa é a **posição**. A mediana é o valor que está nela.
- **Em tabelas, ignorar as frequências** e tirar a média ou a mediana dos valores $`0,1,2,\dots`$
- **Responder a frequência no lugar da moda.** No Exemplo 2, a moda é 1, e não 11.
- **Fazer média de médias** de grupos com tamanhos diferentes.
- **Arredondar a média para um inteiro** porque a variável é discreta. $`1{,}53`$ irmão é uma média legítima.
- **Calcular média de códigos.** Se 1 é ônibus e 2 é a pé, a média dos códigos não tem sentido.

## 10. Resumo

- $`\bar x=\frac1n\sum x_i`$: reparte igualmente, equilibra e minimiza a soma dos quadrados das distâncias.
- $`\bar x_p=\frac{\sum p_ix_i}{\sum p_i}`$. Em tabelas, os pesos são as frequências.
- Moda: o mais frequente. Serve até para variáveis nominais.
- Mediana: o centro do rol. Minimiza a soma das distâncias e resiste a discrepantes.
- $`y=ax+b`$ leva $`\bar x`$ em $`a\bar x+b`$.
- Em classes: pontos médios para a média, ogiva para a mediana.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) a média é sempre um dos dados;  
   (b) pelo menos metade dos dados é menor ou igual à mediana;  
   (c) todo conjunto de dados tem exatamente uma moda;  
   (d) em 9 dados, multiplicar o maior (positivo) por 10 não muda a mediana;  
   (e) a média de dois grupos reunidos é a média das duas médias.
2. Calcule a média, a mediana e a moda de $`4,7,5,7,10,3`$.
3. Que medida usar? (a) O número de calçado que uma loja deve ter em maior quantidade; (b) a renda de uma família típica de um município; (c) o consumo por aluno, para prever o gasto total de água; (d) o transporte mais usado.
4. Com $`x=(1,3,4)`$ e $`y=(2,0,5)`$, calcule $`\sum x_i`$, $`\sum x_i^2`$, $`\left(\sum x_i\right)^2`$, $`\sum x_iy_i`$, $`\sum x_i\cdot\sum y_i`$ e $`\sum(2x_i-1)`$.

**Nível 2: aplicação**

5. Em 20 jogos, um time marcou 0 gol em 5 jogos, 1 em 8, 2 em 4, 3 em 2 e 4 em 1. Calcule as três medidas.
6. As notas de 50 alunos foram agrupadas: $`[0,2)`$: 6; $`[2,4)`$: 14; $`[4,6)`$: 16; $`[6,8)`$: 10; $`[8,10)`$: 4. Estime a média e a mediana e dê a classe modal. Qual é o erro máximo da média estimada?
7. O salário médio de 8 funcionários é 2500 reais. Entra um novo, com salário de 3400 reais. Qual é a nova média?
8. As provas têm pesos 3, 3 e 4. Com 6 e 7 nas duas primeiras, qual é a nota necessária na terceira para média 7?
9. As médias em uma prova foram:

   | | Manhã | Tarde |
   |---|---|---|
   | Escola A | 10 alunos, média 8,0 | 40 alunos, média 6,0 |
   | Escola B | 40 alunos, média 7,5 | 10 alunos, média 5,5 |

   Qual escola é melhor de manhã? E à tarde? E no total? Explique o resultado.

**Nível 3: demonstração**

10. Os dados são todos não negativos, com média $`\bar x>0`$. Prove que, para $`k>0`$, a proporção de dados maiores ou iguais a $`k\,\bar x`$ é no máximo $`\frac1k`$. Use isso para decidir se 60% das pessoas de uma cidade podem ganhar pelo menos o dobro da renda média.
11. Mostre que, ao incluir um dado $`x`$ em um conjunto de $`n`$ dados com média $`\bar x`$, a nova média é $`\bar x+\frac{x-\bar x}{n+1}`$. Conclua que a nova média fica entre $`\bar x`$ e $`x`$ e que, com $`n`$ grande, um dado só quase não a altera. Refaça a Questão 7.
12. Seja $`g`$ uma função crescente e $`n`$ ímpar. Prove que a mediana de $`g(x_1),\dots,g(x_n)`$ é $`g(Md)`$. Mostre com um exemplo que isso falha para a média. Que função faz a propriedade valer também para ela?

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: a média de 1 e 2 é $`1{,}5`$. (b) Verdadeira: os dados até a posição central são menores ou iguais a ela, e são pelo menos metade. (c) Falsa: pode haver várias, ou nenhuma. (d) Verdadeira: o maior continua sendo o maior, e o 5º dado não muda. (e) Falsa, a não ser que os grupos tenham o mesmo tamanho ou a mesma média.
2. Rol: $`3,4,5,7,7,10`$. Média $`\frac{36}6=6`$, mediana $`\frac{5+7}2=6`$ e moda 7.
3. (a) Moda. (b) Mediana, pois a renda tem cauda longa à direita. (c) Média: o total é a média vezes o número de alunos. (d) Moda, a única possível para variável nominal.
4. $`8`$; $`1+9+16=26`$; $`64`$; $`2+0+20=22`$; $`8\cdot7=56`$; $`2\cdot8-3=13`$.
5. $`\sum n_ix_i=0+8+8+6+4=26`$, e a média é $`1{,}3`$ gol. A mediana é a média do 10º e do 11º dados. As acumuladas são $`5,13,\dots`$: ambos são 1. A moda é 1.
6. $`\sum n_im_i=6\cdot1+14\cdot3+16\cdot5+10\cdot7+4\cdot9=234`$, e $`\bar x\approx4{,}68`$. Até 4, há 40%, e a classe $`[4,6)`$ tem 32%: $`Md\approx4+\frac{0{,}5-0{,}4}{0{,}32}\cdot2=4{,}625`$. Classe modal: $`[4,6)`$. Erro máximo da média: 1 ponto.
7. $`\frac{8\cdot2500+3400}9=\frac{23\,400}9=2600`$ reais.
8. $`\frac{18+21+4x}{10}=7`$ dá $`4x=31`$ e $`x=7{,}75`$.
9. De manhã, A ($`8{,}0`$ contra $`7{,}5`$). À tarde, A ($`6{,}0`$ contra $`5{,}5`$). No total, A tem $`\frac{80+240}{50}=6{,}4`$, e B, $`\frac{300+55}{50}=7{,}1`$: B! Não há erro. Os pesos são diferentes: a maioria dos alunos de A está à tarde, turno de notas mais baixas nas duas escolas. É o **paradoxo de Simpson**. Antes de comparar médias gerais, veja como os grupos se compõem.
10. Seja $`q`$ o número de dados com $`x_i\ge k\bar x`$. Como nenhum dado é negativo, $`n\bar x=\sum x_i\ge q\,k\bar x`$. Dividindo por $`nk\bar x>0`$, $`\frac qn\le\frac1k`$. Com $`k=2`$, no máximo 50% das pessoas ganham o dobro da média ou mais. Não podem ser 60%.
11. $`\frac{n\bar x+x}{n+1}=\frac{(n+1)\bar x+x-\bar x}{n+1}=\bar x+\frac{x-\bar x}{n+1}`$. A média anda uma fração $`\frac1{n+1}`$ do caminho de $`\bar x`$ até $`x`$, e por isso fica entre os dois. Com $`n`$ grande, a fração é pequena. Na Questão 7: $`2500+\frac{900}9=2600`$.
12. Como $`g`$ é crescente, conserva a ordem: o rol dos novos dados é $`g(x_{(1)})\le\cdots\le g(x_{(n)})`$, e o central é $`g`$ do central. Para a média, com $`1,2,3`$ e $`g(x)=x^2`$, crescente para $`x>0`$: a média dos quadrados é $`\frac{14}3`$, e o quadrado da média, 4. Vale para $`g(x)=ax+b`$, pela Proposição 1.

</details>

## No computador

[`aula03.py`](aula03.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 2](../aula-02-apresentacao-dados-2) | [Início](../README.md) | [Aula 4](../aula-04-medidas-dispersao)
