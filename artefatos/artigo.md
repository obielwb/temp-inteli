<div align="center">

# Otimização Linear Aplicada à Definição de Limites Pré-Aprovados de Cartão de Crédito em Larga Escala


**Bernardo Laurindo Gonzaga, Eduardo Jesus Tavares Sant'Anna, Gabriel Willian Bartmanovicz, Kethlen Martins da Silva, Lívia Sabóia Tavares, Lucas Michel Pereira, Thúlio Sallum Bacco Pinto**

</div>

## RESUMO
*(Seção a ser entregue na Sprint 4)*

## SUMÁRIO 
[1. Introdução](#1-introdução)
[2. Materiais e Métodos](#2-materiais-e-m%C3%A9todos)
[3. Trabalhos Relacionados](#3-trabalhos-relacionados)
[4. Resultados e Discussão](#4-resultados-e-discuss%C3%A3o)
[5. Conclusão](#5-conclus%C3%A3o)

---


## 1. INTRODUÇÃO

&emsp;O cartão de crédito é a modalidade de crédito de maior capilaridade no Brasil, e a definição do limite pré-aprovado para cada cliente é uma das decisões mais estratégicas da esteira de concessão. Diferentemente da análise binária de elegibilidade, essa decisão exige quantificar, para cada perfil, o valor que simultaneamente maximiza a atratividade do produto, respeita a capacidade de pagamento do tomador e preserva a saúde financeira da carteira. Limites muito baixos reduzem a utilidade do produto e as taxas de contratação; limites muito altos aumentam a inadimplência e o risco de superendividamento. Em operações com muitos clientes e perfis variados de renda, risco e comportamento, essa tensão não é bem resolvida por regras fixas ou ajustes empíricos, abordagens que são difíceis de auditar e de alinhar a metas de rentabilidade e inadimplência.

&emsp;A Pesquisa Operacional permite tratar esse problema de forma estruturada. Formulá-lo como um problema de otimização linear torna explícito o equilíbrio entre retorno esperado e risco, facilita a incorporação de restrições de política de crédito e capacidade de pagamento, e gera soluções reproduzíveis que podem ser integradas a motores de decisão de crédito. O objetivo deste trabalho é desenvolver e avaliar um modelo para apoiar a definição de limites pré-aprovados de cartão de crédito, maximizando o retorno esperado da carteira. A função objetivo considera a receita esperada de juros e a perda esperada com inadimplência de cada cliente, enquanto as restrições garantem que os indicadores de inadimplência física e financeira não excedam os valores históricos de referência, que a alavancagem dos clientes seja proporcional ao seu perfil de risco, e que os limites respeitem os valores mínimos e discretizações operacionais definidos pelo parceiro.

&emsp;O problema foi resolvido com o algoritmo Simplex, implementado em Python. A solução identifica, para cada cliente elegível, o limite que maximiza a função objetivo dentro das restrições estabelecidas. Além da execução do modelo, foi desenvolvida uma pipeline completa de ingestão, pré-processamento, normalização da propensão comercial, cálculo de métricas financeiras e geração de resultados individuais e agregados por carteira.

&emsp;As principais contribuições deste trabalho são: (i) a formulação de um modelo de otimização linear que equilibra retorno esperado e risco de inadimplência na concessão de crédito em larga escala; (ii) a definição de restrições de alavancagem diferenciadas por perfil de risco, traduzindo uma diretriz de política de crédito em uma expressão linear; e (iii) a aplicação do modelo a uma base real de clientes elegíveis, com análise comparativa em relação ao baseline histórico. O restante do artigo está organizado da seguinte forma: a Seção 2 apresenta os materiais e métodos; a Seção 3 discute os trabalhos relacionados; as Seções 4 e 5 apresentam e analisam os resultados; a Seção 6 traz as conclusões e possíveis trabalhos futuros.


## 2. MATERIAIS E MÉTODOS
*(Seção a ser preenchida pelo grupo)*

*Diretrizes para o preenchimento:*
- Apresentar detalhadamente a modelagem matemática desenvolvida (variáveis de decisão, parâmetros de entrada, função objetivo consolidada e restrições lineares).
- Descrever a arquitetura lógica do software implementado em Python (módulos de ingestão de dados, regras financeiras de avaliação, execução dos algoritmos e estruturação das saídas).
- Detalhar os algoritmos utilizados para a resolução do problema: Simplex (para a modelagem linear contínua) e Branch and Bound (para a modelagem com limite operacional mínimo que impõe restrição inteira mista).
- Indicar os métodos aplicados para a análise de sensibilidade e simulação de cenários macroeconômicos (preços sombra, limites de estabilidade de coeficientes e variações de parâmetros globais como interchange e LGD).



## 3. TRABALHOS RELACIONADOS

&emsp; Para fundamentar a modelagem proposta, foram pesquisados trabalhos relacionados à otimização de limites de crédito, gestão de linhas de crédito em cartões, predição de inadimplência e otimização risco-retorno em contextos financeiros. A busca foi realizada com foco em estudos recentes, priorizando artigos científicos e publicações técnicas de fontes reconhecidas. Também foram considerados trabalhos mais antigos quando apresentavam relação direta com o problema de definição ótima de limite de crédito, especialmente por tratarem explicitamente de estratégias de otimização de linha de crédito.

&emsp; As principais bases consultadas foram ScienceDirect, Taylor & Francis, Federal Reserve Economic Research, Moody’s Analytics e mecanismos acadêmicos de busca. As principais consultas utilizadas foram: `"credit card limit optimization"`, `"credit limit adjustment optimization reinforcement learning"`, `"credit line management credit card business"`, `"risk-return optimization digital lending"`, `"credit card default prediction machine learning"` e `"probability of default credit card optimization"`. A seleção dos trabalhos considerou três critérios principais: proximidade com o problema de negócio, presença de modelagem quantitativa ou algoritmo de otimização e contribuição para a compreensão do equilíbrio entre risco, retorno e limite de crédito.

## 3.1 Otimização de ajustes de limite com aprendizado por reforço

&emsp; Alfonso-Sánchez et al. (2024) investigam o problema de ajuste de limites de cartão de crédito utilizando aprendizado por reforço. O estudo formula a decisão como um problema de otimização cujo objetivo é equilibrar dois interesses concorrentes: maximizar a receita da carteira e minimizar provisões ou perdas esperadas associadas ao risco de crédito. Para isso, os autores consideram ações como aumentar ou manter o limite atual de um cliente e utilizam uma estratégia de aprendizado offline, baseada em dados históricos e simulação de negócio, para treinar o agente de decisão. O trabalho também apresenta uso de valores de Shapley para interpretação das variáveis mais relevantes no simulador, o que reforça a preocupação com explicabilidade em decisões financeiras automatizadas (ALFONSO-SÁNCHEZ et al., 2024). 

&emsp; O principal ponto positivo desse estudo é sua forte aderência ao problema de decisão em cartões de crédito, pois trata diretamente de ajustes de limite e da relação entre lucro esperado e risco. Além disso, a abordagem é moderna e mostra como técnicas de inteligência artificial podem ser exploradas em problemas bancários com objetivos conflitantes. Como limitação para o presente projeto, o uso de aprendizado por reforço aumenta a complexidade metodológica, exige uma estrutura robusta de simulação e se distancia da proposta deste trabalho, que busca uma formulação mais simples, linear, interpretável e compatível com o escopo de pesquisa operacional do módulo.

## 3.2 Política dinâmica ótima de limite de cartão

&emsp; Licari et al. (2021) propõem uma abordagem baseada em Processo de Decisão de Markov para determinar políticas dinâmicas de limite de cartão de crédito. O estudo utiliza scores comportamentais e saldos como estados do sistema, permitindo segmentar clientes por risco e comportamento de uso ao longo do tempo. A lógica do trabalho é avaliar como diferentes decisões de limite podem impactar a rentabilidade esperada da carteira em períodos futuros, considerando a transição dos clientes entre estados de risco e saldo (LICARI et al., 2021).

&emsp; A contribuição central desse trabalho está em tratar a política de limite como uma decisão dinâmica, e não apenas como uma decisão pontual. Isso é relevante porque o comportamento do cliente pode mudar ao longo do tempo, alterando tanto o retorno esperado quanto a exposição ao risco. O ponto positivo é a visão longitudinal da decisão de crédito, com integração entre comportamento, risco e rentabilidade. Por outro lado, a principal limitação para o presente projeto é a complexidade da modelagem dinâmica. Como o objetivo deste trabalho é desenvolver uma solução inicial de otimização linear para definição de limites pré-aprovados, a abordagem por Processo de Decisão de Markov serve mais como referência conceitual do que como estrutura metodológica diretamente adotada.



## 4. RESULTADOS
*(Seção a ser entregue na Sprint 4)*



## 5. ANÁLISE E DISCUSSÃO
*(Seção a ser entregue na Sprint 4)*



## 6. CONCLUSÃO
*(Seção a ser entregue na Sprint 4)*



## REFERÊNCIAS BIBLIOGRÁFICAS
*(Seção a ser preenchida pelo grupo seguindo o padrão ABNT)*

*Diretrizes e exemplos de formatação:*
- *Exemplo de artigo de periódico científico:*
  SOBRENOME, Nome do Autor. Título do artigo. **Título da Revista**, Local de publicação, v. volume, n. número, p. páginas iniciais-finais, mês ano.
- *Exemplo de trabalho em anais de conferência:*
  SOBRENOME, Nome do Autor. Título do trabalho. In: NOME DO EVENTO, número do evento, ano de realização, Local. **Anais[...]** Local de publicação: Editora, ano de publicação. p. páginas.
- *Exemplo de livro:*
  SOBRENOME, Nome do Autor. **Título do livro**: subtítulo (se houver). Edição. Local de publicação: Editora, ano.
- *Exemplo de documento online/regulamentação:*
  BRASIL. Banco Central do Brasil. **Relatório de Cidadania Financeira 2025**. Brasília: BCB, 2025. Disponível em: <link>. Acesso em: dia mês ano.

*Observações:*
1. Todas as referências listadas devem ser efetivamente citadas/chamadas ao longo do texto.
2. Dar preferência a fontes confiáveis e recentes (últimos 5 anos). Caso sejam utilizadas referências mais antigas, justificar sua importância no próprio corpo do texto.
