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

#### Figura 1. Curva de valor da matriz

![Gráfico da matriz de avaliação de valor](../assets/matriz_avaliacao_oceano_azul.svg)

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

### 3.1 Segmento de Cliente

#### Cliente Direto (usuário da solução)
> *[Times internos: Data Science e estratégia/políticas de crédito do Banco Pan.]*

#### Cliente Final (impactado pela solução)
> *[Correntistas elegíveis à concessão de cartão de crédito.]*

### 3.2 Perfil do Cliente

#### Tarefas do Cliente *(Customer Jobs)*
> *[O que os times internos precisam fazer? Ex: definir limites pré-aprovados de forma sistemática, apresentar decisões auditáveis para liderança.]*

- ...
- ...

#### Dores *(Pains)*
> *[Problemas gerados pela situação atual. Ex: dificuldade em equilibrar risco e rentabilidade; decisões pouco escaláveis; possibilidade de limites inadequados ao perfil; aumento de inadimplência ou perda de atratividade.]*

- ...
- ...

#### Ganhos *(Gains)*
> *[Benefícios desejados. Ex: maior aderência entre limite e capacidade de pagamento; melhor balanceamento risco-retorno; maior consistência na decisão.]*

- ...
- ...

### 3.3 Mapa de Valor da Solução

#### Produtos e Serviços
> *[Descrever objetivamente o que está sendo entregue: modelo de otimização linear em Python que define limites pré-aprovados por cliente ou cluster, respeitando restrições de inadimplência física, financeira e capacidade de pagamento.]*

#### Aliviadores de Dor *(Pain Relievers)*
> *[Como a solução elimina ou reduz cada dor identificada acima.]*

- ...
- ...

#### Criadores de Ganho *(Gain Creators)*
> *[Como a solução gera os benefícios identificados acima.]*

- ...
- ...

### 3.4 Figura do Canvas

> *[Inserir aqui a figura do Value Proposition Canvas preenchida.]*

## 4. Análise Financeira do Projeto

> **Nota metodológica:** O TAPI não apresenta orçamento fechado para esta implementação. Os valores a seguir combinam **dados extraídos diretamente das bases fornecidas pelo parceiro** (safras M1, M2 e M3) com premissas de mercado explicitamente declaradas para os itens sem referência nos dados. Toda estimativa assumida está identificada como tal.

---

### 4.1 Premissas Gerais da Análise

As premissas abaixo combinam dados extraídos diretamente das bases fornecidas pelo parceiro (safras M1, M2 e M3) com estimativas de mercado para os itens sem referência nos dados. Cada premissa está identificada pela sua origem.

| Código | Premissa | Valor | Origem |
|--------|----------|-------|--------|
| P1 | Clientes elegíveis por safra | ~2.260.000 | **Base de dados** (M1: 1.836.085 / M2: 1.805.274 / M3: 3.137.258 — média) |
| P2 | Limite médio ofertado | R$ 1.178 | **Base de dados** (M1: R$ 1.178 / M2: R$ 1.247 / M3: R$ 1.109 — média) |
| P3 | Taxa de inadimplência atual (over30mob3) | 7,51% | **Base de dados** (M1: 7,59% / M2: 7,50% / M3: 7,45% — média) |
| P4 | Taxa de ativação entre contratantes | 86,1% | **Base de dados** (M1: 87,7% / M2: 84,4% — média) |
| P5 | Gasto mensal médio do cliente ativo | R$ 353 (30% do limite) | Estimativa — benchmark setor de cartões no Brasil |
| P6 | Taxa de interchange | 1,2% por transação | Estimativa — média de mercado (Abecs/BCB) |
| P7 | Melhora esperada na inadimplência | 0,2 p.p. (de 7,51% para 7,31%) | Estimativa conservadora — ganho incremental sobre processo já existente |
| P8 | Taxa de recuperação sobre saldo inadimplente | 30% | Estimativa — benchmark mercado de crédito não consignado |
| P9 | Cobertura do modelo no ano 1 | 10% da carteira elegível = 226.000 clientes | Estimativa — ano 1 inclui desenvolvimento, testes e entrada em produção apenas no 2º semestre |
| P10 | Custo-hora profissional técnico sênior | R$ 180/hora | Estimativa — mercado brasileiro de Data Science bancário (CLT + encargos) |
| P11 | Crescimento no volume transacionado da base ativa coberta pelo modelo | 3% | Estimativa conservadora — efeito esperado da melhor adequação de limites ao perfil de risco |

> **Nota sobre P9:** Diferentemente de um sistema já em produção, o primeiro ano contempla os meses de desenvolvimento, validação e homologação. A solução entra efetivamente em operação apenas na segunda metade do ano, justificando uma cobertura inicial conservadora de 10% da base elegível (~226.000 clientes).

---

### 4.2 Investimento Inicial

Valor que o Banco Pan precisaria desembolsar para colocar a solução em produção.

| Item | Detalhamento | Valor (R$) |
|------|-------------|-----------|
| Desenvolvimento do modelo e testes | 7 profissionais × 120h × R$ 180/h (P10) | R$ 151.200 |
| Integração com sistemas internos | Esforço de TI para conexão ao motor de crédito e APIs internas | R$ 150.000 |
| Governança e segurança de dados | Compliance LGPD, controles internos, horas jurídicas | R$ 20.000 |
| Documentação e transferência de conhecimento | 1 profissional × 40h × R$ 180/h | R$ 7.200 |
| **Total Investimento Inicial** | | **R$ 328.400** |

---

### 4.3 Custos Operacionais Anuais

Custos para manter a solução funcionando ao longo do primeiro ano.

| Item | Detalhamento | Valor anual (R$) |
|------|-------------|-----------------|
| Monitoramento do modelo | 0,5 FTE × R$ 120.000/ano (analista DS pleno) | R$ 60.000 |
| Infraestrutura computacional | Cloud computing para processar lotes de 250k clientes | R$ 40.000 |
| Ajustes periódicos de parâmetros | 40h/trimestre × R$ 180/h × 4 trimestres (P10) | R$ 28.800 |
| **Total Custo Operacional Anual** | | **R$ 128.800** |

---

### 4.4 Receita Incremental Gerada pelo Projeto (1 ano)

Seguindo a orientação de usar apenas o **aumento causado pela solução**, os benefícios são calculados sobre os 250.000 clientes cobertos no ano 1 (P9) e apresentados com o comparativo "antes vs. depois".

#### Benefício 1 — Redução de perdas por inadimplência *(economia — custo evitado)*

O modelo otimiza a alocação de limites ao perfil de risco individual, reduzindo marginalmente a inadimplência da carteira coberta em **0,2 p.p.** (P7).

```
Perda líquida por inadimplente: R$ 1.178 × 70% = R$ 824,60  (P2 × (1 – P8))

Situação ATUAL (sem modelo):
  226.000 × 7,51% = 16.973 inadimplentes
  Perda total:  16.973 × R$ 824,60 = R$ 13.993.058

Situação COM modelo:
  226.000 × 7,31% = 16.521 inadimplentes
  Perda total:  16.521 × R$ 824,60 = R$ 13.620.217

Economia (redução de perda): R$ 13.993.058 – R$ 13.620.217 = R$ 372.841
```

#### Benefício 2 — Aumento de receita via interchange *(receita incremental)*

Com limites mais adequados ao perfil de cada cliente, espera-se que clientes bem calibrados transacionem mais. Adota-se **crescimento de 3%** no volume transacionado da base ativa coberta(P11).

```
Clientes ativos: 226.000 × 86,1% (P4) = 194.586 clientes
Gasto mensal médio: R$ 353/cliente (P5)

Receita de interchange ATUAL (sem modelo):
  Volume mensal: 194.586 × R$ 353 = R$ 68.688.858
  Receita mensal: R$ 68.688.858 × 1,2% (P6) = R$ 824.266
  Receita anual atual: R$ 824.266 × 12 = R$ 9.891.192

Receita de interchange COM modelo (crescimento de 3%):
  Receita anual com modelo: R$ 9.891.192 × 1,03 = R$ 10.187.928

Receita incremental anual: R$ 10.187.928 – R$ 9.891.192 = R$ 296.736
```

#### Resumo dos benefícios

| Fonte | Tipo | Situação Atual | Com Modelo | Ganho Incremental |
|-------|------|---------------|------------|-------------------|
| Perdas por inadimplência | Economia | R$ 13.993.058 | R$ 13.620.217 | **R$ 372.841** |
| Receita de interchange | Receita incremental | R$ 9.891.192 | R$ 10.187.928 | **R$ 296.736** |
| **Total Benefícios Incrementais** | | | | **R$ 669.577** |

---

### 4.5 Benefício Líquido

```
Receita incremental total:    R$ 669.577
Custos operacionais anuais: – R$ 128.800
                            ————————————
Benefício Líquido:            R$ 540.777
```

---

### 4.6 Cálculo do ROI

```
ROI = (Benefício Líquido / Investimento Inicial) × 100
    = (R$ 540.777 / R$ 328.400) × 100
    ≈ 164,7%

Payback = Investimento Inicial / (Benefício Líquido / 12 meses)
        = R$ 328.400 / (R$ 540.777 / 12)
        ≈ 7,3 meses
```

---

### 4.7 Interpretação do Resultado

O ROI de **~165%** indica que o projeto é financeiramente viável: o ganho gerado no primeiro ano supera o investimento inicial em mais de uma vez e meia, com **payback em torno de 7 meses**. Esse resultado é obtido com cobertura conservadora de apenas 10% da carteira elegível (~226.000 clientes).

O **benefício dominante é a redução de perdas por inadimplência** (~56% do total incremental), calculado com base na taxa de default real das três safras M1, M2 e M3 (média de 7,51%). O segundo benefício, receita de interchange (~44%), reflete o efeito da melhor adequação dos limites sobre o volume transacionado pelos clientes ativos.

Vale destacar que o **potencial da solução cresce substancialmente nos anos seguintes**: com o investimento inicial já amortizado e a cobertura expandida para 100% da base elegível (~2,26M clientes), os benefícios incrementais escalam proporcionalmente enquanto o custo anual permanece fixo em ~R$ 128.800, tornando o projeto ainda mais atrativo a partir do segundo ano.

**Sensibilidades relevantes:**
- Se a cobertura do ano 1 atingir 15% da carteira (339.000 clientes), o ROI sobe para ~210%.
- Se a melhora de inadimplência for de apenas 0,1 p.p., o ROI cai para ~103%, ainda positivo e com payback dentro do ano.
- Se o crescimento de interchange for de 1% em vez de 3%, o ROI cai para ~107%, mantendo a viabilidade do projeto.
=======
*Documento elaborado no contexto do projeto acadêmico do Inteli — Sprint 1.*
*Informações restritas conforme termos do TAPI. Não publicar fora do ambiente acadêmico.*


### 5. Referências

- [Blue Ocean Strategy - Four Actions Framework](https://www.blueoceanstrategy.com/tools/four-actions-framework/)
- [Banco PAN - Divulgação de Resultados 4T24](https://ri.bancopan.com.br/Download.aspx?Arquivo=jCdr5WHt4IpHc4mmXIkKKQ%3D%3D&linguagem=pt)
- [Banco Central do Brasil - Relatório de Cidadania Financeira 2025](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/RIF/Relatorio_de_Cidadania_Financeira_2025.pdf)
- [Banco Central do Brasil - Resolução CMN nº 4.557/2017](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50344/Res_4557_v12_P.pdf)
- [Presidência da República - Lei nº 14.181/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/L14181.htm)
