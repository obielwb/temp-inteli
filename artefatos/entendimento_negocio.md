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