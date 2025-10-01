import requests
import json
import logging
import os
from src.config import API_KEY, API_URL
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


def extract_data():
    logger.info("Extraindo dados da API de câmbio")
    
    try:
        response = requests.get(f"{API_URL}{API_KEY}/latest/USD")
        response.raise_for_status()
        data = response.json()
        logger.info(f"Dados obtidos com sucesso ({len(data.get('conversion_rates', {}))} moedas)")
        return data
    except requests.exceptions.RequestException as e:
        logger.error(f"Falha na requisição da API: {e}")
        raise
    except json.JSONDecodeError as e:
        logger.error(f"Erro ao processar resposta JSON: {e}")
        raise


def save_raw_data(payload):
    date = datetime.now().strftime("%Y-%m-%d")
    filename = f'data/raw/{date}.json'
    
    try:
        payload["created_at"] = datetime.now().isoformat()
        
        with open(filename, "x", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=4)
        
        logger.info(f"Dados salvos: {filename}")
        
    except FileExistsError:
        logger.info(f"Arquivo já existe: {filename}")
    except Exception as e:
        logger.error(f"Erro ao salvar dados: {e}")
        raise

