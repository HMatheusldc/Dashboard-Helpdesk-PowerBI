# Painel de Chamados — Análise Operacional de Helpdesk (Power BI)

Dashboard analítico desenvolvido no Power BI Desktop com dados simulados/fictícios para fins de estudo e portfólio, focado no acompanhamento operacional de chamados de suporte técnico de TI — cobrindo volume de atendimentos, status (Aberto e Fechado), cumprimento de SLA, distribuição por unidade, categoria, prioridade e desempenho da equipa técnica.

![Painel de Chamados](docs/painel-chamados.png)

## Visão Geral do Dashboard

O relatório foi organizado numa estrutura em grade de quatro faixas para facilitar a leitura executiva e operacional:

* **Cabeçalho e Filtros:** título do painel à esquerda acompanhado por filtros suspensos no topo para **Status**, **Unidade**, **Prioridade** e **Categoria**.
* **Indicadores Principais (KPIs):** cinco cartões alinhados horizontalmente logo abaixo dos filtros exibindo **Total de Chamados** (`2,0 Mil`), **Chamados Abertos** (`260`), **Chamados Fechados** (`2 Mil`), **% Chamados Abertos** (`13,0%`) e **Chamados Dentro do SLA** (`1,23 Mil`).
* **Evolução Temporal e Unidades:** gráfico de área para acompanhar a evolução de chamados abertos e fechados ao longo do tempo e gráfico de rosca com a distribuição por unidade (**Cuiabá**, **Várzea Grande** e **Rondonópolis**).
* **Categoria, Prioridade e Técnicos:** gráfico de barras empilhadas por categoria (**Active Directory**, **Software**, **Hardware** e **Rede**) e prioridade, combinado com a visualização de desempenho por técnico (**Camila Rocha**, **Lucas Almeida**, **Mariana Souza** e **Rafael Costa**).

## Principais Métricas e Análises

* **Volume e Resolução:** monitorização do total de chamados registados frente ao volume encerrado e em aberto.
* **Nível de Serviço (SLA):** acompanhamento do volume de atendimentos atendidos dentro do SLA.
* **Gargalos Operacionais:** cruzamento entre categorias técnicas, níveis de prioridade e unidades para identificar onde se concentram os maiores volumes e alertas.
* **Desempenho por Técnico:** comparação direta entre chamados fechados, chamados abertos e percentual de cumprimento de SLA por profissional.

## Ferramentas e Tecnologias

* **Power BI Desktop** (modelagem de dados, medidas DAX, formatação visual e interatividade)
* **Git e GitHub** (versionamento e documentação do portfólio)

## Estrutura do Repositório


```text
├── data/
├── docs/
│   └── painel-chamados.png
├── scripts/
├── dashboard-helpdesk.pbix
└── README.md
```
Autor
Hélio Matheus Lemes da Cunha — Estudante de Engenharia de Software (UNIVAG), com foco em Suporte Técnico (Help Desk / Service Desk), Infraestrutura de TI, Redes, Cibersegurança e Análise de Dados.
GitHub: github.com/HMatheusldc
