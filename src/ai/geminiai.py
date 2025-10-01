import pandas as pd
import google.generativeai as genai
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Configurar Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-pro")


def get_latest_gold_file():
    gold_dir = Path("../../data/gold")
    files = list(gold_dir.glob("*.parquet"))
    return max(files, key=os.path.getctime) if files else None


def analyze_currency_data():

    latest_file = get_latest_gold_file()
    if not latest_file:
        print("Nenhum arquivo encontrado na camada gold")
        return

    df = pd.read_parquet(latest_file)

    data_text = df.to_string()

    prompt = f"""
    Analise os dados de cotação de moedas e faça um resumo em português:
    
    {data_text}
    
    Forneça:
    1. Resumo das principais variações
    2. Moedas com maior alta e queda
    3. Análise geral do mercado
    
    """

    try:
        response = model.generate_content(prompt)
        print(response.text)
    except Exception as e:
        print(f"Erro: {e}")


analyze_currency_data()
