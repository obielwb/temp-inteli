# Entendimento do Negócio
## Projeto de Otimização de Limites de Crédito — Banco Pan / BTG Pactual


## 1. Matriz de avaliação de valor - Oceano Azul

### 1.1. Contexto da comparação

A matriz compara três abordagens para a definição de limites pré-aprovados de cartão de crédito no Banco Pan:

1. **Prática tradicional/empírica de crédito**: Definição empírica de limites baseada em regras fixas e julgamento analítico de especialistas, sem otimização formal.
2. **Solução simples por regras fixas**: Aplicação de faixas predefinidas de limite por score, renda, capacidade de pagamento ou filtros de negócio, com baixa otimização individual.
3. **Solução proposta pelo grupo**: Modelo de otimização linear para selecionar e atribuir limites pré-aprovados por cliente ou por agrupamentos com alta granularidade, maximizando retorno esperado e respeitando restrições de risco, política de crédito e capacidade de pagamento.

A comparação está ancorada no desafio do projeto: transformar a definição de limites pré-aprovados em uma decisão científica e sistemática, capaz de equilibrar atratividade do produto, risco de inadimplência, retorno esperado e saúde da carteira.

### 1.2. Escala utilizada

As notas variam de **1 a 5**, em que **1** indica baixa entrega de valor no atributo e **5** indica alta entrega de valor para o Banco PAN.

| Atributo de valor para o Banco PAN | Prática tradicional/empírica | Regras fixas | Solução proposta pelo grupo | Justificativa das notas |
|---|---:|---:|---:|---|
| 1. Precisão na definição do limite por cliente | 2 | 3 | 5 | A prática empírica tende a reaproveitar critérios históricos e o limite previamente concedido. Regras fixas melhoram a padronização, mas ainda tratam clientes semelhantes de forma grosseira. A solução do grupo usa variáveis como probabilidade de inadimplência, scores, renda estimada, capacidade de pagamento e limite ofertado para encontrar o limite que melhor atende ao perfil de cada cliente. |
| 2. Controle simultâneo de risco e retorno | 2 | 2 | 5 | A decisão tradicional pode olhar risco e retorno separadamente. Regras fixas reduzem alguns riscos, mas não otimizam a carteira. O modelo proposto coloca o retorno esperado na função objetivo e incorpora restrições de inadimplência física e financeira, evitando que a maximização de receita aumente indevidamente o risco da carteira. |
| 3. Aderência à capacidade de pagamento e alavancagem | 2 | 3 | 5 | No projeto, o banco explicita o interesse em limitar a alavancagem frente à capacidade de pagamento, permitindo mais flexibilidade apenas para perfis menos arriscados. Regras fixas conseguem impor tetos simples, mas o modelo proposto pode combinar capacidade de pagamento antes e após deduzir saldos a vencer, perfil de risco e multiplicadores de alavancagem em restrições explícitas. |
| 4. Personalização por perfil de cliente (**ANALISAR**) | 2 | 2 | 5 | A prática tradicional e as regras por faixa podem gerar limites padronizados demais. A solução proposta busca seleção individualizada; se a granularidade individual não for viável, o TAPI aceita clusterização com no mínimo 100 clusters, preservando diferenciação relevante entre perfis. |
| 5. Transparência e governança da decisão | 2 | 3 | 4 | Regras fixas são simples de explicar, mas podem esconder trade-offs econômicos. A solução proposta documenta função objetivo, restrições e simplificações lineares, o que facilita validação por Data Science, estratégia de crédito, TI, dados e segurança. A nota não é 5 porque modelos de otimização ainda exigem governança cuidadosa para serem comunicados a usuários não técnicos. |
| 6. Escalabilidade e integração operacional | 2 | 3 | 4 | Regras fixas são fáceis de operacionalizar, mas limitadas em valor. O projeto requer software preferencialmente em Python e integração posterior com motores internos de crédito. A solução proposta tem boa escalabilidade, mas recebe nota 4 porque depende de testes, validação, dados governados e integração prática ao ambiente do banco. |
| 7. Atratividade da oferta ao cliente elegível | 2 | 2 | 4 | Limites muito baixos reduzem atratividade e conversão; limites muito altos aumentam inadimplência. O modelo proposto pode considerar propensão de contrato, ativação e retorno esperado para sugerir limites mais competitivos. A nota é 4 porque a atratividade também depende de fatores externos ao limite, como comunicação da oferta e experiência no canal digital. |
| 8. Flexibilidade para metas de negócio | 1 | 2 | 5 | É desejável estabelecer metas de produção, volume financeiro de limite ofertado e rentabilidade. A abordagem tradicional e as regras fixas adaptam essas metas com retrabalho. A solução pode inserir essas metas como restrições ou parâmetros, permitindo simular cenários sem reconstruir toda a política. |

### 1.3. Leitura da matriz

A curva de valor da solução proposta se diferencia porque entrega notas altas justamente nos pontos centrais do problema do Banco PAN/BTG: precisão do limite, controle de risco, retorno esperado, capacidade de pagamento e flexibilidade de metas. 

A prática tradicional pode funcionar para manter continuidade operacional, mas não explicita matematicamente o equilíbrio entre inadimplência e rentabilidade.

A alternativa por regras fixas melhora a implementação e a padronização, porém ainda é limitada para capturar diferenças individuais entre clientes, especialmente quando há informações como scores internos, probabilidade de inadimplência, renda estimada, propensão de contratação, capacidade de pagamento e histórico de ativação.

No projeto, a diferenciação não vem apenas de "usar tecnologia", mas de transformar a decisão de limite em um problema de pesquisa operacional: o modelo escolhe limites para maximizar retorno esperado, respeitando restrições de risco e negócio que já fazem parte da lógica do parceiro.

### 1.4. Quatro ações do Oceano Azul aplicadas ao projeto

#### Reduzir

- **Subjetividade na concessão de limites**: reduzir a dependência de interpretações manuais ou ajustes pouco padronizados, substituindo parte da decisão por uma formulação linear auditável.
- **Exposição desnecessária ao risco**: reduzir a chance de oferecer limites altos a clientes com maior probabilidade de inadimplência ou baixa capacidade de pagamento.
- **Retrabalho analítico entre áreas**: reduzir ciclos manuais entre Data Science e estratégia de crédito ao parametrizar metas de volume, rentabilidade e risco dentro do próprio modelo.
- **Desalinhamento entre limite e capacidade de pagamento**: reduzir situações em que o limite pré-aprovado excede a alavancagem aceitável para o perfil de risco do cliente.

#### Eliminar

- **Concessão padronizada sem segmentação suficiente**: eliminar a lógica de tratar clientes elegíveis como blocos amplos quando existem dados para diferenciar risco, renda, propensão e capacidade.
- **Critérios pouco explícitos na decisão final**: eliminar decisões que não deixam claro qual restrição ou premissa levou ao limite sugerido.
- **Soluções fora do escopo linear**: eliminar dependências de programação não linear, estocástica ou de modelos novos de score, pois o projeto deve usar scores fornecidos e manter compatibilidade com otimização linear.

#### Aumentar

- **Controle da inadimplência física e financeira**: elevar a governança do risco ao acompanhar tanto a média de probabilidade de default quanto a média ponderada pelo limite concedido.
- **Adequação econômica do limite**: aumentar a capacidade de conceder limites que sejam atrativos para o cliente sem destruir retorno esperado para o banco.
- **Consistência da política de crédito**: elevar a padronização da decisão ao aplicar as mesmas premissas e restrições para toda a base elegível.

#### Criar

- **Lógica estruturada de otimização de limites**: criar um modelo que decide limites de forma integrada, e não apenas uma tabela de faixas por score.
- **Balanceamento simultâneo entre retorno, risco e capacidade de pagamento**: criar uma decisão que considera, no mesmo problema, rentabilidade esperada, perda esperada, inadimplência da carteira e alavancagem.
- **Flexibilidade de cenários de negócio**: criar a possibilidade de testar metas de produção, volume financeiro ofertado e rentabilidade antes da aplicação no motor de crédito.
- **Saída operacional para integração futura**: criar uma base de resultados e um software em Python que apoiem a integração posterior aos motores internos do Banco PAN/BTG, com limites respeitando regras práticas como valor mínimo de R$ 200 e preferência por múltiplos de R$ 50.

### 1.5. Como a solução gera diferenciação

A solução proposta cria valor para o Banco PAN/BTG porque conecta a decisão de limite ao resultado econômico esperado da carteira. Em vez de apenas aprovar ou negar clientes, ela busca responder qual limite deve ser pré-aprovado para cada cliente elegível, considerando que limites baixos podem reduzir conversão e atratividade, enquanto limites altos podem elevar inadimplência e comprometer a saúde financeira do produto.

Essa diferenciação é especialmente relevante para o contexto do projeto porque o Banco PAN/BTG atua em crédito massificado e canais digitais, onde decisões precisam ser escaláveis, consistentes e governadas. Ao formalizar função objetivo, variáveis de decisão e restrições de risco, a solução do grupo oferece uma forma mais robusta de comparar o limite previamente concedido com o limite sugerido pelo modelo, que é justamente um dos critérios de validação indicados pelo parceiro.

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