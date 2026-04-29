# Entendimento do Negócio
## Projeto de Otimização de Limites de Crédito — Banco Pan / BTG Pactual


## 1. Matriz de avaliação de valor - Oceano Azul

### 1.1. Contexto da comparação

A matriz compara três abordagens possíveis para a definição de limites pré-aprovados de cartão de crédito no Banco PAN:

1. **Prática tradicional/empírica de crédito**: definição de limites com forte peso de histórico, regras herdadas e julgamento analítico, sem uma otimização formal da carteira.
2. **Solução simples por regras fixas**: aplicação de faixas predefinidas por score, renda, capacidade de pagamento ou filtros de política, com padronização maior, porém baixa personalização econômica.
3. **Solução proposta pelo grupo**: modelo de otimização linear que seleciona o limite pré-aprovado por cliente ou por agrupamentos de alta granularidade, maximizando retorno esperado e respeitando simultaneamente restrições de risco, capacidade de pagamento e política de crédito.

A comparação está ancorada no desafio do projeto: transformar a definição de limites em uma decisão científica, escalável e auditável, capaz de equilibrar atratividade comercial, risco de inadimplência, retorno esperado e saúde da carteira.

### 1.2. Escala e critérios de atribuição das notas

As notas variam de **1 a 5**, em que **1** indica baixa entrega de valor no atributo e **5** indica alta entrega de valor para o Banco PAN.

Para evitar uma avaliação apenas intuitiva, as notas foram atribuídas com base em cinco critérios:

- **Aderência ao desafio do parceiro**: o quanto a abordagem responde ao problema real de definir o limite ótimo, e não apenas aprovar ou reprovar crédito.
- **Equilíbrio entre risco e retorno**: capacidade de preservar a saúde da carteira sem sacrificar desnecessariamente a rentabilidade.
- **Aderência à capacidade de pagamento**: contribuição para reduzir desalinhamentos entre limite ofertado, renda observável e risco de endividamento.
- **Viabilidade operacional**: facilidade de escalar a solução, parametrizá-la e integrá-la ao fluxo futuro do banco.
- **Governança da decisão**: possibilidade de explicar, revisar, auditar e testar a lógica adotada.

### 1.3. Matriz de avaliação de valor

| Atributo de valor para o Banco PAN | Prática tradicional/empírica | Regras fixas | Solução proposta pelo grupo | Justificativa das notas |
|---|---:|---:|---:|---|
| 1. Precisão na definição do limite por cliente | 2 | 3 | 5 | A prática empírica tende a reaproveitar critérios históricos e o limite anteriormente concedido. Regras fixas melhoram a consistência, mas ainda tratam grupos heterogêneos de forma ampla. A solução proposta usa informações de risco, renda, capacidade de pagamento e retorno esperado para escolher o limite mais aderente a cada perfil. |
| 2. Controle simultâneo de risco e retorno | 2 | 2 | 5 | Na abordagem tradicional, risco e retorno podem ser avaliados de forma separada. Em regras fixas, o foco costuma ser mais prudencial do que econômico. No modelo do grupo, retorno esperado entra na função objetivo e o risco permanece limitado por restrições explícitas de inadimplência física e financeira. |
| 3. Aderência à capacidade de pagamento e alavancagem | 2 | 3 | 5 | Regras simples conseguem impor tetos genéricos, mas não ajustam bem a oferta quando a capacidade financeira muda entre perfis. A solução proposta trata capacidade de pagamento como restrição do problema, o que é particularmente relevante em um contexto em que o Banco Central alerta para o aumento do comprometimento de renda associado ao cartão de crédito. |
| 4. Granularidade e personalização por perfil de cliente | 2 | 2 | 5 | A prática tradicional e as regras por faixa tendem a gerar limites excessivamente padronizados. A solução do grupo busca decisão individualizada e, quando necessário, pode operar com clusterização de alta granularidade, preservando diferenciação econômica relevante entre perfis. |
| 5. Governança, transparência e auditabilidade | 2 | 3 | 4 | Regras fixas são fáceis de explicar, mas podem esconder trade-offs pouco eficientes. A solução proposta explicita função objetivo, variáveis, parâmetros e restrições, o que melhora a governança. A nota não é 5 porque instituições financeiras precisam submeter modelos relevantes a avaliação periódica, documentação e testes de estresse, o que aumenta a exigência de governança para uma solução otimizada. |
| 6. Escalabilidade e integração operacional | 2 | 3 | 4 | Regras fixas são simples de operar, porém limitadas em valor. O modelo proposto é mais robusto e escalável para bases massificadas, mas sua nota é 4 porque ainda depende de pipeline de dados confiável, validação com áreas internas e integração ao motor de crédito. |
| 7. Atratividade comercial e potencial de ativação | 2 | 2 | 4 | Limites muito baixos reduzem conversão, uso e percepção de valor; limites muito altos deterioram a carteira. O PAN reconhece publicamente o cartão como instrumento de engajamento e retenção, e afirma que clientes podem receber mais limite conforme usam o cartão adequadamente. Isso reforça que o limite não é apenas um controle de risco, mas também uma alavanca comercial. |
| 8. Flexibilidade para cenários e metas de negócio | 1 | 2 | 5 | Na abordagem tradicional, ajustar metas de produção, rentabilidade ou exposição exige retrabalho analítico. Regras fixas permitem alguns ajustes, mas com baixa finesse. A solução proposta incorpora metas e restrições como parâmetros, permitindo simular cenários de crescimento, conservadorismo ou mudança no apetite de risco sem redesenhar toda a política. |



![Gráfico da matriz de avaliação de valor](../assets/matriz_avaliacao_oceano_azul.svg)
<figcaption style="text-align: center;">
 Figura 1: Curva de valor da matriz
</figcaption>

### 1.4. Leitura estratégica da matriz

A curva de valor da solução proposta se destaca porque ela entrega valor alto justamente nos atributos mais críticos para o problema do parceiro: precisão do limite, balanceamento risco-retorno, aderência à capacidade de pagamento e flexibilidade para metas de negócio.

A prática tradicional preserva continuidade operacional, mas não torna explícito o racional econômico da decisão. A alternativa por regras fixas melhora a padronização, porém ainda captura pouco a heterogeneidade dos clientes e dos cenários de carteira.

### 1.5. Evidências externas que reforçam a comparação

Alguns fatos públicos ajudam a justificar por que esses atributos foram escolhidos e por que a solução proposta tende a ter maior valor:

- **Estratégia do parceiro**: na divulgação de resultados do 4T24, o PAN afirma que cartão de crédito e empréstimo pessoal são produtos essenciais para engajar e reter clientes, e que clientes terão mais limite à medida que utilizarem o cartão adequadamente. Isso reforça a relevância dos atributos de atratividade, ativação e progressão de limite.
- **Crédito responsável e capacidade de pagamento**: o Banco Central aponta, no Relatório de Cidadania Financeira 2025, que o comprometimento médio de renda com cartão chegou a 54% em 2024, o que fortalece a necessidade de tratar capacidade de pagamento como elemento central, e não secundário, da matriz.
- **Uso de dados para melhorar a oferta**: o próprio Banco Central informa que o Open Finance já permitiu análises de crédito mais assertivas, melhor adequação dos limites e melhor comprovação de capacidade de pagamento, especialmente para públicos com menor formalização de renda.
- **Governança prudencial**: a Resolução CMN nº 4.557/2017 exige avaliação periódica de modelos relevantes e programa de testes de estresse, o que justifica tratar governança, auditabilidade e análise de cenários como atributos de valor, e não como detalhes técnicos.
- **Prevenção do superendividamento**: a Lei nº 14.181/2021 reforça o princípio do crédito responsável no Brasil, o que aumenta a importância de soluções que não maximizem apenas produção comercial, mas também adequação do limite ao orçamento do cliente.

### 1.6. Quatro ações do Oceano Azul aplicadas ao projeto

#### Eliminar

- **Concessão padronizada sem segmentação suficiente**: eliminar a lógica de tratar clientes elegíveis como blocos amplos quando há dados para diferenciá-los.
- **Critérios implícitos ou pouco documentados**: eliminar decisões cuja justificativa final dependa excessivamente de interpretação humana posterior.
- **Dependência de ajustes artesanais recorrentes**: eliminar parte do retrabalho de recalibrar manualmente políticas toda vez que a meta de negócio mudar.

#### Reduzir

- **Subjetividade na concessão de limites**: reduzir a dependência de interpretações manuais, substituindo parte da decisão por uma formulação matemática auditável.
- **Exposição desnecessária ao risco**: reduzir a concessão de limites excessivos para clientes com maior probabilidade de inadimplência ou baixa capacidade de pagamento.
- **Retrabalho analítico entre áreas**: reduzir ciclos manuais entre Data Science, estratégia e negócio ao parametrizar metas e restrições dentro do próprio modelo.
- **Desalinhamento entre limite e capacidade financeira**: reduzir situações em que o limite ofertado é comercialmente agressivo, mas prudencialmente frágil.


#### Aumentar

- **Controle simultâneo da inadimplência física e financeira**: elevar a sofisticação da política ao observar não só a chance média de default, mas também o peso financeiro da exposição concedida.
- **Adequação econômica do limite**: aumentar a chance de ofertar limites suficientemente atrativos para ativação e uso, mas compatíveis com o risco da carteira.
- **Consistência da política de crédito**: elevar a padronização da decisão em escala, sem abrir mão da personalização econômica.
- **Capacidade de simulação executiva**: aumentar a utilidade gerencial da solução, permitindo testar cenários antes da implementação.

#### Criar

- **Lógica estruturada de otimização de limites**: criar um mecanismo de decisão que substitui tabelas estáticas por uma escolha ótima condicionada a restrições reais do negócio.
- **Integração explícita entre risco, retorno e capacidade de pagamento**: criar uma decisão única que trate esses elementos como dimensões inseparáveis do problema.
- **Base para política dinâmica de limites**: criar condições para evoluir, no futuro, para revisões periódicas de limite orientadas por comportamento e uso responsável do produto.
- **Saída operacional para integração futura**: criar uma estrutura de resultados e software em Python compatíveis com a realidade de implantação posterior do parceiro.

### 1.7. Como a solução gera diferenciação

A solução proposta cria valor para o Banco PAN/BTG porque conecta a decisão de limite ao resultado econômico esperado da carteira. Em vez de apenas aprovar ou negar clientes, ela busca responder qual limite deve ser pré-aprovado para cada cliente elegível, considerando que limites baixos podem reduzir conversão e atratividade, enquanto limites altos podem elevar inadimplência e comprometer a saúde financeira do produto.

Essa diferenciação é especialmente relevante para o contexto do projeto porque o Banco PAN/BTG atua em crédito massificado e canais digitais, onde decisões precisam ser escaláveis, consistentes e governadas. Ao formalizar função objetivo, variáveis de decisão e restrições de risco, a solução do grupo oferece uma forma mais robusta de comparar o limite previamente concedido com o limite sugerido pelo modelo, que é justamente um dos critérios de validação indicados pelo parceiro.




## 2. Matriz de Risco

### 2.1 Critérios de Classificação

> *[Explicar a escala usada para probabilidade (ex: baixa / média / alta) e impacto (ex: baixo / médio / alto / crítico), e como o grupo decidiu posicionar cada risco.]*

### 2.2 Riscos Identificados

| # | Risco | Causa Provável | Impacto Esperado | Probabilidade | Posição na Matriz |
|---|-------|----------------|-----------------|---------------|-------------------|
| R01 | Concessão de limites excessivamente altos para clientes arriscados | ... | ... | ... | Alto impacto / Alta prob. |
| R02 | Concessão de limites muito baixos, reduzindo atratividade | ... | ... | ... | ... |
| R03 | Função objetivo mal formulada, sem aderência ao negócio | ... | ... | ... | ... |
| R04 | Uso inadequado ou mal interpretado das variáveis disponíveis | ... | ... | ... | ... |
| R05 | Simplificações que prejudicam a interpretação econômica | ... | ... | ... | ... |
| R06 | Descumprimento das restrições de inadimplência física e financeira | ... | ... | ... | ... |
| R07 | Dificuldade de implementação no ambiente Python do parceiro | ... | ... | ... | ... |
| R08 | Baixa explicabilidade da solução para stakeholders de negócio | ... | ... | ... | ... |
| R09 | Inconsistências entre inadimplência física e financeira na carteira | ... | ... | ... | ... |
| R10 | Dependência excessiva de premissas não validadas com o parceiro | ... | ... | ... | ... |

### 2.3 Visualização da Matriz

> *[Inserir aqui o diagrama/tabela da matriz de risco com os riscos posicionados por quadrante.]*

```
                    IMPACTO
                Baixo  |  Médio  |  Alto  | Crítico
           -----+-------+---------+--------+---------
Alta       |    |       |         |        |
           -----+-------+---------+--------+---------
Média      |    |       |         |        |
PROBABILI- -----+-------+---------+--------+---------
DADE Baixa |    |       |         |        |
           -----+-------+---------+--------+---------
```

### 2.4 Análise dos Riscos Críticos
> *[Discutir os 2–3 riscos de maior criticidade e as ações de mitigação propostas pelo grupo.]*

---

## 3. Canvas da Proposta de Valor

### 3.1 Contexto e nível de análise

O Canvas da Proposta de Valor foi construído a partir do **cliente direto da solução**: os times internos do Banco PAN/BTG responsáveis por planejar, solicitar, avaliar e aprovar mudanças de política de limite para a carteira.

Essa escolha é coerente com o TAPI porque o uso da solução ocorre de maneira conjunta entre Data Science e estratégia de crédito, com integração futura ao motor de crédito. O Canvas também reconhece o **cliente final impactado**: os correntistas elegíveis ao cartão de crédito, que recebem limites mais ou menos adequados conforme a qualidade da política definida.

### 3.2 Segmento de cliente

#### Cliente direto

- **Área de atuação:** time de políticas e estratégia de crédito do Banco PAN/BTG.
- **Papel no processo:** planejar ajustes de política de limite, solicitar simulações, validar resultados e aprovar alterações.
- **Objetivo:** definir limites pré-aprovados com critério, consistência e apoio analítico, equilibrando retorno, risco e capacidade de pagamento.
- **Expectativa:** ajustar limites com agilidade e segurança de que a recomendação do modelo é coerente com o perfil do cliente.

#### Stakeholders relacionados

- **Data Science de crédito:** Executa e valida tecnicamente o modelo de otimização.
- **Cliente final impactado:** correntistas elegíveis que recebem ofertas de limite mais compatíveis com seu perfil de risco e capacidade de pagamento.


<img src="../assets//value-proposition-canvas.png">
<figcaption style="text-align: center;">
 Figura 2: Canvas da Proposta de Valor
</figcaption>


### 3.3 Perfil do cliente

#### Tarefas do cliente *(Customer Jobs)*

- **Planejar e ajustar políticas de limite de crédito**, considerando apetite de risco, metas de produção e capacidade de pagamento dos clientes.
- **Solicitar e avaliar simulações de cenários**, comparando alternativas de limite antes de aprovar mudanças de política.
- **Validar tecnicamente as recomendações de limite**, garantindo coerência com o perfil de cada segmento de cliente.
- **Aprovar decisões com agilidade e segurança técnica**, dentro das restrições operacionais e de governança do banco.
- **Acompanhar o impacto das políticas de limite** sobre inadimplência, rentabilidade e ativação da carteira.

#### Dores *(Pains)*

- **Dificuldade em equilibrar atratividade, risco e retorno simultaneamente**: limites baixos reduzem conversão; limites altos elevam exposição e perdas.
- **Dependência de critérios empíricos e heurísticos**, sem formulação estruturada que permita comparar alternativas de forma objetiva.
- **Retrabalho recorrente entre negócio e Data Science**: pequenas mudanças de parâmetro exigem nova solicitação, execução e validação.
- **Baixa explicabilidade da recomendação final**, tornando a defesa da política mais vulnerável a questionamentos internos.
- **Risco de desalinhamento entre limite ofertado e capacidade de pagamento** do cliente, especialmente em perfis de maior risco.

#### Ganhos *(Gains)*

- **Recomendações de limite claras e justificáveis**, com racional técnico que sustenta a defesa da política internamente.
- **Visibilidade simultânea de risco e rentabilidade**, facilitando o balanceamento entre crescimento da carteira e controle de inadimplência.
- **Agilidade para ajustar limites** frente a mudanças de mercado, metas ou apetite de risco, sem retrabalho manual extenso.
- **Maior precisão e personalização da concessão**, evitando limites genéricos para perfis economicamente distintos.
- **Governança mais robusta**, com função objetivo, restrições e premissas documentadas para auditoria e validação.

### 3.4 Mapa de valor da solução

#### Produtos e Serviços

- **Modelo de otimização linear** para definição ótima de limites pré-aprovados de cartão de crédito.
- **Formulação matemática documentada**, contendo função objetivo, variáveis de decisão, parâmetros, premissas e restrições utilizadas.
- **Recomendação de limite por cliente ou por cluster de alta granularidade**, com preferência por decisão individualizada e possibilidade de solução clusterizada com no mínimo 100 clusters.
- **Função objetivo orientada à maximização do retorno esperado**, considerando simplificações lineares aderentes ao escopo do projeto, como receitas de interchange e perda esperada.
- **Restrições de risco da carteira**, contemplando inadimplência física e inadimplência financeira.
- **Restrições de capacidade de pagamento e alavancagem**, evitando maior alavancagem para clientes de pior perfil de risco.

#### Aliviadores de Dor *(Pain Relievers)*

- **Substitui critérios empíricos por uma formulação matemática auditável**, reduzindo dependência de heurísticas e julgamento manual.
- **Integra risco, retorno e capacidade de pagamento em uma única formulação**, eliminando a necessidade de equilibrar esses objetivos de forma manual. 
- **Parametriza metas e restrições dentro do modelo**, reduzindo o retrabalho entre negócio e Data Science a cada mudança de política.
- **Aumenta a explicabilidade da recomendação**, pois cada limite sugerido decorre de função objetivo e restrições previamente documentadas.
- **Impõe restrições de risco e capacidade de pagamento**, evitando tanto limites excessivos para clientes arriscados quanto restrições desnecessárias para bons perfis.

#### Criadores de Ganho *(Gain Creators)*

- **Gera recomendações de limite mais aderentes ao perfil do cliente**, combinando renda, capacidade de pagamento, scores e risco esperado.
- **Maximiza o retorno esperado da carteira**, direcionando maior exposição para clientes com melhor relação risco-retorno.
- **Permite avaliar trade-offs de forma objetiva**, como volume ofertado versus inadimplência financeira ou rentabilidade versus aprovação.
- **Apoia respostas ágeis a mudanças de estratégia**, pois metas e restrições são ajustáveis por parâmetro sem redesenhar o modelo.
- **Cria base para evolução contínua da política de crédito**, incluindo revisões periódicas de limite e novas restrições de negócio.

### 3.5 Encaixe entre dores, ganhos e solução

| Elemento do perfil do cliente | Situação atual | Resposta da solução proposta |
|---|---|---|
| Definir limites com segurança | Políticas aprovadas sem critério estruturado podem ser apenas a opção "menos pior" disponível | O modelo compara cenários e recomenda limites com base em objetivo econômico e restrições explícitas |
| Equilibrar risco e retorno | A decisão precisa considerar inadimplência, rentabilidade, capacidade de pagamento e atratividade de forma simultânea | A função objetivo maximiza retorno esperado enquanto restrições limitam risco físico, financeiro e alavancagem |
| Reduzir retrabalho operacional | Pequenas alterações de parâmetro exigem nova solicitação ao time técnico, nova execução e nova validação | A solução em Python parametriza entradas e saídas, tornando simulações futuras mais ágeis e estruturadas |
| Interpretar e defender resultados | Recomendações sem racional explícito ficam vulneráveis a questionamentos de liderança e governança | A documentação técnica apresenta função objetivo, premissas, restrições e interpretação econômica dos resultados |
| Garantir governança e auditabilidade | Decisões de crédito precisam ser defensáveis, auditáveis e integráveis ao ambiente governado | O modelo explicita regras, variáveis, restrições e limites operacionais, criando rastreabilidade decisória |


### 3.6 Síntese da proposta de valor

A solução proposta entrega valor ao Banco PAN/BTG ao permitir que o time de políticas de crédito defina limites pré-aprovados de forma mais científica, ágil e governada, substituindo um processo dependente de simulações pontuais e validações manuais por uma lógica estruturada de otimização, capaz de mostrar como cada decisão afeta risco, retorno e aderência à capacidade de pagamento.

Do ponto de vista do banco, a proposta reduz o risco de conceder limites inadequados, melhora a alocação de exposição da carteira e cria uma base mais robusta para tomada de decisão em crédito massificado. Do ponto de vista do correntista elegível, o impacto esperado é receber uma oferta de limite mais compatível com seu perfil financeiro, favorecendo a atratividade do produto sem estimular endividamento incompatível com sua capacidade de pagamento.

---

## 4. Análise Financeira do Projeto

> **Nota metodológica:** O TAPI não apresenta orçamento fechado para implementação. Todos os valores a seguir são estimativas baseadas em premissas explícitas, referenciais de mercado para projetos de Data Science bancário e benchmarks públicos disponíveis.

### 4.1 Investimento Inicial

| Item | Premissa Adotada | Valor Estimado (R$) |
|------|-----------------|---------------------|
| Desenvolvimento da solução (horas/equipe técnica) | ... | ... |
| Testes, validação e ajustes com o parceiro | ... | ... |
| Integração com sistemas internos (motor de crédito) | ... | ... |
| Governança, segurança de dados e compliance | ... | ... |
| Implantação assistida e documentação técnica | ... | ... |
| **Total Investimento Inicial** | | **R$ ...** |

### 4.2 Custos Operacionais Anuais

| Item | Premissa Adotada | Valor Anual Estimado (R$) |
|------|-----------------|--------------------------|
| Manutenção e monitoramento do modelo | ... | ... |
| Ajustes periódicos de parâmetros/restrições | ... | ... |
| Infraestrutura computacional | ... | ... |
| Suporte analítico do time de Data Science | ... | ... |
| **Total Custo Operacional Anual** | | **R$ ...** |

### 4.3 Benefícios Econômicos Estimados (1 ano)

| Fonte de Benefício | Premissa Adotada | Valor Estimado (R$) |
|--------------------|-----------------|---------------------|
| Redução de perdas por inadimplência (melhora na seleção de limites) | ... | ... |
| Aumento do retorno esperado da carteira (interchange otimizado) | ... | ... |
| Ganho de eficiência na concessão (redução de retrabalho analítico) | ... | ... |
| Melhora na conversão por oferta mais adequada ao perfil | ... | ... |
| **Total Benefícios Estimados** | | **R$ ...** |

### 4.4 Cálculo do ROI

```
Benefício Líquido = Total Benefícios – (Investimento Inicial + Custo Operacional Anual)
                  = R$ ... – (R$ ... + R$ ...)
                  = R$ ...

ROI = (Benefício Líquido / Investimento Total) × 100
    = (R$ ... / R$ ...) × 100
    = ...%
```

### 4.5 Interpretação do Resultado

> *[Interpretar o ROI calculado: o que ele significa para o Banco Pan? Em quanto tempo o investimento se paga? Quais premissas têm maior impacto no resultado e merecem validação com o parceiro?]*

---

*Documento elaborado no contexto do projeto acadêmico do Inteli — Sprint 1.*
*Informações restritas conforme termos do TAPI. Não publicar fora do ambiente acadêmico.*


### 5. Referências

- [Blue Ocean Strategy - Four Actions Framework](https://www.blueoceanstrategy.com/tools/four-actions-framework/)
- [Banco PAN - Divulgação de Resultados 4T24](https://ri.bancopan.com.br/Download.aspx?Arquivo=jCdr5WHt4IpHc4mmXIkKKQ%3D%3D&linguagem=pt)
- [Banco Central do Brasil - Relatório de Cidadania Financeira 2025](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/RIF/Relatorio_de_Cidadania_Financeira_2025.pdf)
- [Banco Central do Brasil - Resolução CMN nº 4.557/2017](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50344/Res_4557_v12_P.pdf)
- [Presidência da República - Lei nº 14.181/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/L14181.htm)
