# 📊 CSV ETL Pipeline (Python)

Este projeto demonstra a construção de um *pipeline ETL (Extract, Transform, Load)* simples utilizando *Python e Pandas*, com foco em limpeza, padronização e organização de dados provenientes de arquivos CSV.

O objetivo é simular um cenário real de dados "problemáticos" e aplicar boas práticas de engenharia de dados em pequena escala.

---

## 🚀 Funcionalidades do Pipeline

### 🔹 Extract
- Leitura de arquivos CSV a partir do diretório data/raw
- Uso de pathlib para garantir compatibilidade entre sistemas operacionais

### 🔹 Transform
- Padronização dos nomes das colunas:
  - remoção de espaços extras
  - conversão para letras minúsculas
  - substituição de espaços por _
- Remoção de linhas totalmente vazias
- Padronização de datas com formatos diferentes:
  - Ex.: 6/16/16, January 4 1965, 12/1/93
- Conversão das datas para o padrão ISO: YYYY-MM-DD
- Tratamento de valores nulos (NaN), substituindo por: "SEM_INFORMACAO"
### 🔹 Load
- Escrita do arquivo tratado no diretório data/processed
- Exportação para CSV limpo e padronizado

---

## 📁 Estrutura do Projeto

```text
etl-csv-pipeline/
│
├── data/
│   ├── raw/              # Arquivos CSV de entrada
│   └── processed/        # Arquivos CSV tratados
│
├── src/
│   └── etl_pipeline.py   # Script principal do ETL
│
├── .gitignore
├── README.md
└── requirements.txt