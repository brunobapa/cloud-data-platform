from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_timestamp, lit
import logging

# Configuração de Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SparkDataProcessor:
    """
    Processador de Dados usando Apache Spark.
    Demonstra: Delta Lake, Transformações, Otimização e Auditoria.
    """
    def __init__(self, app_name="CloudDataPlatform"):
        self.spark = SparkSession.builder \
            .appName(app_name) \
            .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
            .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
            .getOrCreate()

    def read_from_landing(self, path):
        logger.info(f"Lendo dados da Landing Zone: {path}")
        return self.spark.read.json(path)

    def transform_data(self, df):
        """
        Aplica transformações de negócio e limpeza.
        """
        logger.info("Iniciando transformações de dados...")
        transformed_df = df.withColumn("processed_at", current_timestamp()) \
                           .withColumn("source_system", lit("API_EXTERNAL")) \
                           .filter(col("userId").isNotNull())
        
        return transformed_df

    def write_to_silver(self, df, output_path):
        """
        Salva os dados na camada Silver usando formato Delta.
        """
        logger.info(f"Salva os dados na camada Silver (Delta): {output_path}")
        df.write.format("delta") \
            .mode("overwrite") \
            .option("overwriteSchema", "true") \
            .save(output_path)

if __name__ == "__main__":
    PROCESSOR = SparkDataProcessor()
    
    # Caminhos fictícios para demonstração de arquitetura
    LANDING_PATH = "/tmp/landing_zone/posts/*/*/*/*.json"
    SILVER_PATH = "/tmp/silver_zone/posts"
    
    try:
        raw_df = PROCESSOR.read_from_landing(LANDING_PATH)
        processed_df = PROCESSOR.transform_data(raw_df)
        PROCESSOR.write_to_silver(processed_df, SILVER_PATH)
        logger.info("Pipeline de processamento concluído com sucesso.")
    except Exception as e:
        logger.error(f"Erro no processamento Spark: {e}")
