import great_expectations as ge
import pandas as pd
import logging

# Configuração de Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataQualityValidator:
    """
    Validador de Qualidade de Dados.
    Demonstra: Data Contracts, Validação de Esquema e Integridade.
    """
    def __init__(self, df_pandas):
        self.ge_df = ge.from_pandas(df_pandas)

    def run_validations(self):
        """
        Executa um conjunto de expectativas de qualidade.
        """
        logger.info("Iniciando validações de qualidade de dados...")
        
        # 1. Validar se colunas essenciais existem
        self.ge_df.expect_column_to_exist("id")
        self.ge_df.expect_column_to_exist("userId")
        
        # 2. Validar tipos de dados e valores nulos
        self.ge_df.expect_column_values_to_not_be_null("id")
        self.ge_df.expect_column_values_to_be_of_type("id", "int")
        
        # 3. Validar regras de negócio (ex: IDs devem ser positivos)
        self.ge_df.expect_column_values_to_be_between("id", min_value=1)
        
        results = self.ge_df.validate()
        
        if results["success"]:
            logger.info("Qualidade de dados validada com sucesso!")
        else:
            logger.warning("Falha na validação de qualidade de dados. Verifique os logs.")
            
        return results

if __name__ == "__main__":
    # Simulação de dados para teste de validação
    data = {
        "id": [1, 2, 3],
        "userId": [101, 102, 103],
        "title": ["A", "B", "C"]
    }
    df = pd.DataFrame(data)
    
    VALIDATOR = DataQualityValidator(df)
    VALIDATOR.run_validations()
