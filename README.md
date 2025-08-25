# Análise e Visualização da Imigração para o Canadá (1980 - 2013)

Este projeto de Data Visualization foi desenvolvido para atuar como um Cientista de Dados de consultoria, analisando e comunicando padrões de imigração para o Canadá, com foco especial nos dados do Brasil e da América do Sul.

O objetivo é transformar dados brutos de imigração em visualizações claras e interativas, facilitando a identificação de tendências e *insights* para a tomada de decisão.

## O Projeto

O script (`immgratin_to_canada.py` ou `immgratin_to_canada.ipynb`) realiza as seguintes etapas de análise:

1.  **Preparação de Dados:** Carregamento e limpeza do dataset de imigração, com foco na extração das séries temporais de países específicos.
2.  **Análise de Imigração do Brasil:** Criação de gráficos de linha e *boxplots* para analisar o fluxo de imigrantes brasileiros ao longo dos anos.
3.  **Análise Regional:** Comparação do fluxo de imigração dos 4 maiores países da América do Sul (*subplots*).
4.  **Ranking Global:** Criação de gráficos de barras para o Top 10 países de origem da imigração.
5.  **Interatividade:** Desenvolvimento de visualizações interativas para explorar as séries temporais.

## Ferramentas e Bibliotecas Utilizadas

O projeto demonstra o domínio das principais bibliotecas de visualização e análise de dados em Python:

| Ferramenta | Uso no Projeto |
| :--- | :--- |
| **Pandas** | Manipulação e preparação dos dados, extração de séries de dados e criação de DataFrames para plotagem. |
| **Matplotlib (`pyplot`)** | **Controle e Personalização Fina:** Utilizada para criar gráficos de linha estáticos, *boxplots*, e organizar múltiplos gráficos em uma única figura (*subplots*). |
| **Seaborn (`sns`)** | **Estética Estatística:** Usada para criar gráficos de barras mais atraentes, aplicar temas de visualização e explorar paletas de cores, resultando em visualizações prontas para relatórios. |
| **Plotly Express (`px`)** | **Interatividade Dinâmica:** Implementada para criar gráficos de linha totalmente interativos, com zoom e *tooltips*, ideal para *dashboards* e compartilhamento online (salvo em HTML). |

## Como Visualizar

O script gera as seguintes visualizações-chave:

* Gráfico de linha da Imigração do Brasil.
* *Subplots* comparativos da Imigração dos 4 maiores países da América do Sul.
* Gráficos de barras para o ranking dos principais países.
* Gráfico interativo da Imigração da América do Sul (salvo como `imigracao_america_sul.html`).

## Requisitos

Para rodar o projeto, instale as seguintes bibliotecas Python:

```bash
pip install pandas matplotlib seaborn plotly
