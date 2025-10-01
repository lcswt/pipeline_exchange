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

def save_gold_data():
    today = datetime.now().strftime("%Y-%m-%d")
    silver_file = f"data/silver/{today}.csv"
    
    if not os.path.exists(silver_file):
        logger.error(f"Arquivo silver não encontrado: {silver_file}")
        return
    
    try:
        df = pd.read_csv(silver_file)
        logger.info(f"Carregados {len(df)} registros do arquivo silver")
        
        os.makedirs("data/gold", exist_ok=True)
        
        gold_file = f"data/gold/{today}.parquet"
        df.to_parquet(gold_file, index=False)
        
        logger.info(f"Dados salvos: {gold_file}")
        
    except Exception as e:
        logger.error(f"Erro no processamento gold: {e}")
        raise