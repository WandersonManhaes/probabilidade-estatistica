# Aula 2 – Apresentação de dados: classes, histogramas e ramo e folhas

**Conteúdo:** classes, distribuição de frequências agrupadas, histograma, densidade, polígono de frequências, ogiva, diagrama de ramo e folhas e gráfico de linhas.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- agrupar dados em classes bem definidas;
- construir e ler histogramas, inclusive com classes de amplitudes diferentes;
- usar a ogiva para estimar porcentagens e valores;
- construir diagramas de ramo e folhas e comparar dois grupos;
- representar dados observados ao longo do tempo.

**Por que isso importa.** Na Aula 1, cada valor tinha a sua linha na tabela. Com tempos, alturas ou rendas, quase todos os valores são diferentes, e essa tabela seria tão longa quanto a lista de dados. A saída é agrupar.

## 1. Classes

Os dados desta aula são **fictícios**: o tempo, em minutos, que 40 alunos levam de casa à escola. Já estão em ordem crescente (o **rol**).

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 7 | 8 | 9 | 10 | 11 | 12 | 12 | 13 | 14 |
| 15 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 22 |
| 23 | 25 | 25 | 26 | 27 | 28 | 30 | 31 | 33 | 34 |
| 35 | 37 | 38 | 40 | 42 | 45 | 47 | 52 | 55 | 63 |

### Definição

**Classes** são intervalos em que se agrupam os valores. Elas precisam ser

- **exaustivas:** todo dado pertence a alguma classe;
- **exclusivas:** nenhum dado pertence a duas classes.

Usaremos intervalos fechados à esquerda e abertos à direita: $`[10,20)`$ contém o 10 e não contém o 20. Muitos livros escrevem $`10\vdash20`$.

A **amplitude da classe** $`[a,b)`$ é $`h=b-a`$, e o **ponto médio** é $`\frac{a+b}2`$. A **amplitude total** dos dados é a diferença entre o maior e o menor valor. Aqui, $`63-5=58`$.

### Como escolher

1. **Número de classes.** Não há número certo. Poucas classes escondem a forma dos dados, e muitas classes mostram só ruído. Um ponto de partida é $`k\approx\sqrt n`$, ou a regra de Sturges, $`k\approx1+\log_2n`$. Para $`n=40`$, as duas dão cerca de 6.
2. **Amplitude.** Divida a amplitude total por $`k`$ e **arredonde para cima**, até um número cômodo. $`\frac{58}6\approx9{,}7`$, e usamos $`h=10`$.
3. **Início.** Comece em um número cômodo, menor ou igual ao menor dado. Aqui, 0.
4. **Confira** se o maior dado cabe na última classe.

Com início em 0 e $`h=10`$, são necessárias 7 classes para chegar ao 63.

| Tempo (min) | $`n_i`$ | % | $`N_i`$ | % acumulada |
|---|---|---|---|---|
| $`[0,10)`$ | 4 | 10,0 | 4 | 10,0 |
| $`[10,20)`$ | 12 | 30,0 | 16 | 40,0 |
| $`[20,30)`$ | 10 | 25,0 | 26 | 65,0 |
| $`[30,40)`$ | 7 | 17,5 | 33 | 82,5 |
| $`[40,50)`$ | 4 | 10,0 | 37 | 92,5 |
| $`[50,60)`$ | 2 | 5,0 | 39 | 97,5 |
| $`[60,70)`$ | 1 | 2,5 | 40 | 100,0 |
| **Total** | **40** | **100,0** | | |

**O que se ganha e o que se perde.** A tabela mostra que mais da metade dos alunos leva de 10 a 30 minutos. Mas não diz mais quais são os 12 tempos da segunda classe. Agrupar **perde informação**, e contas feitas só com a tabela são aproximadas.

![Os mesmos dados com três amplitudes de classe](figura-1.png)

## 2. Histograma

O **histograma** é formado por retângulos **encostados**, um por classe, com a base sobre a classe. O que representa a frequência é a **área**.

### Definição (densidade)

A **densidade** da classe $`i`$, de frequência relativa $`f_i`$ e amplitude $`h_i`$, é

```math
d_i=\frac{f_i}{h_i}.
```

É a proporção de dados **por unidade** da variável. No histograma de densidade, $`d_i`$ é a altura do retângulo.

### Proposição 1

*No histograma de densidade, a área de cada retângulo é a frequência relativa da classe, e a área total é 1.*

**Demonstração.** A área é $`h_i\cdot d_i=h_i\cdot\frac{f_i}{h_i}=f_i`$. A soma dos $`f_i`$ é 1 (Aula 1). $`\blacksquare`$

**Classes de mesma amplitude.** Se todas têm amplitude $`h`$, as alturas $`\frac{f_i}h`$ são proporcionais às frequências. Nesse caso, e **só** nesse, pode-se usar $`n_i`$ ou $`f_i`$ como altura: o desenho é o mesmo, muda a escala.

**Classes de amplitudes diferentes.** É obrigatório usar a densidade. Junte as três últimas classes da tabela em $`[40,70)`$, com 7 alunos. Se a altura fosse a frequência, esse retângulo teria área maior que qualquer outro, e pareceria que essa classe reúne mais alunos que todas as outras, uma a uma. Na verdade, são só 17,5%.

![Classes desiguais: com a frequência e com a densidade](figura-2.png)

**Histograma não é gráfico de colunas.** No de colunas, há categorias ou valores isolados, com espaço entre elas, e conta a altura. No histograma, há uma escala contínua, sem espaços, e conta a área.

## 3. Polígono de frequências

Com classes de mesma amplitude $`h`$, ligue os pontos (ponto médio, frequência). Nas pontas, acrescente uma classe vazia de cada lado, para que a linha comece e termine no eixo.

### Proposição 2

*Com classes de mesma amplitude, a área sob o polígono de frequências é igual à área do histograma.*

**Demonstração.** Entre dois pontos médios vizinhos, a distância é $`h`$. A área sob o segmento é a do trapézio de alturas $`y_i`$ e $`y_{i+1}`$: $`h\cdot\frac{y_i+y_{i+1}}2`$. Ao somar todos os trapézios, inclusive os das classes vazias, cada $`y_i`$ aparece duas vezes, uma em cada trapézio vizinho. O total é $`h\sum y_i`$, a área do histograma. $`\blacksquare`$

![Histograma com o polígono de frequências, e a ogiva](figura-3.png)

## 4. Ogiva

A **ogiva** é o gráfico da frequência acumulada relativa. Marca-se 0% no início da primeira classe e, no **limite superior** de cada classe, a porcentagem acumulada. Ligam-se os pontos por segmentos.

**Por que no limite superior?** A tabela garante que 40% dos dados são menores que 20. Isso é um fato sobre o 20, e não sobre o ponto médio 15.

### Estimar com a ogiva

Ligar os pontos por segmentos equivale a supor que os dados se distribuem **de modo uniforme** dentro de cada classe. Se $`x`$ está na classe $`[a,a+h)`$, de frequência relativa $`f`$, e $`F_a`$ é a acumulada até $`a`$, a estimativa da proporção de dados menores que $`x`$ é

```math
F(x)=F_a+\frac{x-a}h\cdot f .
```

De trás para frente, o valor abaixo do qual está uma proporção $`p`$ é

```math
x=a+\frac{p-F_a}f\cdot h ,
```

em que $`[a,a+h)`$ é a classe na qual a acumulada passa por $`p`$.

## 5. Ramo e folhas

O diagrama de **ramo e folhas**, de John Tukey, agrupa **sem perder** os dados. Cada número se parte em dois: o último algarismo é a **folha**, e o que vem antes é o **ramo**.

```
Ramo | Folhas              (1 | 5 significa 15 min)
  0  | 5 7 8 9
  1  | 0 1 2 2 3 4 5 5 6 7 8 9
  2  | 0 1 2 2 3 5 5 6 7 8
  3  | 0 1 3 4 5 7 8
  4  | 0 2 5 7
  5  | 2 5
  6  | 3
```

Deitado, tem a forma do histograma com $`h=10`$. Três cuidados: folhas em ordem e alinhadas, ramos sem dados escritos mesmo assim, e a **chave** de leitura informada.

Serve para conjuntos pequenos, até uns 100 dados. Para comparar dois grupos, usa-se o mesmo ramo, com um grupo de cada lado (Exemplo 8).

## 6. Formas de uma distribuição

O histograma e o ramo e folhas mostram a forma:

- **simétrica:** os dois lados são parecidos;
- **assimétrica à direita:** cauda longa para os valores altos. É o caso dos tempos desta aula, e costuma ser o da renda;
- **assimétrica à esquerda:** cauda longa para os valores baixos, como em notas de uma prova fácil;
- **bimodal:** dois picos, sinal frequente de dois grupos misturados.

Um valor muito afastado dos demais merece verificação: pode ser erro de registro ou um caso especial.

## 7. Dados ao longo do tempo

Uma **série temporal** é uma sequência de observações em datas sucessivas. Usa-se o **gráfico de linhas**: datas no eixo horizontal, na ordem e com espaçamento proporcional ao tempo, e valores no vertical.

![Consumo mensal de água de uma escola, dados fictícios](figura-4.png)

O que se procura: **tendência** (sobe ou desce ao longo do período), **sazonalidade** (padrão que se repete, como a queda nas férias) e valores fora do comum.

No gráfico de linhas, o eixo vertical pode não começar no zero, porque se lê a variação, e não uma altura. Mas o corte precisa estar visível, e não deve exagerar mudanças pequenas.

**Não use** linhas para categorias sem ordem: o segmento entre "ônibus" e "bicicleta" não significa nada.

## 8. Exemplos resolvidos

**Exemplo 1 (definir classes).** São 60 medidas, de 12,3 a 47,8, e queremos 6 classes. Defina-as.

Amplitude total: $`35{,}5`$. $`\frac{35{,}5}6\approx5{,}9`$, e tomamos $`h=6`$, com início em 12. As classes vão de $`[12,18)`$ a $`[42,48)`$, e o 47,8 está incluído.

**Exemplo 2 (fronteiras).** Em que classes da nossa tabela estão os tempos 20 e 39,9?

$`20\in[20,30)`$, e não em $`[10,20)`$. $`39{,}9\in[30,40)`$.

**Exemplo 3 (leitura).** Que porcentagem dos alunos leva menos de 30 minutos? E 40 minutos ou mais?

65%, pela acumulada até 30. E $`100\%-82{,}5\%=17{,}5\%`$, que são 7 alunos.

**Exemplo 4 (densidade).** Calcule e interprete a densidade da classe $`[20,30)`$.

$`\frac{0{,}25}{10}=0{,}025`$ por minuto. Nessa faixa, cada minuto reúne, em média, 2,5% dos alunos.

**Exemplo 5 (classes desiguais).** Em uma empresa com 100 funcionários (dados fictícios), os salários, em salários mínimos, são: 40 em $`[1,2)`$, 25 em $`[2,3)`$, 20 em $`[3,5)`$ e 15 em $`[5,10)`$. Calcule as alturas do histograma.

$`\frac{0{,}40}1=0{,}40`$; $`\frac{0{,}25}1=0{,}25`$; $`\frac{0{,}20}2=0{,}10`$; $`\frac{0{,}15}5=0{,}03`$. A soma das áreas é $`0{,}40+0{,}25+0{,}20+0{,}15=1`$.

**Exemplo 6 (ogiva).** Só com a tabela, estime a porcentagem de alunos que levam menos de 35 minutos. Compare com o valor exato.

$`F(35)=65\%+\frac{35-30}{10}\cdot17{,}5\%=73{,}75\%`$. No rol, são 30 dos 40 alunos: 75%. A estimativa é boa, e não é exata.

**Exemplo 7 (ogiva ao contrário).** Estime o tempo abaixo do qual estão 80% dos alunos.

A acumulada passa por 80% na classe $`[30,40)`$: $`x=30+\frac{80-65}{17{,}5}\cdot10\approx38{,}6`$ minutos.

**Exemplo 8 (comparar grupos).** As notas de duas turmas (fictícias) estão abaixo. Compare-as.

```
 Turma A | Ramo | Turma B     (4 | 2 significa 4,2)
         |  3   | 5
     8 2 |  4   | 0
     9 5 |  5   | 1
   6 4 1 |  6   | 2
     3 0 |  7   | 2 5 7
       1 |  8   | 0 4
         |  9   | 1
```

São 10 notas em cada turma. As da A se concentram entre 5 e 7. As da B vão de 3,5 a 9,1, mais espalhadas. Com nota 7,0 ou mais, há 3 alunos na A e 6 na B. Repare que as folhas da esquerda crescem **a partir do ramo**.

**Exemplo 9 (variação percentual).** Um consumo passou de 160 para 200 e, no mês seguinte, voltou a 160. Calcule as variações percentuais.

$`\frac{200-160}{160}=25\%`$ e $`\frac{160-200}{200}=-20\%`$. As porcentagens são diferentes porque as **bases** são diferentes.

## 9. Erros comuns

- **Escrever classes como 0 a 10, 10 a 20, 20 a 30.** O 10 fica em duas. Indique que lado é fechado.
- **Deixar buracos:** 1 a 5, 7 a 12.
- **Usar frequência como altura com classes desiguais.**
- **Separar os retângulos do histograma.**
- **Marcar a ogiva no ponto médio.**
- **Tratar estimativas da ogiva como valores exatos.**
- **Somar variações percentuais de períodos seguidos.** No Exemplo 9, $`25\%-20\%=5\%`$, e a variação total foi zero.

## 10. Resumo

- Classes exaustivas e exclusivas, do tipo $`[a,b)`$. Cerca de $`\sqrt n`$ classes, com limites cômodos.
- No histograma, a área é a frequência. A altura é $`d_i=\frac{f_i}{h_i}`$.
- A ogiva usa os limites superiores e permite estimar porcentagens por interpolação.
- Ramo e folhas mostra a forma e conserva os dados.
- Gráfico de linhas é para séries no tempo.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) em qualquer histograma, a classe mais alta é a de maior frequência;  
   (b) o diagrama de ramo e folhas permite recuperar os dados;  
   (c) quanto mais classes, melhor é o histograma;  
   (d) a ogiva nunca desce;  
   (e) um dado igual a 30 pertence à classe $`[20,30)`$.
2. O que há de errado em cada divisão em classes, para idades em anos completos? (a) 0 a 10, 10 a 20, 20 a 30; (b) 0 a 9, 11 a 19, 20 a 29; (c) 10 a 19, 20 a 29, com dados de 8 a 27.
3. Escolha o gráfico adequado: (a) altura de 200 pessoas; (b) número de matrículas de 2010 a 2025; (c) esporte preferido; (d) notas de 25 alunos, sem perder os valores.
4. Em um histograma de densidade, uma classe tem amplitude 5 e altura 0,04. Que porcentagem dos dados ela contém?

**Nível 2: aplicação**

5. As temperaturas máximas de 24 dias, em °C (dados fictícios), foram: 24,3; 25,1; 25,8; 26,0; 26,4; 26,9; 27,2; 27,5; 27,9; 28,0; 28,1; 28,3; 28,6; 28,8; 29,0; 29,4; 29,7; 30,1; 30,5; 30,8; 31,2; 31,9; 32,4; 33,6. Monte a tabela completa com classes de amplitude 2, a partir de 24.
6. Faça o ramo e folhas dos dados da Questão 5, com a parte inteira como ramo.
7. Com a tabela da Questão 5 e a ogiva, estime: (a) a porcentagem de dias com máxima abaixo de 29 °C, e compare com o valor exato; (b) a temperatura abaixo da qual estão 25% dos dias.
8. O tempo de serviço de 80 funcionários, em anos, é: 16 em $`[0,2)`$, 24 em $`[2,5)`$, 20 em $`[5,10)`$ e 20 em $`[10,20)`$. Calcule as densidades. Em que classes a concentração por ano é maior?
9. As vendas de uma loja foram 250, 300 e 270 unidades em três meses seguidos. Calcule as variações percentuais mês a mês e a do período inteiro.

**Nível 3: demonstração**

10. Sejam $`a`$ um número menor ou igual a todos os dados e $`h>0`$. Prove que cada dado $`x`$ pertence a exatamente uma das classes $`[a+jh,\,a+(j+1)h)`$, com $`j=0,1,2,\dots`$
11. Duas classes vizinhas têm amplitudes $`h_1`$ e $`h_2`$ e densidades $`d_1`$ e $`d_2`$. Elas são reunidas em uma só. Prove que a nova densidade é $`\frac{h_1d_1+h_2d_2}{h_1+h_2}`$ e diga quando ela é a média simples.
12. Prove que a inclinação da ogiva em cada classe é a densidade da classe.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: com classes desiguais, a mais alta é a de maior **densidade**. (b) Verdadeira: ramo e folha juntos formam o número, na precisão usada. (c) Falsa: com classes demais, cada uma tem poucos dados e só se vê ruído. (d) Verdadeira: acumulada não diminui. (e) Falsa: pertence à classe que começa em 30.
2. (a) As idades 10 e 20 estão em duas classes. (b) A idade 10 não está em nenhuma. (c) As idades 8 e 9 ficam de fora.
3. (a) Histograma. (b) Gráfico de linhas. (c) Colunas. (d) Ramo e folhas.
4. $`5\cdot0{,}04=0{,}20`$: 20%.
5. Frequências: $`[24,26)`$: 3; $`[26,28)`$: 6; $`[28,30)`$: 8; $`[30,32)`$: 5; $`[32,34)`$: 2. Em porcentagem: 12,5; 25,0; 33,3; 20,8; 8,3 (soma 99,9, pelo arredondamento). Acumuladas: 3, 9, 17, 22, 24. Em porcentagem: 12,5; 37,5; 70,8; 91,7; 100,0.
6. 24: 3. 25: 1 8. 26: 0 4 9. 27: 2 5 9. 28: 0 1 3 6 8. 29: 0 4 7. 30: 1 5 8. 31: 2 9. 32: 4. 33: 6. A chave é, por exemplo, "24 | 3 significa 24,3 °C".
7. (a) $`37{,}5\%+\frac{29-28}2\cdot33{,}33\%\approx54{,}2\%`$. Exato: 14 dias em 24, ou 58,3%. (b) $`26+\frac{25-12{,}5}{25}\cdot2=27`$ °C.
8. $`f`$: 0,20; 0,30; 0,25; 0,25. Densidades: 0,10; 0,10; 0,05; 0,025. A concentração é maior, e igual, nas duas primeiras, embora a segunda tenha mais gente.
9. $`+20\%`$ e $`-10\%`$. No período, $`\frac{270-250}{250}=+8\%`$. Confere com $`1{,}20\cdot0{,}90=1{,}08`$.
10. Seja $`j`$ o maior inteiro com $`j\le\frac{x-a}h`$. Como $`x\ge a`$, $`j\ge0`$. Pela escolha de $`j`$, $`j\le\frac{x-a}h<j+1`$, ou seja, $`a+jh\le x<a+(j+1)h`$, e $`x`$ está na classe $`j`$. Se estivesse também na classe $`i`$, então $`i\le\frac{x-a}h<i+1`$, e $`i`$ também seria o maior inteiro que não passa de $`\frac{x-a}h`$. Logo $`i=j`$.
11. As frequências relativas são $`h_1d_1`$ e $`h_2d_2`$. A classe reunida tem frequência $`h_1d_1+h_2d_2`$ e amplitude $`h_1+h_2`$. Dividindo, obtém-se a fórmula. A diferença para $`\frac{d_1+d_2}2`$ é $`\frac{(h_1-h_2)(d_1-d_2)}{2(h_1+h_2)}`$, que é zero quando $`h_1=h_2`$ ou $`d_1=d_2`$.
12. Na classe $`[a,a+h)`$, a ogiva vai do ponto $`(a,F_a)`$ ao ponto $`(a+h,F_a+f)`$. A inclinação é $`\frac{(F_a+f)-F_a}{(a+h)-a}=\frac fh`$, a densidade.

</details>

## No computador

[`aula02.py`](aula02.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 1](../aula-01-apresentacao-dados-1) | [Início](../README.md) | [Aula 3](../aula-03-medidas-posicao)
