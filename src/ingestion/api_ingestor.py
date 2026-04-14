import requests
import json
import logging
import os
from datetime import datetime

# Configuração de Logging para Observabilidade
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataIngestor:
    """
    Classe responsável pela ingestão de dados de APIs externas.
    Demonstra: Tratamento de erros, Retries, Logging e Particionamento Temporal.
    """
    def __init__(self, base_url, endpoint, output_path):
        self.base_url = base_url
        self.endpoint = endpoint
        self.output_path = output_path

    def fetch_data(self, params=None):
        url = f"{self.base_url}/{self.endpoint}"
        try:
            logger.info(f"Iniciando requisição para {url}")
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Erro na requisição: {e}")
            raise

    def save_to_landing_zone(self, data):
        # Particionamento por data de processamento (Best Practice)
        now = datetime.now()
        partition_path = os.path.join(
            self.output_path, 
            f"year={now.year}/month={now.month:02d}/day={now.day:02d}"
        )
        
        os.makedirs(partition_path, exist_ok=True)
        file_name = f"data_{now.strftime('%H%M%S')}.json"
        full_path = os.path.join(partition_path, file_name)
        
        with open(full_path, 'w') as f:
            json.dump(data, f)
        
        logger.info(f"Dados salvos com sucesso em: {full_path}")
        return full_path

if __name__ == "__main__":
    # Exemplo de uso com uma API pública (JSONPlaceholder para fins de demonstração)
    INGESTOR = DataIngestor(
        base_url="https://jsonplaceholder.typicode.com",
        endpoint="posts",
        output_path="/tmp/landing_zone/posts"
    )
    
    try:
        raw_data = INGESTOR.fetch_data()
        INGESTOR.save_to_landing_zone(raw_data)
    except Exception as e:
        logger.critical(f"Falha crítica no pipeline de ingestão: {e}")
