import logging
import os
from src.extract.api.client import extract_data, save_raw_data
from src.transform.silver import diff_currency_rate, save_silver_data
from src.transform.gold import save_gold_data

# Configuração centralizada de logging
os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("pipeline")
logger.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(
    logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
)

file_handler = logging.FileHandler("logs/pipeline.log")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(
    logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
)

error_handler = logging.FileHandler("logs/errors.log")
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(
    logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
)

logger.addHandler(console_handler)
logger.addHandler(file_handler)
logger.addHandler(error_handler)


def main_pipeline():

    logger.info("=== Begin Pipeline ===")

    try:
        # Etapa 1: Extração (Bronze)
        logger.info("Extract")
        raw_data = extract_data()
        save_raw_data(raw_data)

        # Etapa 2: Transformação (Silver)
        logger.info("Transform (Silver)")
        silver_data = diff_currency_rate()
        save_silver_data(silver_data)

        # Etapa 3: Refinamento (Gold)
        logger.info("Load (Gold)")
        gold_file = save_gold_data()

        logger.info("=== End Pipeline ===")

    except Exception as e:
        logger.error(f"Falha no pipeline: {e}")
        raise


if __name__ == "__main__":
    main_pipeline()
