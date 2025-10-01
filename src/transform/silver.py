import json
import pandas as pd
import os
import logging
from datetime import datetime

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))

file_handler = logging.FileHandler('logs/errors.log')
file_handler.setLevel(logging.ERROR)
file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))

logger.addHandler(console_handler)
logger.addHandler(file_handler)

target_countries = {
    "Germany": "EUR",  # Alemanha
    "France": "EUR",  # França
    "Italy": "EUR",  # Itália
    "South Africa": "ZAR",  # África do Sul
    "Saudi Arabia": "SAR",  # Arábia Saudita
    "Argentina": "ARS",  # Argentina
    "Australia": "AUD",  # Austrália
    "Brazil": "BRL",  # Brasil
    "Canada": "CAD",  # Canadá
    "China": "CNY",  # China
    "South Korea": "KRW",  # Coreia do Sul
    "United States": "USD",  # Estados Unidos
    "India": "INR",  # Índia
    "Indonesia": "IDR",  # Indonésia
    "Japan": "JPY",  # Japão
    "Mexico": "MXN",  # México
    "United Kingdom": "GBP",  # Reino Unido
    "Russia": "RUB",  # Rússia
    "Turkey": "TRY",  # Turquia
}


def delete_duplicated(payload):
    return payload.drop_duplicates(subset=["currency"], keep="first")


def delete_negative(payload, rate_column="conversion_rate"):
    return payload[payload[rate_column] >= 0]

def delete_empty(payload):
    return payload.dropna(subset=['currency']).query('currency.str.strip() != ""')

def filter_country():
    try:
        all_files = [f for f in os.listdir("data/raw") if f.endswith(".json")]
        if not all_files:
            logger.error("Nenhum arquivo de dados encontrado em data/raw")
            return None
            
        recent_file = max(all_files).replace(".json", "")
        logger.info(f"Processando arquivo: {recent_file}.json")

        with open(f"data/raw/{recent_file}.json", "r") as file:
            data = json.load(file)
    except Exception as e:
        logger.error(f"Erro ao carregar dados: {e}")
        raise

    df = pd.DataFrame(
        list(data["conversion_rates"].items()), columns=["currency", "conversion_rate"]
    )

    df_clean_single = delete_duplicated(df)

    df_clean = delete_negative(df_clean_single)

    df_filtered = df_clean[
        df_clean["currency"].isin(list(set(target_countries.values())))
    ]
    
    df_filtered["conversion_rate"] = df_filtered["conversion_rate"].round(2)
    
    return df_filtered


def diff_currency_rate():
    from datetime import datetime, timedelta
    
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    if not os.path.exists(f"data/raw/{today}.json"):
        logger.error(f"Arquivo de hoje não encontrado: {today}.json")
        return None

    with open(f"data/raw/{today}.json", "r") as file:
        current_data = json.load(file)

    current_df = pd.DataFrame(
        list(current_data["conversion_rates"].items()),
        columns=["currency", "current_rate"],
    )
    current_df = delete_duplicated(current_df)
    current_df = delete_negative(current_df, "current_rate")

    if not os.path.exists(f"data/raw/{yesterday}.json"):
        logger.info("Dados de ontem não disponíveis")
        current_df["previous_rate"] = "Data not found"
        current_df["rate_difference"] = "Data not found"
        current_df["percentage_change"] = "Data not found"
    else:
        with open(f"data/raw/{yesterday}.json", "r") as file:
            previous_data = json.load(file)

        previous_df = pd.DataFrame(
            list(previous_data["conversion_rates"].items()),
            columns=["currency", "previous_rate"],
        )

        current_df = pd.merge(current_df, previous_df, on="currency")
        current_df["rate_difference"] = (
            current_df["current_rate"] - current_df["previous_rate"]
        ).round(4)
        current_df["percentage_change"] = (
            (current_df["current_rate"] - current_df["previous_rate"])
            / current_df["previous_rate"]
            * 100
        ).round(2)

    df_filtered = current_df[
        current_df["currency"].isin(list(set(target_countries.values())))
    ]

    return df_filtered[
        [
            "currency",
            "current_rate",
            "previous_rate",
            "rate_difference",
            "percentage_change",
        ]
    ]


def save_silver_data(payload):
    if payload is None:
        logger.error("Nenhum dado para salvar")
        return

    try:
        os.makedirs("data/silver", exist_ok=True)
        today = datetime.now().strftime("%Y-%m-%d")
        filename = f"data/silver/{today}.csv"
        
        payload.to_csv(filename, index=False)
        logger.info(f"Dados salvos: {filename} ({len(payload)} registros)")
    except Exception as e:
        logger.error(f"Erro ao salvar dados: {e}")
        raise

