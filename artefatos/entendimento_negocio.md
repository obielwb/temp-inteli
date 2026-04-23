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

> **Nota metodológica:** O TAPI não apresenta orçamento fechado para esta implementação. Todos os valores a seguir são estimativas baseadas em **premissas explicitamente declaradas**, combinando referenciais de mercado para projetos de Data Science no setor bancário brasileiro e o escopo técnico descrito no TAPI. Nenhum número foi extraído diretamente do Banco Pan. Onde há incerteza, a premissa mais conservadora foi adotada.

---

### 4.1 Premissas Gerais da Análise

Antes de apresentar os valores, é necessário estabelecer as premissas que sustentam toda a análise:

**P1 — Escala da carteira elegível:** O Banco Pan/BTG possui milhões de correntistas ativos. Para fins desta análise, adota-se conservadoramente uma base de **500.000 clientes elegíveis** ao cartão de crédito pré-aprovado por safra, volume compatível com bancos digitais de médio-grande porte no Brasil.

**P2 — Limite médio ofertado:** Assume-se um limite médio de **R$ 1.200 por cliente**, valor condizente com o perfil de crédito massificado descrito no TAPI (público com menor acesso bancário, limites mínimos de R$ 200, múltiplos de R$ 50).

**P3 — Taxa de utilização do limite:** Estima-se que **40% dos clientes** que contratam o cartão efetivamente o utilizam (ativação), com gasto médio mensal equivalente a **30% do limite concedido** (R$ 360/mês), baseado em benchmarks do setor de cartões no Brasil.

**P4 — Taxa de interchange:** Conforme dados públicos do Banco Central e da Abecs, a taxa de intercâmbio para cartões de crédito no Brasil **não possui teto regulatório**, com valor médio de mercado em torno de **1,0% a 1,5% por transação**. Adota-se **1,2%** como premissa conservadora.

**P5 — Taxa de inadimplência atual:** Segundo a Abecs e o Banco Central, a inadimplência em cartão de crédito para pessoas físicas ficou em **7,2% no primeiro trimestre de 2024**. Este é o benchmark de referência para a carteira atual do banco.

**P6 — Melhora esperada com a otimização:** O banco já possui um processo estruturado de concessão de crédito — o modelo não parte do zero, mas aprimora marginalmente uma decisão já existente. Adota-se uma **redução de 0,2 p.p. na taxa de inadimplência** da carteira atendida (de 7,2% para 7,0%), refletindo o ganho incremental realista de substituir uma decisão empírica por uma otimização matemática. Ganhos maiores (como 0,5–1,0 p.p.) seriam plausíveis apenas com dados históricos do parceiro confirmando essa magnitude após backtesting.

**P7 — Custo da inadimplência:** A perda esperada por cliente inadimplente é calculada como o limite médio ofertado que não é recuperado. Adota-se uma **taxa de recuperação de 30%** sobre o saldo em atraso (benchmark de mercado para recuperação de crédito não consignado), resultando em perda líquida de **70% do limite** para clientes inadimplentes.

**P8 — Custo de mão de obra técnica:** Referenciado no mercado brasileiro de Data Science bancário, o custo-hora de um profissional sênior de dados em uma instituição financeira é estimado em **R$ 150–200/hora** (CLT + encargos). Adota-se **R$ 180/hora**.

**P9 — Adoção gradual no primeiro ano:** Por tratar-se de um MVP em fase inicial, considera-se que a solução será aplicada a apenas **30% da carteira elegível no primeiro ano** (150.000 clientes), refletindo o tempo de desenvolvimento, validação interna, homologação com o motor de crédito e rollout gradual típico de projetos de Data Science em instituições financeiras. O potencial pleno (500.000 clientes) seria atingido a partir do segundo ano.

---

### 4.2 Investimento Inicial

| Item | Premissa Adotada | Valor Estimado (R$) |
|------|-----------------|---------------------|
| Desenvolvimento da solução (modelagem, formulação e implementação Python) | 3 profissionais × 200h cada = 600h × R$ 180/h | R$ 108.000 |
| Testes, validação e ajustes com o parceiro (backtesting nas safras disponíveis) | 1 profissional × 120h × R$ 180/h | R$ 21.600 |
| Integração com sistemas internos (motor de crédito, APIs) | Estimativa de esforço de TI para integração pontual | R$ 40.000 |
| Governança, segurança de dados e compliance (LGPD, controles internos) | Estimativa de horas jurídicas e de segurança da informação | R$ 20.000 |
| Documentação técnica e transferência de conhecimento ao time interno | 1 profissional × 40h × R$ 180/h | R$ 7.200 |
| **Total Investimento Inicial** | | **R$ 196.800** |

---

### 4.3 Custos Operacionais Anuais

| Item | Premissa Adotada | Valor Anual Estimado (R$) |
|------|-----------------|--------------------------|
| Monitoramento contínuo do modelo (acompanhamento de KPIs de inadimplência e rentabilidade) | 0,5 FTE × R$ 120.000/ano (salário analista DS pleno) | R$ 60.000 |
| Ajustes periódicos de parâmetros e restrições (revisão trimestral de política de crédito) | 40h/trimestre × R$ 180/h × 4 trimestres | R$ 28.800 |
| Infraestrutura computacional (processamento em nuvem para rodar otimização em lote) | Estimativa de uso de cloud computing para carteira de até 150k clientes no ano 1, escalável conforme rollout | R$ 12.000 |
| **Total Custo Operacional Anual** | | **R$ 100.800** |

---

### 4.4 Benefícios Econômicos Estimados (horizonte de 1 ano)

Conforme Premissa P9, os benefícios do ano 1 são calculados sobre **30% da carteira elegível (150.000 clientes)**, refletindo a adoção gradual do MVP. Os cálculos abaixo distinguem explicitamente entre **economias** (custos evitados) e **receitas incrementais**.

#### Benefício 1 — Redução de perdas por inadimplência *(economia — custo evitado)*

O banco já possui um processo de concessão — o modelo melhora marginalmente essa decisão. Adota-se uma redução de **0,2 p.p.** na taxa de inadimplência (de 7,2% para 7,0%), conforme Premissa P6. Trata-se de uma **economia**, pois representa uma perda que o banco deixa de incorrer.

```
Base ano 1 (P9): 150.000 clientes

Clientes inadimplentes antes: 150.000 × 7,2% = 10.800 clientes
Clientes inadimplentes depois: 150.000 × 7,0% = 10.500 clientes
Redução: 300 clientes a menos em situação de inadimplência

Perda líquida por cliente inadimplente: R$ 1.200 × 70% = R$ 840 (Premissa P7)
Economia estimada: 300 × R$ 840 = R$ 252.000
```

#### Benefício 2 — Aumento de receita via interchange otimizado *(receita incremental)*

Com limites mais adequados ao perfil de cada cliente, espera-se um aumento moderado no volume transacionado. Adota-se **3% de crescimento incremental** no volume da carteira ativa coberta pelo modelo — ganho conservador que reflete melhor adequação da oferta sem superestimar o efeito comportamental do cliente. Trata-se de uma **receita incremental**.

```
Base ano 1 (P9): 150.000 clientes
Clientes ativos (ativação 40%, P3): 150.000 × 40% = 60.000 clientes

Gasto mensal médio: R$ 360/cliente (P3)
Volume mensal sobre essa base: 60.000 × R$ 360 = R$ 21.600.000
Aumento de 3% no volume: R$ 21.600.000 × 3% = R$ 648.000/mês adicional
Receita incremental anual de interchange: R$ 648.000 × 12 × 1,2% = R$ 93.312
```

#### Benefício 3 — Ganho de eficiência analítica *(economia operacional)*

A substituição de um processo empírico e manual por um modelo automatizado reduz o tempo analítico do time de Data Science. Esta é uma **economia operacional** independente do tamanho da carteira coberta, pois reflete a automação do processo de decisão em si.

```
30h/mês × 12 meses × R$ 180/h = R$ 64.800/ano
```

| Fonte de Benefício | Tipo | Valor Estimado Anual (R$) |
|--------------------|------|--------------------------|
| Redução de perdas por inadimplência | Economia (custo evitado) | R$ 252.000 |
| Aumento de receita de interchange | Receita incremental | R$ 93.312 |
| Ganho de eficiência analítica | Economia operacional | R$ 64.800 |
| **Total Benefícios Estimados** | | **R$ 410.112** |

---

### 4.5 Cálculo do ROI

```
Investimento Total (ano 1) = Investimento Inicial + Custo Operacional Anual
                           = R$ 196.800 + R$ 100.800
                           = R$ 297.600

Benefício Líquido = Total Benefícios – Investimento Total
                  = R$ 410.112 – R$ 297.600
                  = R$ 112.512

ROI = (Benefício Líquido / Investimento Total) × 100
    = (R$ 112.512 / R$ 297.600) × 100
    ≈ 37,8%

Payback = Investimento Total / (Benefícios / 12 meses)
        = R$ 297.600 / (R$ 410.112 / 12)
        ≈ 8,7 meses
```

---

### 4.6 Interpretação do Resultado

O ROI estimado de **~38% no primeiro ano** é condizente com o estágio de maturidade do projeto: trata-se de um MVP aplicado a 30% da carteira, com ganhos incrementais conservadores sobre um processo de concessão já existente. O **payback em ~9 meses** indica que o investimento se paga ainda dentro do primeiro ano operacional, resultado positivo.

É importante ressaltar que este ROI **não reflete o potencial pleno da solução**. A partir do segundo ano, com rollout para 100% da carteira elegível (500.000 clientes) e investimento inicial já amortizado, o custo anual cai para R$ 100.800 e os benefícios crescem proporcionalmente (~3,3×). Nesse cenário, o ROI projetado para o ano 2 supera **300%**, o que justifica economicamente a continuidade e expansão do projeto.

O **benefício dominante é a redução de inadimplência** (~61% do total), evidenciando que a premissa mais sensível da análise é a magnitude da melhora na taxa de default (Premissa P6). A escolha de 0,2 p.p. é conservadora e justificada pelo fato de que o banco já possui um processo estruturado — o modelo representa um aprimoramento incremental, não uma ruptura completa. Após o backtesting nas safras reais disponibilizadas pelo parceiro, essa premissa poderá ser calibrada com maior precisão.

**Sensibilidades relevantes a monitorar:**
- Se a melhora real de inadimplência for de 0,3 p.p. (50% acima do estimado), o ROI sobe para ~60%, ainda dentro de uma faixa conservadora.
- Se a adoção no ano 1 for de apenas 20% da carteira, o ROI cai para ~9%, com payback extrapolando o horizonte de 1 ano — cenário que reforça a importância de garantir o rollout mínimo de 30%.
- Os benefícios de interchange são os mais incertos e dependem de validação com o parceiro na Sprint 2.