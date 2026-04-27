# Entendimento do Negócio
## Projeto de Otimização de Limites de Crédito — Banco Pan / BTG Pactual

---

## 1. Matriz de Avaliação de Valor — Oceano Azul

### 1.1 Contexto da Comparação

> *[Descrever as três alternativas comparadas: (1) prática tradicional empírica do banco, (2) solução baseada em regras fixas/segmentação simples, (3) solução do grupo — modelo de otimização linear individualizado.]*

### 1.2 Atributos Avaliados

| # | Atributo | Descrição no contexto do projeto |
|---|----------|----------------------------------|
| 1 | Precisão na definição do limite | ... |
| 2 | Controle de risco de inadimplência | ... |
| 3 | Retorno esperado da carteira | ... |
| 4 | Aderência à capacidade de pagamento | ... |
| 5 | Escalabilidade da decisão | ... |
| 6 | Transparência/explicabilidade | ... |
| 7 | Personalização por perfil de cliente | ... |
| 8 | Governança e auditabilidade | ... |

> *[Justificar a escolha de cada atributo e sua relevância para o Banco Pan.]*

### 1.3 Gráfico da Matriz de Valor

> *[Inserir aqui o gráfico de curva de valor comparando as três alternativas nos 8 atributos — escala de 0 a 5.]*

### 1.4 As Quatro Ações do Oceano Azul

#### Eliminar
> *[Quais práticas da abordagem tradicional a solução elimina? Ex: decisões excessivamente empíricas, concessão padronizada sem segmentação.]*

- ...
- ...

#### Reduzir
> *[Quais atributos são reduzidos em relação às práticas atuais? Ex: subjetividade da decisão, exposição desnecessária ao risco.]*

- ...
- ...

#### Aumentar
> *[Quais atributos são elevados acima do padrão? Ex: assertividade da oferta, uso de dados na decisão.]*

- ...
- ...

#### Criar
> *[Quais atributos a solução cria e que não existem hoje? Ex: balanceamento simultâneo entre risco e retorno, visão integrada de inadimplência física e financeira.]*

- ...
- ...

### 1.5 Justificativa da Diferenciação
> *[Explicar como, em conjunto, as quatro ações geram uma proposta de valor diferenciada no contexto específico do projeto.]*

---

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

> **Nota metodológica:** O TAPI não apresenta orçamento fechado para esta implementação. Os valores a seguir combinam **dados extraídos diretamente das bases fornecidas pelo parceiro** (safras M1 e M3) com premissas de mercado explicitamente declaradas para os itens sem referência nos dados. Toda estimativa assumida está identificada como tal.

---

### 4.1 Premissas Gerais da Análise

As premissas abaixo combinam dados extraídos diretamente das bases fornecidas pelo parceiro (safras M1 e M3) com estimativas de mercado para os itens sem referência nos dados. Cada premissa está identificada pela sua origem.

| Código | Premissa | Valor | Origem |
|--------|----------|-------|--------|
| P1 | Clientes elegíveis por safra | ~2.500.000 | **Base de dados** (M1: 1.836.085 / M3: 3.137.258 — média) |
| P2 | Limite médio ofertado | R$ 1.144 | **Base de dados** (M1: R$ 1.178 / M3: R$ 1.109 — média) |
| P3 | Taxa de inadimplência atual (over30mob3) | 7,5% | **Base de dados** (M1: 7,59% / M3: 7,45% — média) |
| P4 | Taxa de ativação entre contratantes | 87,7% | **Base de dados** (M1: 5.704 ativados / 6.506 contratantes) |
| P5 | Gasto mensal médio do cliente ativo | R$ 343 (30% do limite) | Estimativa — benchmark setor de cartões no Brasil |
| P6 | Taxa de interchange | 1,2% por transação | Estimativa — média de mercado (Abecs/BCB) |
| P7 | Melhora esperada na inadimplência | 0,2 p.p. (de 7,5% para 7,3%) | Estimativa conservadora — ganho incremental sobre processo já existente |
| P8 | Taxa de recuperação sobre saldo inadimplente | 30% | Estimativa — benchmark mercado de crédito não consignado |
| P9 | Cobertura do modelo no ano 1 | 10% da carteira elegível = 250.000 clientes | Estimativa — ano 1 inclui desenvolvimento, testes e entrada em produção apenas no 2º semestre |
| P10 | Custo-hora profissional técnico sênior | R$ 180/hora | Estimativa — mercado brasileiro de Data Science bancário (CLT + encargos) |
| P11 | Crescimento no volume transacionado da base ativa coberta pelo modelo | 3% | Estimativa conservadora — efeito esperado da melhor adequação de limites ao perfil de risco; alinhado com literatura de credit limit optimization (ex.: estudos McKinsey e BCB sobre impacto de limites personalizados no engajamento) |

> **Nota sobre P9:** Diferentemente de um sistema já em produção, o primeiro ano contempla os meses de desenvolvimento, validação e homologação. A solução entra efetivamente em operação apenas na segunda metade do ano, justificando uma cobertura inicial conservadora de 10% da base elegível (~250.000 clientes).

---

### 4.2 Investimento Inicial

Valor que o Banco Pan precisaria desembolsar para colocar a solução em produção.

| Item | Detalhamento | Valor (R$) |
|------|-------------|-----------|
| Desenvolvimento do modelo | 4 profissionais × 200h × R$ 180/h (P10) | R$ 144.000 |
| Integração com sistemas internos | Esforço de TI para conexão ao motor de crédito e APIs internas | R$ 150.000 |
| Testes e validação | 2 profissionais × 120h × R$ 180/h + infraestrutura de testes | R$ 93.200 |
| Governança e segurança de dados | Compliance LGPD, controles internos, horas jurídicas | R$ 20.000 |
| Documentação e transferência de conhecimento | 1 profissional × 40h × R$ 180/h | R$ 7.200 |
| **Total Investimento Inicial** | | **R$ 414.400** |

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
Perda líquida por inadimplente: R$ 1.144 × 70% = R$ 800,80  (P2 × (1 – P8))

Situação ATUAL (sem modelo):
  250.000 × 7,5% = 18.750 inadimplentes
  Perda total:  18.750 × R$ 800,80 = R$ 15.015.000

Situação COM modelo:
  250.000 × 7,3% = 18.250 inadimplentes
  Perda total:  18.250 × R$ 800,80 = R$ 14.614.600

Economia (redução de perda): R$ 15.015.000 – R$ 14.614.600 = R$ 400.400
```

#### Benefício 2 — Aumento de receita via interchange *(receita incremental)*

Com limites mais adequados ao perfil de cada cliente, espera-se que clientes bem calibrados transacionem mais. Adota-se **crescimento de 3%** no volume transacionado da base ativa coberta(**P11**).

```
Clientes ativos: 250.000 × 87,7% (P4) = 219.250 clientes
Gasto mensal médio: R$ 343/cliente (P5)

Receita de interchange ATUAL (sem modelo):
  Volume mensal: 219.250 × R$ 343 = R$ 75.202.750
  Receita mensal: R$ 75.202.750 × 1,2% (P6) = R$ 902.433
  Receita anual atual: R$ 902.433 × 12 = R$ 10.829.196

Receita de interchange COM modelo (crescimento de 3%):
  Receita anual com modelo: R$ 10.829.196 × 1,03 = R$ 11.154.072

Receita incremental anual: R$ 11.154.072 – R$ 10.829.196 = R$ 324.876
```

#### Resumo dos benefícios

| Fonte | Tipo | Situação Atual | Com Modelo | Ganho Incremental |
|-------|------|---------------|------------|-------------------|
| Perdas por inadimplência | Economia | R$ 15.015.000 | R$ 14.614.600 | **R$ 400.400** |
| Receita de interchange | Receita incremental | R$ 10.829.196 | R$ 11.154.072 | **R$ 324.876** |
| **Total Benefícios Incrementais** | | | | **R$ 725.276** |

---

### 4.5 Benefício Líquido

```
Receita incremental total:    R$ 725.276
Custos operacionais anuais: – R$ 128.800
                            ————————————
Benefício Líquido:            R$ 596.476
```

---

### 4.6 Cálculo do ROI

```
ROI = (Benefício Líquido / Investimento Inicial) × 100
    = (R$ 596.476 / R$ 414.400) × 100
    ≈ 143,9%

Payback = Investimento Inicial / (Benefício Líquido / 12 meses)
        = R$ 414.400 / (R$ 596.476 / 12)
        ≈ 8,3 meses
```

---

### 4.7 Interpretação do Resultado

O ROI de **~144%** indica que o projeto é financeiramente viável: o ganho gerado no primeiro ano supera o investimento inicial em mais de uma vez, com **payback em torno de 8 meses**. Esse resultado é obtido mesmo com uma cobertura conservadora de apenas 10% da carteira elegível.

O **benefício dominante é a redução de perdas por inadimplência** (~55% do total incremental), calculado com base na taxa de default real das safras M1 e M3 (média de 7,5%). O segundo benefício, receita de interchange (~45%), reflete o efeito da melhor adequação dos limites sobre o volume transacionado pelos clientes ativos.

Vale destacar que o **potencial da solução cresce substancialmente nos anos seguintes**: com o investimento inicial já amortizado e a cobertura expandida para 100% da base elegível (~2,5M clientes), os benefícios incrementais escalam proporcionalmente enquanto o custo anual permanece fixo em ~R$ 128.800, tornando o projeto ainda mais atrativo a partir do segundo ano.

**Sensibilidades relevantes:**
- Se a cobertura do ano 1 atingir 15% da carteira (375.000 clientes), o ROI sobe para ~195%.
- Se a melhora de inadimplência for de apenas 0,1 p.p., o ROI cai para ~96%, ainda positivo e com payback dentro do ano.
- Se o crescimento de interchange for de 1% em vez de 3%, o ROI cai para ~96%, mantendo a viabilidade do projeto.