# Aula 4 – Medidas de dispersão

**Conteúdo:** amplitude, desvio médio absoluto, variância, desvio padrão, fórmula alternativa, propriedades, dados em tabelas e classes, e variância de grupos reunidos.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar por que uma medida de posição não basta;
- calcular amplitude, desvio médio, variância e desvio padrão;
- escolher a fórmula mais prática e usar tabelas de frequências;
- prever o efeito de mudar a unidade ou somar uma constante;
- combinar a dispersão de dois grupos.

**O problema.** As notas $`5,5,5,5`$ e $`0,0,10,10`$ têm a mesma média e a mesma mediana. Mas são duas turmas completamente diferentes. Falta um número que diga **quanto os dados se espalham**.

Nos exemplos e nas questões, os dados são fictícios.

## 1. Amplitude

### Definição

A **amplitude** é a diferença entre o maior e o menor dado: $`A=x_{\max}-x_{\min}`$.

É fácil de calcular e de entender, mas só olha para **dois** dados. Um único valor discrepante a altera por completo, e ela ignora o que acontece no meio.

![Três conjuntos com a mesma média; os dois últimos, com a mesma amplitude](figura-1.png)

Os conjuntos B e C da figura têm amplitude 8. Em B, quase todos estão no centro. Em C, quase todos estão longe dele. É preciso uma medida que use todos os dados.

## 2. Desvios

A ideia natural é medir a distância de cada dado à média. O **desvio** de $`x_i`$ é $`x_i-\bar x`$. Mas a média dos desvios não serve: pelo Teorema 1 da Aula 3, a soma deles é **sempre zero**. Os positivos cancelam os negativos.

Há dois modos de impedir o cancelamento: tomar o módulo ou elevar ao quadrado.

### Definições

- **Desvio médio absoluto:** $`DMA=\frac1n\sum|x_i-\bar x|`$.
- **Variância:** $`\sigma^2=\frac1n\sum(x_i-\bar x)^2`$.
- **Desvio padrão:** $`\sigma=\sqrt{\sigma^2}`$.

A letra $`\sigma`$ é o sigma minúsculo.

**Unidades.** Se os dados estão em minutos, a variância está em minutos **ao quadrado**, o que não se interpreta diretamente. A raiz quadrada devolve a unidade dos dados. Por isso, calcula-se a variância, mas comunica-se o desvio padrão.

**Como ler.** O desvio padrão é uma distância típica entre os dados e a média. Alguns estão mais perto, outros mais longe.

![A variância é a área média dos quadrados dos desvios](figura-2.png)

**Por que o quadrado, e não o módulo?** O quadrado tem álgebra melhor: a fórmula alternativa da Seção 3, a junção de grupos da Seção 6 e boa parte da Estatística dependem dele. O preço é que os desvios grandes pesam mais. O desvio padrão, como a média, **não é resistente** a valores discrepantes.

## 3. Fórmula alternativa

### Teorema 1

```math
\sigma^2=\frac1n\sum x_i^2-\bar x^2 .
```

*A variância é a média dos quadrados menos o quadrado da média.*

**Demonstração.** O Teorema 1 da Aula 3 diz que, para todo $`c`$, $`\sum(x_i-c)^2=\sum(x_i-\bar x)^2+n(\bar x-c)^2`$. Com $`c=0`$, $`\sum x_i^2=n\sigma^2+n\bar x^2`$. Divida por $`n`$. $`\blacksquare`$

Essa forma evita calcular os desvios um a um e é prática quando a média não é inteira. **Cuidado:** use a média exata, em fração. Arredondá-la antes de elevar ao quadrado pode estragar o resultado.

Uma consequência: como $`\sigma^2\ge0`$, a média dos quadrados nunca é menor que o quadrado da média.

## 4. Propriedades

### Proposição 1

*(a) Todas as medidas de dispersão são maiores ou iguais a zero, e valem zero só quando todos os dados são iguais.*

*(b) Se $`y_i=x_i+b`$, as medidas de dispersão não mudam.*

*(c) Se $`y_i=a\,x_i`$, a amplitude, o $`DMA`$ e o desvio padrão são multiplicados por $`|a|`$, e a variância, por $`a^2`$.*

**Demonstração.** (a) São médias de números não negativos. Uma média assim só é zero se todos forem zero, isto é, se $`x_i=\bar x`$ para todo $`i`$. Para a amplitude, $`x_{\max}=x_{\min}`$.

(b) e (c) Se $`y_i=ax_i+b`$, então $`\bar y=a\bar x+b`$ (Aula 3), e $`y_i-\bar y=a(x_i-\bar x)`$: o $`b`$ desaparece. Logo, $`|y_i-\bar y|=|a||x_i-\bar x|`$ e $`(y_i-\bar y)^2=a^2(x_i-\bar x)^2`$. Basta tirar as médias. Para a amplitude, a diferença entre os extremos é multiplicada por $`|a|`$. $`\blacksquare`$

Somar uma constante **desloca** os dados sem espalhá-los. Multiplicar **estica** a escala.

### Teorema 2 (comparação)

```math
DMA\le\sigma\le\frac A2 .
```

**Demonstração.** *Primeira.* Sejam $`d_i=|x_i-\bar x|`$. A média dos $`d_i`$ é o $`DMA`$, e a média dos $`d_i^2`$ é $`\sigma^2`$. A variância dos números $`d_i`$ não é negativa, e pelo Teorema 1 ela é $`\sigma^2-DMA^2`$.

*Segunda.* Seja $`c`$ o ponto médio entre o menor e o maior dado. Nenhum dado está a mais de $`\frac A2`$ de $`c`$. Pelo Teorema 1 da Aula 3, a média minimiza a soma dos quadrados, e

```math
\sigma^2\le\frac1n\sum(x_i-c)^2\le\left(\frac A2\right)^2.\qquad\blacksquare
```

É um bom teste: se o desvio padrão calculado passa da metade da amplitude, há erro na conta.

## 5. Tabelas e classes

Se o valor $`x_i`$ aparece $`n_i`$ vezes, com $`n=\sum n_i`$,

```math
\sigma^2=\frac1n\sum n_i\,(x_i-\bar x)^2=\frac1n\sum n_i\,x_i^2-\bar x^2 .
```

Em dados agrupados em classes, troque $`x_i`$ pelo ponto médio $`m_i`$. O resultado é uma **estimativa**, como a da média.

## 6. Juntar grupos

### Teorema 3

*Dois grupos, de tamanhos $`n_1`$ e $`n_2`$, têm médias $`\bar x_1`$ e $`\bar x_2`$ e variâncias $`\sigma_1^2`$ e $`\sigma_2^2`$. Sejam $`n=n_1+n_2`$ e $`\bar x`$ a média de todos. A variância do conjunto reunido é*

```math
\sigma^2=\frac{n_1\sigma_1^2+n_2\sigma_2^2}n+\frac{n_1(\bar x_1-\bar x)^2+n_2(\bar x_2-\bar x)^2}n .
```

**Demonstração.** No primeiro grupo, a soma dos quadrados das distâncias a $`c=\bar x`$ é $`n_1\sigma_1^2+n_1(\bar x_1-\bar x)^2`$, pelo Teorema 1 da Aula 3. No segundo, a conta é a mesma. Some as duas e divida por $`n`$. $`\blacksquare`$

**Leitura.** A primeira parcela é a variação **dentro** dos grupos. A segunda, a variação **entre** eles. Dois grupos muito homogêneos, mas distantes, formam um conjunto bem disperso. Essa separação é a base da *análise de variância* (ANOVA), usada para comparar grupos.

## 7. Dividir por n ou por n − 1?

Calculadoras e programas mostram dois desvios padrão. O outro é

```math
s=\sqrt{\frac1{n-1}\sum(x_i-\bar x)^2}.
```

- Use $`\sigma`$, com $`n`$, para **descrever** os dados que você tem. É o caso deste curso até aqui.
- Use $`s`$, com $`n-1`$, quando os dados são uma **amostra** e se quer estimar a dispersão da população.

O motivo, em uma frase: na amostra, as distâncias são medidas até a média da própria amostra, que é o ponto que torna a soma dos quadrados a menor possível. Por isso, dividir por $`n`$ tende a subestimar a variância da população, e dividir por $`n-1`$ compensa. Com $`n`$ grande, quase não há diferença.

Em Python, `numpy.std(x)` divide por $`n`$, e `statistics.stdev(x)`, por $`n-1`$. Em planilhas, as funções costumam ser `DESVPAD.P` (com $`n`$) e `DESVPAD.A` (com $`n-1`$).

## 8. Exemplos resolvidos

**Exemplo 1 (passo a passo).** Calcule as medidas de dispersão das faltas $`2,0,3,2,8`$.

A média é 3.

| $`x_i`$ | $`x_i-\bar x`$ | módulo | quadrado |
|---|---|---|---|
| 2 | $`-1`$ | 1 | 1 |
| 0 | $`-3`$ | 3 | 9 |
| 3 | 0 | 0 | 0 |
| 2 | $`-1`$ | 1 | 1 |
| 8 | 5 | 5 | 25 |
| **Soma** | **0** | **10** | **36** |

$`A=8`$, $`DMA=\frac{10}5=2`$, $`\sigma^2=\frac{36}5=7{,}2`$ e $`\sigma\approx2{,}68`$ faltas. Confira o Teorema 2: $`2\le2{,}68\le4`$.

**Exemplo 2 (fórmula alternativa).** Refaça a variância do Exemplo 1.

$`\sum x_i^2=4+0+9+4+64=81`$, e $`\sigma^2=\frac{81}5-3^2=16{,}2-9=7{,}2`$.

**Exemplo 3 (qual máquina?).** Duas máquinas enchem pacotes de 500 g. Em cinco pacotes de cada uma, os pesos foram:

- I: $`498,500,502,500,500`$;
- II: $`490,510,505,495,500`$.

As duas têm média 500 g. As variâncias são $`\frac{4+0+4+0+0}5=1{,}6`$ e $`\frac{100+100+25+25+0}5=50`$, e os desvios padrão, $`1{,}26`$ g e $`7{,}07`$ g. A máquina I é muito mais regular. Em controle de qualidade, a dispersão costuma ser o problema principal: corrigir a média é só girar um botão.

**Exemplo 4 (tabela de frequências).** Calcule o desvio padrão do número de irmãos dos 30 alunos da Aula 1.

| $`x_i`$ | 0 | 1 | 2 | 3 | 4 | 5 | Soma |
|---|---|---|---|---|---|---|---|
| $`n_i`$ | 6 | 11 | 7 | 4 | 1 | 1 | 30 |
| $`n_ix_i`$ | 0 | 11 | 14 | 12 | 4 | 5 | 46 |
| $`n_ix_i^2`$ | 0 | 11 | 28 | 36 | 16 | 25 | 116 |

$`\sigma^2=\frac{116}{30}-\left(\frac{46}{30}\right)^2=\frac{3480-2116}{900}=\frac{1364}{900}\approx1{,}516`$, e $`\sigma\approx1{,}23`$ irmão.

**Exemplo 5 (classes).** Estime o desvio padrão dos 40 tempos da Aula 2 pela tabela em classes, e compare com o exato.

Com os pontos médios $`5,15,\dots,65`$ e as frequências $`4,12,10,7,4,2,1`$, $`\sum n_im_i=1050`$ e $`\sum n_im_i^2=36\,000`$. Então, $`\sigma^2\approx\frac{36\,000}{40}-26{,}25^2=210{,}94`$, e $`\sigma\approx14{,}5`$ min.

Com os dados originais, $`\sum x_i^2=33\,990`$ e $`\sigma^2=849{,}75-25{,}55^2=196{,}95`$: $`\sigma\approx14{,}0`$ min. A estimativa é boa.

Na Figura 3, a faixa de $`\bar x-\sigma\approx11{,}5`$ a $`\bar x+\sigma\approx39{,}6`$ contém 27 dos 40 alunos (67,5%), e a faixa de dois desvios padrão para cada lado, 38 (95%).

![Os tempos e as faixas de um e dois desvios padrão](figura-3.png)

**Exemplo 6 (mudança de unidade).** As temperaturas de um mês têm desvio padrão de 3 °C. Quanto é em °F? Os salários de uma empresa têm desvio padrão de 400 reais, e todos recebem 10% mais 50 reais. Qual é o novo?

$`F=1{,}8C+32`$: $`1{,}8\cdot3=5{,}4`$ °F. O 32 não entra. Nos salários, $`1{,}1\cdot400=440`$ reais. Os 50 reais iguais para todos não mudam a dispersão, mas o aumento percentual sim: ele **aumenta a desigualdade** em reais.

**Exemplo 7 (juntar turmas).** A turma A, de 20 alunos, tem média $`6{,}0`$ e desvio padrão $`1{,}5`$. A turma B, de 30, tem média $`7{,}5`$ e desvio padrão $`1{,}0`$. Calcule o desvio padrão geral.

A média geral é $`6{,}9`$ (Aula 3). Dentro: $`\frac{20\cdot2{,}25+30\cdot1}{50}=1{,}5`$. Entre: $`\frac{20\cdot0{,}9^2+30\cdot0{,}6^2}{50}=0{,}54`$. Total: $`\sigma^2=2{,}04`$ e $`\sigma\approx1{,}43`$.

![A variância total é a de dentro mais a de entre](figura-4.png)

**Exemplo 8 (recuperar as somas).** De 25 dados, sabe-se só que $`\bar x=10`$ e $`\sigma=3`$. Calcule $`\sum x_i`$ e $`\sum x_i^2`$.

$`\sum x_i=250`$. Pelo Teorema 1, $`\sum x_i^2=25\,(9+100)=2725`$. Com essas duas somas, é possível corrigir um dado errado sem ter a lista.

**Exemplo 9 (um dado discrepante).** Retire o 8 do Exemplo 1 e recalcule.

Em $`2,0,3,2`$, a média é $`1{,}75`$ e $`\sigma^2=\frac{17}4-1{,}75^2=1{,}1875`$, com $`\sigma\approx1{,}09`$. Um só aluno respondia por mais da metade do desvio padrão. Antes de descartar um valor assim, investigue-o: pode ser erro de digitação ou justamente o caso mais importante.

**Exemplo 10 (amostra).** As faltas do Exemplo 1 são uma amostra de uma turma grande. Estime o desvio padrão da turma.

$`s=\sqrt{\frac{36}4}=3`$ faltas, maior que $`\sigma\approx2{,}68`$.

## 9. Erros comuns

- **Dizer que a média dos desvios mede a dispersão.** Ela é sempre zero.
- **Confundir** $`\sum x_i^2`$ com $`\left(\sum x_i\right)^2`$.
- **Esquecer a raiz.** $`7{,}2`$ é a variância. O desvio padrão é $`2{,}68`$.
- **Arredondar a média cedo demais** na fórmula alternativa.
- **Somar desvios padrão** de dois grupos. Nem a média deles dá a resposta: falta a variação entre os grupos.
- **Achar que média maior implica dispersão maior.** São informações independentes.
- **Interpretar $`\sigma`$ como desvio máximo.** É um desvio típico, e vários dados estão além dele.

## 10. Resumo

- $`A=x_{\max}-x_{\min}`$, $`DMA=\frac1n\sum|x_i-\bar x|`$ e $`\sigma^2=\frac1n\sum(x_i-\bar x)^2`$.
- $`\sigma^2=`$ média dos quadrados menos quadrado da média.
- $`\sigma`$ tem a unidade dos dados. Somar constante não o altera, e multiplicar por $`a`$ o multiplica por $`|a|`$.
- $`DMA\le\sigma\le\frac A2`$.
- Variância total = dentro dos grupos + entre os grupos.
- Para estimar a partir de uma amostra, divida por $`n-1`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) o desvio padrão pode ser negativo;  
   (b) se o desvio padrão é zero, todos os dados são iguais;  
   (c) somar 10 pontos a todas as notas aumenta o desvio padrão em 10;  
   (d) a variância tem a mesma unidade dos dados;  
   (e) um conjunto de média maior tem desvio padrão maior.
2. Calcule a amplitude, o $`DMA`$, a variância e o desvio padrão de $`3,7,5,9,6`$.
3. Sem fazer contas, coloque em ordem crescente de desvio padrão: (a) $`8,10,10,12`$; (b) $`10,10,10,10`$; (c) $`8,8,12,12`$; (d) $`9,10,10,11`$.
4. Os comprimentos de trilhas, em quilômetros, têm desvio padrão $`0{,}3`$ e variância $`0{,}09`$. Quanto valem em metros?

**Nível 2: aplicação**

5. Em 20 jogos, um time marcou 0 gol em 5 jogos, 1 em 8, 2 em 4, 3 em 2 e 4 em 1. Calcule a variância e o desvio padrão.
6. Estime o desvio padrão das notas de 50 alunos: $`[0,2)`$: 6; $`[2,4)`$: 14; $`[4,6)`$: 16; $`[6,8)`$: 10; $`[8,10)`$: 4.
7. Os prazos de entrega de dois fornecedores, em dias, foram P: $`4,5,6,5,5`$ e Q: $`2,8,5,3,7`$. Compare médias e desvios padrão. Qual você escolheria se um atraso parasse a sua produção?
8. De 40 dados, sabe-se que $`\bar x=12`$ e $`\sigma=2`$. Calcule $`\sum x_i`$ e $`\sum x_i^2`$. Descobriu-se depois que um dado registrado como 12 era, na verdade, 20. Calcule a média e a variância corretas.
9. Um grupo de 10 pessoas tem média de idade 20 e desvio padrão 2. Outro, também de 10, tem média 30 e desvio padrão 2. Calcule o desvio padrão do grupo reunido e explique por que é tão maior.

**Nível 3: demonstração**

10. Prove que $`\sigma^2=\frac1{2n^2}\sum_{i=1}^n\sum_{j=1}^n(x_i-x_j)^2`$. O que essa fórmula diz sobre a variância, sem mencionar a média?
11. Inclui-se, em um conjunto de $`n`$ dados, um novo dado **igual à média**. Prove que a variância passa a ser $`\frac n{n+1}\sigma^2`$.
12. Todos os dados estão em $`[a,b]`$. Prove que $`\sigma^2\le(b-\bar x)(\bar x-a)`$. Quando há igualdade? Use o resultado para decidir se notas de 0 a 10 com média 9 podem ter desvio padrão 4. *Sugestão:* $`(b-x_i)(x_i-a)\ge0`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: é uma raiz quadrada, e $`\sigma\ge0`$. (b) Verdadeira: Proposição 1(a). (c) Falsa: somar uma constante não o altera. (d) Falsa: a unidade é elevada ao quadrado. (e) Falsa: $`100,100`$ tem média 100 e dispersão zero, e $`0,10`$ tem média 5 e desvio padrão 5.
2. $`\bar x=6`$. Desvios: $`-3,1,-1,3,0`$. $`A=6`$, $`DMA=\frac85=1{,}6`$, $`\sigma^2=\frac{20}5=4`$ e $`\sigma=2`$.
3. (b), (d), (a), (c). Todos têm média 10. As variâncias são $`0`$; $`0{,}5`$; $`2`$; $`4`$.
4. $`\sigma=0{,}3\cdot1000=300`$ m. A variância é multiplicada por $`1000^2`$: $`0{,}09\cdot10^6=90\,000`$ m². Confere: $`300^2`$.
5. $`\bar x=1{,}3`$. $`\sum n_ix_i^2=0+8+16+18+16=58`$. $`\sigma^2=\frac{58}{20}-1{,}69=1{,}21`$, e $`\sigma=1{,}1`$ gol.
6. Com os pontos médios, $`\bar x\approx4{,}68`$ (Aula 3) e $`\sum n_im_i^2=6+126+400+490+324=1346`$. $`\sigma^2\approx26{,}92-21{,}9024=5{,}0176`$, e $`\sigma\approx2{,}24`$.
7. As duas médias são 5 dias. $`\sigma_P^2=\frac{1+0+1+0+0}5=0{,}4`$ e $`\sigma_P\approx0{,}63`$. $`\sigma_Q^2=\frac{9+9+0+4+4}5=5{,}2`$ e $`\sigma_Q\approx2{,}28`$. P é previsível: melhor quando o atraso custa caro.
8. $`\sum x_i=480`$ e $`\sum x_i^2=40\,(4+144)=5920`$. Corrigindo: $`\sum x_i=488`$ e $`\sum x_i^2=5920-144+400=6176`$. A média é $`12{,}2`$, e a variância, $`\frac{6176}{40}-12{,}2^2=154{,}4-148{,}84=5{,}56`$.
9. A média é 25. Dentro: 4. Entre: $`\frac{10\cdot25+10\cdot25}{20}=25`$. $`\sigma^2=29`$ e $`\sigma\approx5{,}39`$. Quase toda a variância vem da distância entre as médias dos grupos.
10. Fixe $`j`$ e use o Teorema 1 da Aula 3 com $`c=x_j`$: $`\sum_i(x_i-x_j)^2=n\sigma^2+n(\bar x-x_j)^2`$. Some em $`j`$: $`n\cdot n\sigma^2+n\cdot n\sigma^2=2n^2\sigma^2`$. A variância é metade da média dos quadrados das diferenças entre **todos os pares** de dados. Mede o quanto os dados diferem entre si.
11. A nova média é $`\frac{n\bar x+\bar x}{n+1}=\bar x`$. Os desvios antigos não mudam, e o novo é zero. A soma dos quadrados continua $`n\sigma^2`$, agora dividida por $`n+1`$.
12. Expandindo, $`(b-x_i)(x_i-a)=(a+b)x_i-x_i^2-ab\ge0`$. Tirando a média, $`(a+b)\bar x-\frac1n\sum x_i^2-ab\ge0`$. Como $`\frac1n\sum x_i^2=\sigma^2+\bar x^2`$, $`\sigma^2\le(a+b)\bar x-\bar x^2-ab=(b-\bar x)(\bar x-a)`$. Há igualdade quando cada dado é $`a`$ ou $`b`$. Com $`a=0`$, $`b=10`$ e $`\bar x=9`$, $`\sigma^2\le1\cdot9=9`$, e $`\sigma\le3`$: não pode ser 4.

</details>

## No computador

[`aula04.py`](aula04.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 3](../aula-03-medidas-posicao) | [Início](../README.md)
