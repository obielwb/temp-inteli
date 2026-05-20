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

&emsp;A definição de limites pré-aprovados de cartão de crédito é uma decisão crítica para instituições financeiras que operam com crédito massificado. Mais do que determinar se um cliente é elegível ao produto, essa decisão exige indicar qual valor deve ser ofertado para cada perfil, considerando simultaneamente atratividade comercial, capacidade de pagamento, risco de inadimplência e retorno esperado. Limites excessivamente baixos tendem a reduzir a utilidade percebida do cartão e a probabilidade de contratação ou ativação; por outro lado, limites excessivamente altos ampliam a exposição da carteira ao risco de inadimplência e podem comprometer a sustentabilidade financeira da operação.

&emsp;Nesse contexto, o problema tratado neste trabalho consiste em formular e resolver uma política quantitativa para sugestão de limites de crédito em nível individual. A decisão é representada por uma variável de limite para cada cliente elegível, enquanto os parâmetros do modelo incorporam informações como probabilidade de inadimplência, capacidade de pagamento, propensão à contratação e regras operacionais de concessão. Trata-se, portanto, de um problema de otimização de portfólio: o objetivo não é apenas escolher bons clientes isoladamente, mas compor uma carteira cuja rentabilidade esperada seja maximizada sem ultrapassar níveis aceitáveis de risco.

&emsp;A relevância do tema decorre da própria natureza da concessão de crédito em escala. Em uma operação com muitos clientes e diferentes perfis de renda, risco e comportamento, decisões baseadas apenas em regras fixas ou ajustes empíricos podem deixar de capturar oportunidades relevantes. Clientes de menor risco podem receber limites conservadores demais, reduzindo o potencial de receita, enquanto clientes de maior risco podem receber ofertas incompatíveis com sua capacidade financeira. A análise exploratória realizada no projeto reforça essa tensão ao identificar baselines históricos de inadimplência física e financeira, bem como diferenças relevantes de alavancagem entre faixas de risco. Esses elementos indicam que há espaço para uma abordagem mais sistemática, auditável e ajustável às metas de negócio, capaz de ampliar o acesso ao crédito sem abandonar a responsabilidade sobre superendividamento e saúde da carteira.

&emsp;O objetivo deste trabalho é desenvolver e avaliar um modelo de otimização linear para apoiar a definição de limites pré-aprovados de cartão de crédito, maximizando o retorno esperado da carteira e respeitando restrições de risco, capacidade de pagamento e política operacional. A formulação adotada considera a receita esperada de interchange, a perda esperada associada à probabilidade de inadimplência e à exposição ao risco, além de limites máximos definidos por multiplicadores de alavancagem vinculados ao perfil de risco de cada cliente. Dessa forma, busca-se transformar uma decisão historicamente sujeita a calibragens manuais em um processo matemático explícito, reproduzível e passível de integração a fluxos governados de decisão de crédito.

&emsp;Para resolver o problema, foram implementados dois algoritmos em Python. O primeiro é o Simplex, utilizado para resolver a relaxação linear contínua do modelo e sugerir limites que maximizem a função objetivo sob restrições lineares. O segundo é uma estratégia de Branch and Bound, incorporada para tratar a regra operacional segundo a qual não devem ser concedidos limites positivos abaixo de um mínimo aceitável. A solução também contempla uma pipeline de ingestão, pré-processamento, normalização da propensão comercial, cálculo de métricas financeiras e geração de resultados por cliente e por carteira.


## 2. MATERIAIS E MÉTODOS
*(Seção a ser preenchida pelo grupo)*

*Diretrizes para o preenchimento:*
- Apresentar detalhadamente a modelagem matemática desenvolvida (variáveis de decisão, parâmetros de entrada, função objetivo consolidada e restrições lineares).
- Descrever a arquitetura lógica do software implementado em Python (módulos de ingestão de dados, regras financeiras de avaliação, execução dos algoritmos e estruturação das saídas).
- Detalhar os algoritmos utilizados para a resolução do problema: Simplex (para a modelagem linear contínua) e Branch and Bound (para a modelagem com limite operacional mínimo que impõe restrição inteira mista).
- Indicar os métodos aplicados para a análise de sensibilidade e simulação de cenários macroeconômicos (preços sombra, limites de estabilidade de coeficientes e variações de parâmetros globais como interchange e LGD).



## 3. TRABALHOS RELACIONADOS
*(Seção a ser preenchida pelo grupo)*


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
