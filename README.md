# Painel de Chamados — Análise Operacional de Helpdesk (Power BI)

<<<<<<< HEAD
Dashboard desenvolvido no Power BI Desktop para acompanhar chamados de suporte técnico de TI: volume de atendimentos, status, cumprimento de SLA, distribuição por unidade, categoria e prioridade, e desempenho da equipe técnica.

> Os dados são simulados, criados para fins de estudo e portfólio.
=======
Dashboard analítico desenvolvido no Power BI Desktop com dados simulados/fictícios para fins de estudo e portfólio, focado no acompanhamento operacional de chamados de suporte técnico de TI — cobrindo volume de atendimentos, status (Aberto e Fechado), cumprimento de SLA, distribuição por unidade, categoria, prioridade e desempenho da equipa técnica.
>>>>>>> beae1c09d4ce8af21d60e95dea755d949427e598

![Painel de Chamados](docs/painel-chamados.png)

## Visão geral

O relatório é organizado em quatro faixas, para facilitar a leitura:

* **Cabeçalho e filtros:** título e filtros de Status, Unidade, Prioridade e Categoria.
* **Indicadores principais:** Total de Chamados (2.000), Chamados Abertos (260), Chamados Fechados (1.740), % Chamados Abertos (13,0%) e % Dentro do SLA (70,5%).
* **Evolução e unidades:** gráfico de área com chamados abertos e fechados por mês (pelo mês de abertura) e gráfico de pizza por unidade (Cuiabá, Várzea Grande e Rondonópolis).
* **Categorias e técnicos:** barras empilhadas por categoria e prioridade, e desempenho por técnico (chamados fechados, abertos e cumprimento de SLA).

## O que descobri

* **70,5%** dos chamados fechados foram resolvidos dentro do SLA (1.227 de 1.740).
* Chamados **críticos** têm o menor cumprimento de SLA (**67%**), contra **75%** dos de prioridade alta.
* **Active Directory** é a categoria com mais chamados (548).
* **Cuiabá** concentra **41%** do volume.
* O volume mensal se manteve estável, em torno de 200 chamados.

## Tratamento dos dados

A base inclui, de propósito, categorias com espaços extras, que foram removidos no Power Query.

## Ferramentas e tecnologias

* **Power BI Desktop:** Power Query, modelagem de dados, medidas DAX e visualização
* **Python (pandas):** geração da base de dados simulada
* **Git e GitHub:** versionamento e documentação

## Estrutura do repositório


```text
<<<<<<< HEAD
├── data/                  # arquivos CSV (chamados, técnicos e setores)
├── docs/
│   └── painel-chamados.png
├── scripts/
│   └── gerar_base_helpdesk.py
├── dashboard-helpdesk.pbix
└── README.md
```

## Autor

**Hélio Matheus Lemes da Cunha** — Estudante de Engenharia de Software (UNIVAG), com foco em Suporte Técnico (Help Desk / Service Desk), Infraestrutura de TI, Redes, Cibersegurança e Análise de Dados.

GitHub: [github.com/HMatheusldc](https://github.com/HMatheusldc)GitHub: [github.com/HMatheusldc](https://github.com/HMatheusldc)
=======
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
>>>>>>> beae1c09d4ce8af21d60e95dea755d949427e598
