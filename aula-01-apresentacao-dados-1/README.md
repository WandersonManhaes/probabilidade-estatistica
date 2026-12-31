# Aula 1 – Apresentação de dados: variáveis e tabelas

**Conteúdo:** população e amostra, tipos de variáveis, distribuição de frequências para dados qualitativos e quantitativos discretos, frequência acumulada, arredondamento, gráficos de colunas e de setores.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- identificar a população, a amostra e as variáveis de uma pesquisa;
- classificar variáveis em qualitativas (nominais ou ordinais) e quantitativas (discretas ou contínuas);
- construir e ler tabelas com frequências absolutas, relativas e acumuladas;
- escolher e construir o gráfico adequado;
- reconhecer gráficos que enganam.

## 1. Pesquisa estatística

A Estatística trata de coletar, organizar e interpretar dados para responder a perguntas.

- **População:** conjunto de todos os elementos sobre os quais se quer uma conclusão. Pode ser de pessoas, mas também de empresas, peças, dias ou poços de água.
- **Amostra:** parte da população que é de fato observada.
- **Censo:** pesquisa que observa a população inteira.
- **Variável:** característica observada em cada elemento.

Quem define a população é a **pergunta**. Para saber o tempo médio de espera em um posto de saúde, a população é a dos atendimentos daquele posto, e não a dos moradores da cidade.

**Por que usar amostras?** Custam menos e são mais rápidas. Às vezes são a única opção: para medir a duração de lâmpadas, é preciso queimá-las.

**O que faz uma boa amostra?** O modo de escolher pesa mais que o tamanho. Se cada elemento é escolhido por **sorteio**, dá para medir o erro que se comete. Perguntar só a quem passa na porta de uma academia, por exemplo, distorce uma pesquisa sobre atividade física, por maior que seja o número de respostas.

## 2. Tipos de variáveis

| Tipo | Subtipo | O que são os valores | Exemplos |
|---|---|---|---|
| Qualitativa | nominal | categorias sem ordem | cor, bairro, meio de transporte |
| Qualitativa | ordinal | categorias com ordem | escolaridade, "ruim/regular/bom" |
| Quantitativa | discreta | números isolados, em geral de contagem | irmãos, defeitos, gols |
| Quantitativa | contínua | qualquer número de um intervalo, em geral de medida | altura, tempo, temperatura |

Dois cuidados:

- **Nem todo número é variável quantitativa.** CEP, CPF e número da camisa são rótulos. O teste é perguntar se faz sentido somar ou calcular a média.
- **O tipo depende de como se pergunta.** "Qual é a sua idade?" dá uma variável quantitativa. "Qual é a sua faixa etária?" dá uma qualitativa ordinal.

Uma medida contínua é sempre arredondada. Quando a balança marca 65,5 kg, com uma casa decimal, a massa está entre 65,45 kg e 65,55 kg.

## 3. Dados qualitativos: tabela de frequências

Uma escola perguntou a 30 alunos sorteados o meio de transporte e o número de irmãos. Os dados são **fictícios**. Na tabela, O = ônibus, P = a pé, B = bicicleta e C = carro, e o número é o de irmãos.

| | | | | | |
|---|---|---|---|---|---|
| O 1 | P 0 | O 2 | B 1 | P 3 | O 1 |
| C 0 | O 2 | P 1 | B 1 | O 4 | P 2 |
| O 1 | B 0 | O 3 | P 1 | C 0 | O 2 |
| P 1 | B 2 | O 1 | P 3 | O 0 | B 1 |
| P 2 | O 5 | P 1 | C 3 | O 2 | B 0 |

Nesse formato, os dados não respondem a nada. Contamos.

### Definição

Seja $`n`$ o número de observações.

- **Frequência absoluta** $`n_i`$: quantas vezes aparece a categoria $`i`$.
- **Frequência relativa** $`f_i=\dfrac{n_i}{n}`$, muitas vezes escrita em porcentagem.

| Transporte | $`n_i`$ | $`f_i`$ | % |
|---|---|---|---|
| Ônibus | 12 | 0,40 | 40,0 |
| A pé | 9 | 0,30 | 30,0 |
| Bicicleta | 6 | 0,20 | 20,0 |
| Carro | 3 | 0,10 | 10,0 |
| **Total** | **30** | **1,00** | **100,0** |

### Proposição 1

*Se cada elemento está em exatamente uma de $`k`$ categorias, então $`\sum_{i=1}^{k} n_i=n`$ e $`\sum_{i=1}^{k} f_i=1`$.*

**Demonstração.** Cada um dos $`n`$ elementos é contado uma vez, e só uma, em algum $`n_i`$. Logo a soma dos $`n_i`$ é $`n`$. Dividindo por $`n`$, $`\sum f_i=\frac1n\sum n_i=1`$. $`\blacksquare`$

A hipótese importa. Se o aluno pudesse marcar **dois** transportes, a soma passaria de 100%.

**Para que serve a frequência relativa?** Para comparar grupos de tamanhos diferentes. Dizer que 18 alunos foram aprovados em uma turma e 21 em outra não informa qual foi melhor, sem os totais (Exemplo 7).

## 4. Arredondamento

Regra usada neste curso: olhe o primeiro algarismo descartado. Se for 0, 1, 2, 3 ou 4, mantenha o anterior. Se for 5, 6, 7, 8 ou 9, some 1 ao anterior.

Assim, $`\frac{11}{30}=36{,}666\ldots\%`$ vira 36,7%, e $`\frac{4}{30}=13{,}333\ldots\%`$ vira 13,3%.

Com valores arredondados, a soma pode dar 99,9% ou 100,1%. **Não é erro de conta**, e não se deve "ajustar" uma parcela para forçar 100. Escreve-se 100,0% no total, porque a soma exata é essa, com uma nota sobre o arredondamento.

Outra regra prática: arredonde **só no fim**. Contas feitas com números já arredondados acumulam erro.

## 5. Dados quantitativos discretos

Com poucos valores diferentes, a tabela é a mesma, com os valores em ordem crescente. A ordem permite uma nova coluna.

### Definição

A **frequência acumulada** até $`x_i`$ é a quantidade de observações **menores ou iguais** a $`x_i`$:

```math
N_i=n_1+n_2+\cdots+n_i,\qquad F_i=\frac{N_i}{n}.
```

| Irmãos | $`n_i`$ | % | $`N_i`$ | % acumulada |
|---|---|---|---|---|
| 0 | 6 | 20,0 | 6 | 20,0 |
| 1 | 11 | 36,7 | 17 | 56,7 |
| 2 | 7 | 23,3 | 24 | 80,0 |
| 3 | 4 | 13,3 | 28 | 93,3 |
| 4 | 1 | 3,3 | 29 | 96,7 |
| 5 | 1 | 3,3 | 30 | 100,0 |
| **Total** | **30** | **100,0** | | |

As porcentagens da terceira coluna somam 99,9, pelo arredondamento.

**Leitura.** 24 alunos, 80%, têm **no máximo** 2 irmãos. Então 20% têm **mais de** 2.

Repare na linha do 4: a acumulada é $`\frac{29}{30}=96{,}7\%`$. Somando os arredondados, daria $`93{,}3+3{,}3=96{,}6`$. Por isso se divide $`N_i`$ por $`n`$, em vez de somar porcentagens.

### Proposição 2

*As frequências acumuladas nunca diminuem, a última é $`N_k=n`$, e $`n_i=N_i-N_{i-1}`$ para $`i\ge2`$.*

**Demonstração.** $`N_i=N_{i-1}+n_i`$, e $`n_i\ge0`$. Daí vêm a primeira e a última afirmações. E $`N_k`$ é a soma de todos os $`n_i`$, igual a $`n`$ pela Proposição 1. $`\blacksquare`$

Consequência: a tabela acumulada contém a mesma informação que a tabela simples. De uma se recupera a outra (Exemplo 6).

## 6. Gráficos

### Colunas

Uma coluna por categoria, todas com a mesma largura, e **altura proporcional à frequência**. Para variável nominal, ordenar da maior para a menor facilita a leitura. Para variável ordinal, mantém-se a ordem natural.

### Setores

O círculo é o total. O ângulo de cada setor é proporcional à frequência:

```math
\theta_i=360^{\circ}\cdot f_i .
```

![Transporte dos alunos em colunas e em setores](figura-1.png)

O gráfico de setores só serve quando as categorias são **partes de um todo** e são poucas, até umas cinco. Comparar ângulos parecidos é difícil para o olho. Na dúvida, use colunas.

### Variável quantitativa discreta

Usam-se colunas, com uma diferença: o eixo horizontal é uma **escala numérica**. Se nenhum aluno tivesse 4 irmãos, o lugar do 4 ficaria vazio, mas não sumiria. Setores não são adequados, porque perdem a ordem e a distância entre os valores.

![Número de irmãos: frequências simples e acumuladas](figura-2.png)

O gráfico da acumulada tem a forma de escada. Ele sobe em cada valor observado, e o salto é a frequência simples daquele valor.

### Gráficos que enganam

![Os mesmos dados com dois eixos](figura-3.png)

Os dois gráficos mostram 48% e 52%. À esquerda, o eixo começa em 46, e a segunda coluna parece ter o **triplo** da primeira. Em gráfico de colunas, o eixo vertical deve começar no **zero**, porque é a altura inteira que o leitor compara.

Outros sinais de alerta: falta de título ou de unidade, efeito 3D (que deforma os setores), escala com intervalos desiguais e ausência do número de observações.

## 7. Exemplos resolvidos

**Exemplo 1 (elementos da pesquisa).** Um município com 4200 domicílios sorteou 350 e anotou, em cada um, a origem da água, o número de moradores e o consumo mensal em metros cúbicos. Identifique população, amostra e variáveis.

População: os 4200 domicílios. Amostra: os 350 sorteados. Variáveis: origem da água (qualitativa nominal), número de moradores (quantitativa discreta) e consumo (quantitativa contínua). O elemento da pesquisa é o **domicílio**, e não a pessoa.

**Exemplo 2 (classificação).** Classifique: (a) nível de dor de "nenhuma" a "intensa"; (b) número do ônibus que a pessoa usa; (c) mensagens enviadas em um dia; (d) tempo de espera.

(a) Qualitativa ordinal. (b) Qualitativa nominal: a linha 20 não é o dobro da linha 10. (c) Quantitativa discreta. (d) Quantitativa contínua.

**Exemplo 3 (leitura da tabela).** Na tabela de transportes, que porcentagem dos alunos não usa veículo motorizado?

A pé ou de bicicleta: $`30\%+20\%=50\%`$. As categorias não se sobrepõem, então as frequências se somam.

**Exemplo 4 (setores).** Ache os ângulos do gráfico de setores dos transportes.

$`360^{\circ}\cdot0{,}4=144^{\circ}`$; $`360^{\circ}\cdot0{,}3=108^{\circ}`$; $`72^{\circ}`$; $`36^{\circ}`$. A soma é $`360^{\circ}`$.

**Exemplo 5 (acumuladas).** Na tabela de irmãos, que porcentagem dos alunos tem (a) mais de 2 irmãos; (b) de 1 a 3 irmãos?

(a) $`100\%-80\%=20\%`$. (b) Até 3 são 28 alunos, e com 0 são 6. $`28-6=22`$, e $`\frac{22}{30}\approx73{,}3\%`$.

**Exemplo 6 (voltar da acumulada).** Uma oficina registrou o número de chamados por dia, em 40 dias. Até 0 chamado: 5 dias; até 1: 14; até 2: 26; até 3: 35; até 4: 40. Monte a tabela de frequências simples.

Subtraindo linhas consecutivas: 5, $`14-5=9`$, $`26-14=12`$, $`35-26=9`$ e $`40-35=5`$. Em porcentagem: 12,5; 22,5; 30,0; 22,5; 12,5. Soma: 40 dias e 100%.

**Exemplo 7 (comparar grupos).** Na turma A, foram aprovados 18 de 24 alunos. Na B, 21 de 30. Qual turma teve melhor resultado? E qual é a taxa das duas juntas?

A: $`\frac{18}{24}=75\%`$. B: $`\frac{21}{30}=70\%`$. A turma A foi melhor, apesar de ter menos aprovados. Juntas: $`\frac{39}{54}\approx72{,}2\%`$. Não é a média de 75% e 70%, que daria 72,5%, porque as turmas têm tamanhos diferentes.

**Exemplo 8 (soma diferente de 100).** Sete pessoas se dividem em grupos de 2, 2 e 3. Escreva as porcentagens com uma casa decimal e some.

$`\frac27\to28{,}6\%`$ e $`\frac37\to42{,}9\%`$. $`28{,}6+28{,}6+42{,}9=100{,}1`$. A diferença vem só do arredondamento.

## 8. Erros comuns

- **Confundir população com habitantes.** População é o conjunto estudado, seja do que for.
- **Tratar códigos numéricos como quantidades.**
- **Ler a acumulada como simples.** "80% com até 2 irmãos" não é "80% com 2 irmãos".
- **Fazer frequência acumulada de variável nominal.** Sem ordem, "até bicicleta" não tem sentido.
- **Comparar frequências absolutas de grupos de tamanhos diferentes.**
- **Tirar a média simples de porcentagens** de grupos de tamanhos diferentes.
- **Usar setores quando a pessoa pode dar mais de uma resposta.**

## 9. Resumo

- A pergunta define a população. A amostra é a parte observada, e o sorteio evita distorções.
- Variáveis: nominal, ordinal, discreta e contínua.
- $`f_i=\frac{n_i}{n}`$, com soma 1. $`N_i=n_1+\cdots+n_i`$, e $`n_i=N_i-N_{i-1}`$.
- Colunas servem para quase tudo e começam no zero. Setores, só para poucas partes de um todo, com $`\theta_i=360^{\circ}f_i`$.

## Questões

**Nível 1: conceitos**

1. Uma fábrica produziu 12 000 peças em um dia e examinou 200, sorteadas, anotando o diâmetro e se havia defeito. Identifique a população, a amostra e as variáveis, com os tipos.
2. Classifique as variáveis: (a) CEP; (b) conceito de A a D; (c) temperatura da água; (d) número de ligações recebidas; (e) estado civil.
3. Verdadeiro ou falso: (a) um censo é uma amostra de tamanho grande; (b) a última frequência acumulada relativa é sempre 100%; (c) se a soma das porcentagens arredondadas deu 99,9, há erro na contagem.
4. Por que uma enquete aberta em uma rede social, com 50 mil respostas, pode ser pior que uma amostra de mil pessoas sorteadas?

**Nível 2: aplicação**

5. Os tipos sanguíneos de 25 doadores (dados fictícios) foram: O, A, A, B, O, O, A, AB, O, A, O, B, A, O, O, A, O, A, B, O, A, O, O, A, AB. Monte a tabela de frequências e ache os ângulos do gráfico de setores.
6. Um time marcou, em 20 jogos: 0 gol em 2 jogos, 1 em 5, 2 em 6, 3 em 4, 4 em 2 e 5 em 1. Monte a tabela com as frequências acumuladas e diga em que porcentagem dos jogos ele fez pelo menos 3 gols.
7. Complete a tabela: categoria A com 18 pessoas e frequência relativa 0,30; categoria B com frequência relativa 0,45; categoria C com 15 pessoas.
8. Em um gráfico de setores, o setor de $`90^{\circ}`$ representa 35 pessoas. Quantas são ao todo? Quantas há em um setor de $`54^{\circ}`$?
9. Escolha o gráfico adequado e justifique: (a) marca preferida, entre 4 opções; (b) número de filhos; (c) aplicativos usados, podendo marcar vários.
10. Uma empresa vendeu 480 unidades em um mês e 520 no outro, e publicou um gráfico de colunas com o eixo começando em 460. Quantas vezes a segunda coluna parece maior que a primeira? Qual é a razão verdadeira?

**Nível 3: demonstração**

11. Dois grupos têm $`n_1`$ e $`n_2`$ elementos, e uma categoria tem frequências relativas $`p_1`$ e $`p_2`$. Prove que, nos grupos reunidos, a frequência relativa é $`p=\frac{n_1p_1+n_2p_2}{n_1+n_2}`$, que $`p`$ está entre $`p_1`$ e $`p_2`$, e diga quando ela é igual à média simples.
12. Uma tabela tem $`k`$ categorias, e as porcentagens foram arredondadas com $`d`$ casas decimais. Prove que a soma arredondada difere de 100 por, no máximo, $`\frac k2\cdot10^{-d}`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. População: as 12 000 peças do dia. Amostra: as 200 examinadas. Diâmetro: quantitativa contínua. Presença de defeito: qualitativa nominal (sim ou não).
2. (a) Qualitativa nominal. (b) Qualitativa ordinal. (c) Quantitativa contínua. (d) Quantitativa discreta. (e) Qualitativa nominal.
3. (a) Falso: o censo observa toda a população. (b) Verdadeiro, pois $`N_k=n`$. (c) Falso: pode ser só o arredondamento.
4. Na enquete, a pessoa decide se participa. Quem responde costuma ser quem usa aquela rede e tem interesse forte no assunto, e esse grupo pode diferir muito da população. Aumentar o número de respostas não corrige a distorção. No sorteio, todos têm chance conhecida de entrar, e o erro pode ser calculado.
5. O: 11, 44%, $`158{,}4^{\circ}`$. A: 9, 36%, $`129{,}6^{\circ}`$. B: 3, 12%, $`43{,}2^{\circ}`$. AB: 2, 8%, $`28{,}8^{\circ}`$. Total: 25, 100%, $`360^{\circ}`$.
6. Simples: 2, 5, 6, 4, 2, 1. Em porcentagem: 10, 25, 30, 20, 10, 5. Acumuladas: 2, 7, 13, 17, 19, 20. Em porcentagem: 10, 35, 65, 85, 95, 100. Pelo menos 3 gols: $`100\%-65\%=35\%`$, ou 7 jogos.
7. $`n=\frac{18}{0{,}30}=60`$. B: $`0{,}45\cdot60=27`$. C: $`\frac{15}{60}=0{,}25`$. Conferindo: $`18+27+15=60`$ e $`0{,}30+0{,}45+0{,}25=1`$.
8. $`90^{\circ}`$ é $`\frac14`$ do círculo: $`4\cdot35=140`$ pessoas. $`\frac{54}{360}\cdot140=21`$ pessoas.
9. (a) Colunas ou setores: são poucas partes de um todo. (b) Colunas, com escala numérica no eixo horizontal. (c) Colunas. As respostas se sobrepõem, as porcentagens podem somar mais de 100%, e setores não servem.
10. Alturas aparentes: $`480-460=20`$ e $`520-460=60`$. Parece 3 vezes maior. A razão verdadeira é $`\frac{520}{480}\approx1{,}083`$, um aumento de cerca de 8,3%.
11. As quantidades na categoria são $`n_1p_1`$ e $`n_2p_2`$. Reunindo, há $`n_1p_1+n_2p_2`$ em $`n_1+n_2`$ elementos, o que dá a fórmula. Suponha $`p_1\le p_2`$. Trocando $`p_2`$ por $`p_1`$ no numerador, ele não aumenta, e $`p\ge p_1`$. Trocando $`p_1`$ por $`p_2`$, ele não diminui, e $`p\le p_2`$. Por fim, $`p-\frac{p_1+p_2}2=\frac{(n_1-n_2)(p_1-p_2)}{2(n_1+n_2)}`$, que é zero só quando $`n_1=n_2`$ ou $`p_1=p_2`$.
12. Ao arredondar com $`d`$ casas, cada porcentagem muda em, no máximo, meia unidade da última casa: $`\frac12\cdot10^{-d}`$. A soma exata é 100. A diferença entre as somas é a soma das $`k`$ diferenças e, em módulo, não passa da soma dos módulos: $`k\cdot\frac12\cdot10^{-d}`$. Para a tabela de irmãos, $`k=6`$ e $`d=1`$: no máximo 0,3. A diferença observada foi 0,1.

</details>

## No computador

[`aula01.py`](aula01.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Início](../README.md) | [Aula 2](../aula-02-apresentacao-dados-2)
