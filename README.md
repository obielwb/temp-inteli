# Definição ótima de limites pré-aprovados de crédito

<p align="center">
<a href= "[https://www.inteli.edu.br/](https://www.inteli.edu.br/)"><img src="https://www.inteli.edu.br/wp-content/uploads/2024/06/logo-inteli-3-768x420-1.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0" width=10% height=10%></a>
</p>

<p align="center">
<a href= "[https://www.bancopan.com.br/](https://www.bancopan.com.br/)"><img src="https://cdn.cookielaw.org/logos/82b81c01-85cd-4ada-9c9d-656b3e5682dd/9be12e3b-5e10-436c-826d-d0dfc661f023/9c073e0c-345d-4dae-a9c4-b55a6c15e17f/banco-pan-logo-8.png" alt="Banco Pan / BTG Pactual" border="0" width=10% height=10%></a>
</p>

<br>

# G03 

## Integrantes:

  - <a href="https://www.linkedin.com/in/bernardolaurindo/">Bernardo Laurindo Gonzaga</a>
  - <a href="https://www.linkedin.com/in/eduardo-jesus-/">Eduardo Jesus Tavares Sant'Anna</a>
  - <a href="https://www.linkedin.com/in/gabriel-bartmanovicz/">Gabriel Willian Bartmanovicz</a>
  - <a href="https://www.linkedin.com/in/kethlenmartins/">Kethlen Martins da Silva</a>
  - <a href="https://www.linkedin.com/in/livia-saboia-tavares/">Lívia Sabóia Tavares</a>
  - <a href="https://www.linkedin.com/in/lucas-michel-pereira-1a338734b/">Lucas Michel Pereira</a>
  - <a href="https://www.linkedin.com/in/thulio-bacco-55a1172b4/">Thúlio Sallum Bacco Pinto</a>

## Professores:

### Orientador

  * <a href="https://www.linkedin.com/in/tmsasaki/">Tomaz Mikio Sasaki</a>

### Instrutores

* <a href="https://www.linkedin.com/in/bruna-mayer/">Bruna Mayer Costa</a>
* <a href="https://www.linkedin.com/in/fillipe-resina-b2211a22/">Fillipe Manoel Xavier Resina</a>
* <a href="https://www.linkedin.com/in/laizaribeiro/">Laíza Ribeiro Silva</a> 
* <a href="https://www.linkedin.com/in/cristinagramani/">Maria Cristina Nogueira Gramani</a> 
* <a href="https://www.linkedin.com/in/natalia-k-37a62052/">Natalia Varela da Rocha Kloeckner</a>
* <a href="https://www.linkedin.com/in/rodolfo-goya-6ab187/">Rodolfo Riyoei Goya</a>


## Descrição

<div align="justify">

&emsp; Este projeto tem como objetivo desenvolver um modelo de otimização linear para a definição de limites pré-aprovados de cartão de crédito para clientes do Banco Pan. Atualmente, a concessão de limites é um desafio complexo que exige um equilíbrio entre a atratividade do produto, a capacidade de pagamento do cliente e o risco de inadimplência. <br>

&emsp; A solução busca transformar a definição de limites em uma decisão científica e sistemática, utilizando técnicas de Pesquisa Operacional para maximizar o retorno esperado do banco. O modelo considera restrições de negócio, como a capacidade de pagamento do cliente e a inadimplência esperada, garantindo que a carteira de crédito se mantenha saudável e rentável. A entrega consiste em um software desenvolvido em Python, capaz de processar os dados fornecidos e sugerir limites ótimos, alinhados às metas estratégicas da instituição.

</div>

## Estrutura do Projeto

```
g03/
├── README.md
├── apps/
│   └── algoritmo_simples/
│       ├── algoritmos/
│       │   ├── branch_bound.py  # Otimização com restrição de limite mínimo operacional
│       │   └── simplex.py       # Otimização linear contínua por Simplex
│       ├── exemplos/            # Bases de exemplo para execução local
│       ├── avaliacao.py         # Regras financeiras, métricas e agregação da carteira
│       ├── ingestao.py          # Leitura, validação e pré-processamento dos dados
│       ├── main.py              # Interface de linha de comando da aplicação
│       ├── modelos.py           # Dataclasses compartilhadas pela pipeline
│       ├── pipeline.py          # Orquestra ingestão, algoritmo e montagem da saída
│       ├── restricoes.py        # Compatibilidade para funções de avaliação/restrição
│       └── README.md            # Documentação específica da aplicação modular
├── artefatos/                   # Entregáveis técnicos, UX, negócio, modelagem e algoritmo
├── assets/                      # Imagens, diagramas e recursos visuais dos artefatos
├── documentos/                  # Documentos administrativos e apresentações
├── notebooks/                   # Análises exploratórias e protótipos em notebook
├── outros/                      # Materiais auxiliares reservados ao projeto
└── src/                         # Pasta reservada para futuras evoluções do código
```

## Instalação

### Pré-requisitos

Para executar este projeto, você precisará ter instalado:

  - **Python 3.x**: [Link para download](https://www.python.org/)
  - **Git**: [Link para download](https://git-scm.com/)
  - **Bibliotecas Python**: `numpy` para os algoritmos; `pandas` e `pyarrow` apenas para leitura de arquivos Parquet; `jupyter` para execução dos notebooks.

### Clonar o repositório

```bash
git clone https://git.inteli.edu.br/graduacao/2026-1b/t15/g03.git
cd g03
```

### Instalação das dependências

```bash
# Crie um ambiente virtual (recomendado)
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install numpy pandas pyarrow jupyter
```

## Como rodar o projeto

### Executar a aplicação modular

```bash
PYTHONPATH=apps/algoritmo_simples python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes.csv \
  --algoritmo simplex
```

Para executar com Branch and Bound:

```bash
PYTHONPATH=apps/algoritmo_simples python apps/algoritmo_simples/main.py \
  --entrada apps/algoritmo_simples/exemplos/clientes.csv \
  --algoritmo branch_bound
```

### Executar o notebook

#### Opcao 1: Jupyter

```bash
# Rode o notebook
jupyter notebook notebooks/notebook.ipynb
```

Com o ambiente virtual ativado, abra o notebook no navegador e execute as celulas na ordem.

#### Opcao 2: VS Code ou outra IDE

1. Instale as extensoes Python e Jupyter (VS Code).
2. Abra o arquivo `notebooks/notebook.ipynb` na IDE.
3. Selecione o interpretador Python do ambiente virtual `venv`.
4. Execute as celulas na ordem.



## Histórico de lançamentos

  * 0.2.0 - 15/05/2026
      * Sprint 2 - Refinamento da modelagem matemática, análise de sensibilidade, documentação de UX e protótipo de front-end, além da implementação da aplicação modular com pipeline de ingestão, avaliação financeira e algoritmos Simplex e Branch and Bound.
  * 0.1.0 - 29/04/2026
      * Sprint 1 - Definição do problema, análise exploratória dos dados e do contexto de industria e definição da função objetivo.

## Licença/License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://git.inteli.edu.br/graduacao/2026-1b/t15/g03.git">Definição ótima de limites pré-aprovados de crédito</a> by <a href="https://www.inteli.edu.br/">Inteli</a>, <a href="https://www.linkedin.com/in/bernardolaurindo/">Bernardo Gonzaga</a>, <a href="https://www.linkedin.com/in/eduardo-jesus-/">Eduardo Jesus</a>, <a href="https://www.linkedin.com/in/gabriel-bartmanovicz/">Gabriel Bartmanovicz</a>, <a href="https://www.linkedin.com/in/kethlenmartins/">Kethlen Silva</a>, <a href="https://www.linkedin.com/in/livia-saboia-tavares/">Lívia Tavares</a>, <a href="https://www.linkedin.com/in/lucas-michel-pereira-1a338734b/">Lucas Pereira</a>, <a href="https://www.linkedin.com/in/thulio-bacco-55a1172b4/">Thúlio Pinto</a> is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>
