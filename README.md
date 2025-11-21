# imdb-reviews-pyspark

![Python](https://img.shields.io/badge/Python-3.10-blue) ![PySpark](https://img.shields.io/badge/PySpark-3.5-orange) ![Colab](https://img.shields.io/badge/Google%20Colab-Ready-yellow)

## Descrição
Projeto de exemplo que demonstra aplicação de conceitos de **Big Data** com **Apache Spark (PySpark)** para processar e analisar um dataset de reviews do IMDb. O foco principal foi executar transformações em RDDs (map/reduce) e extrair insights comparativos entre reviews negativos em inglês e português.

## Objetivos
- Processar um volume considerável de reviews em formato CSV.
- Aplicar transformações e agregações usando map/reduce (RDDs).
- Extrair insights: comparação da contagem de palavras em reviews negativos (pt vs en).

## Tecnologias
- Python
- PySpark
- Google Colab (execução sugerida)
- Pandas (apenas para apoio/visualização, é opcional e não foi utilizado no escopo desse projeto)

## Estrutura do repositório
```
imdb-reviews-pyspark/
│
├── notebooks/
│   └── imdb_reviews_pyspark.ipynb
│
├── src/
│   └── processing.py
│
├── data/
│   └── (coloque o CSV aqui para execução local)
│
└── README.md
```
 - Importante: o dataset não está incluído no repositório por boas práticas (devido ao tamanho e direitos do autor).
 - O notebook possui instruções para baixar o arquivo automaticamente.

# Como rodar (Google Colab — recomendado, mais rápido sem instalação local)

1.  Acesse diretamente no Google Colab: https://colab.research.google.com/drive/1Lu78uAmCybcYXO9wg0tPJXMiDkqfOXjD?usp=sharing
2. Certifique-se de carregar o dataset `imdb-reviews-pt-br.csv` no ambiente (o notebook contém instruções para download automático).
3. Execute as células na ordem. O notebook instala dependências (pyspark) e cria a `SparkSession` automaticamente.
4. As seções principais no notebook:
   - Download e preparação dos dados
   - Criação da SparkSession
   - Carregamento do CSV em `imdb_df`
   - Questão 1: map/reduce para soma de IDs por sentimento
   - Questão 2: map/reduce para contagem de palavras por idioma (negativos)

## Como rodar localmente (alternativa)
1. Ter Python 3.8+ e Java instalado (OpenJDK 8/11).
2. Instalar PySpark: `pip install pyspark`
3. Colocar o CSV em `data/imdb-reviews-pt-br.csv`
4. Rodar:
   ```
   python src/processing.py

   ```
   Obs.: O processamento local exige mais memória; o Google Colab é a forma recomendada.
   
   Obs.: o exemplo `__main__` no `processing.py` faz leituras básicas e imprime saídas; adapte caminhos conforme necessário.
  

## Principais funções rodando localmente | breve explicacão:
- `sum_ids_by_sentiment(imdb_df)`: aplica `map` para `(sentiment, int(id))` e `reduceByKey` para somar IDs por sentimento.
- `sum_word_counts_neg(imdb_df)`: filtra os reviews com sentimento negativo, conta palavras em `text_en` e `text_pt` via `map`, e soma os totais com `reduceByKey`.

## Resultados esperados | Observações: 
- Total de palavras nos reviews negativos em português
- Total de palavras nos reviews negativos em inglês
- Diferença entre os idiomas
- Dependendo do dataset, os números podem variar; o notebook contém códigos para exibir os totais e a diferença final.


## Créditos
Projeto desenvolvido por Stephany Marchena — atividade acadêmica da Unniter.  
Colab do projeto: https://colab.research.google.com/drive/1Lu78uAmCybcYXO9wg0tPJXMiDkqfOXjD?usp=sharing
