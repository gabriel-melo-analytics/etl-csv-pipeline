from pathlib import Path
import pandas as pd

# Configuração de caminhos base
BASE_DIR = Path(__file__).resolve().parent

def extract(file_rel_path):
    """Extrai os dados de um arquivo CSV."""
    csv_path = BASE_DIR / file_rel_path
    
    if not csv_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado em: {csv_path}")
        
    df = pd.read_csv(csv_path)
    print(f"✅ Extração: {len(df)} linhas carregadas de {file_rel_path}")
    return df

def transform(df):
    """Limpa e padroniza os dados."""
    df = df.copy()

    # 1. Padronizar nomes das colunas (remover espaços, minusculas, snake_case)
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )
    
    # 2. Remover linhas totalmente vazias
    df = df.dropna(how="all")

    # 3. Padronizar coluna de data (removido parâmetro depreciado)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["date"] = df["date"].dt.strftime("%Y-%m-%d")

    # 4. Tratar Valores Nulos
    df = df.fillna("SEM_INFORMACAO")
    
    print("✅ Transformação: Dados limpos e padronizados.")
    return df

def load(df, output_rel_path):
    """Salva os dados transformados e garante que a pasta existe."""
    output_path = BASE_DIR / output_rel_path
    
    # Garante que a pasta 'processed' exista antes de salvar
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"✅ Carga: Dados salvos com sucesso em {output_path}")

# --- Execução Principal ---
if __name__ == "__main__":
    try:
        # 1. Extração
        raw_df = extract("data/raw/sample-2.csv")

        # 2. Transformação
        transformed_df = transform(raw_df)

        # 3. Carga
        load(transformed_df, "data/processed/cleaned_sample_2.csv")

        # Exibir resultado final
        print("\n--- Preview do DataFrame Processado ---")
        print(transformed_df.head())
        
    except Exception as e:
        print(f"❌ Erro durante o processo de ETL: {e}")