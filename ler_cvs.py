import os
from pathlib import Path
import pandas as pd

# 1. Encontra e lê o arquivo CSV na pasta (cria a tabela 'df')
pasta = Path(__file__).resolve().parent
arquivo_csv = next(pasta.glob("*.csv"))
df = pd.read_csv(arquivo_csv, index_col=0, encoding="utf-8")

# 2. Limpa a quebra de linha do endereço
df["endereco"] = df["endereco"].str.replace("\n", " - ")

# --- FILTROS DO CASE ---

# Filtro 1: Idade maior que 40 anos
filtro_1 = df[df["idade"] > 40]
print("=== 1. IDADE MAIOR QUE 40 ANOS ===")
print(filtro_1[["nome", "idade", "renda"]])

# Filtro 2: Idade maior que 40 COM renda maior que 5.000
filtro_2 = df[(df["idade"] > 40) & (df["renda"] > 5000)]
print("\n=== 2. IDADE > 40 E RENDA > 5.000 ===")
print(filtro_2[["nome", "idade", "renda"]])

# Filtro 3: Idade maior que 40 COM renda maior que 15.000
filtro_3 = df[(df["idade"] > 40) & (df["renda"] > 15000)]
print("\n=== 3. IDADE > 40 E RENDA > 15.000 ===")
print(filtro_3[["nome", "idade", "renda"]])
