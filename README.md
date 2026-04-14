# Cloud Data Platform: End-to-End com FinOps & Observabilidade

![Data Platform Architecture](./docs/architecture.png)

## 🚀 Visão Geral do Projeto

Este projeto demonstra a construção de uma **Plataforma de Dados em Nuvem de ponta a ponta**, projetada para ingestão, processamento, validação e armazenamento de dados de forma escalável, resiliente e otimizada para custos (FinOps), com foco em observabilidade. É uma solução robusta que simula um ambiente de dados de nível empresarial, ideal para Engenheiros de Dados que buscam demonstrar proficiência em arquiteturas modernas de dados.

**Objetivo:** Criar um portfólio técnico que impressione recrutadores, mostrando não apenas o domínio de ferramentas, mas a compreensão de princípios de arquitetura, qualidade de dados, otimização de custos e operações (DataOps).

## ✨ Funcionalidades e Destaques Técnicos

-   **Ingestão de Dados Híbrida:**
    -   **Batch:** Coleta de dados de APIs REST (simulado com JSONPlaceholder) com tratamento de erros e retries.
    -   **Streaming (Conceitual):** Arquitetura preparada para ingestão via Webhooks ou Kafka/Kinesis (não implementado neste MVP, mas com pontos de extensão claros).
-   **Processamento Escalável com Apache Spark:**
    -   Transformações de dados em larga escala usando PySpark.
    -   Otimizações de performance (particionamento, Z-Ordering conceitual).
-   **Arquitetura Lakehouse com Delta Lake:**
    -   Armazenamento de dados em formato Delta Lake para garantir transações ACID, schema evolution e time travel.
    -   Camadas Bronze (Landing), Silver (Processado) e Gold (Consumo).
-   **Qualidade de Dados (Data Contracts):**
    -   Validação rigorosa de dados usando **Great Expectations** para garantir a integridade e conformidade dos dados em cada etapa do pipeline.
    -   Definição de expectativas de esquema, valores e integridade.
-   **Observabilidade e Monitoramento:**
    -   Logging estruturado em todas as etapas do pipeline.
    -   Geração de métricas de execução e qualidade de dados (volume, latência, falhas).
    -   Preparado para integração com ferramentas como Grafana/Prometheus ou Datadog.
-   **FinOps (Otimização de Custos):**
    -   Uso de IaC para provisionamento eficiente de recursos.
    -   Escolha de tecnologias que permitem escalabilidade elástica e pagamento por uso.
    -   Monitoramento de custos (conceitual) via tags de recursos na AWS.
-   **Infraestrutura como Código (IaC) com Terraform:**
    -   Provisionamento automatizado de recursos na AWS (S3 para Data Lake, IAM Roles, Glue Catalog).
    -   Ambiente reproduzível e versionado.
-   **CI/CD com GitHub Actions:**
    -   Pipeline de Integração Contínua para linting de código (Flake8) e validação de Terraform.
    -   Garante a qualidade do código e da infraestrutura antes do deploy.

## 🛠️ Tecnologias Utilizadas

| Categoria           | Tecnologia           | Descrição                                                              |
| :------------------ | :------------------- | :--------------------------------------------------------------------- |
| **Linguagem**       | Python               | Principal linguagem para desenvolvimento de pipelines e scripts.        |
| **Orquestração**    | Apache Airflow (Conceitual) | Orquestração de workflows complexos (não implementado neste MVP).       |
| **Processamento**   | Apache Spark (PySpark) | Processamento distribuído de dados em larga escala.                    |
| **Data Lakehouse**  | Delta Lake           | Formato de armazenamento para Data Lakes com capacidades ACID.         |
| **Qualidade Dados** | Great Expectations   | Framework para validação de dados e criação de Data Contracts.         |
| **Cloud Provider**  | AWS                  | Serviços de nuvem para infraestrutura (S3, Glue, IAM).                |
| **Infraestrutura**  | Terraform            | Ferramenta de Infraestrutura como Código para provisionamento.         |
| **CI/CD**           | GitHub Actions       | Automação de testes, linting e validação de infraestrutura.            |
| **Monitoramento**   | Logging (Python)     | Coleta de logs para observabilidade (extensível a ELK/Datadog).        |

## 🏗️ Arquitetura do Projeto

O projeto segue uma arquitetura de Data Lakehouse em nuvem, com camadas bem definidas para garantir a qualidade e governança dos dados:

1.  **Landing Zone (Bronze):** Dados brutos, inalterados, diretamente da fonte (S3).
2.  **Processed Zone (Silver):** Dados limpos, transformados e enriquecidos, armazenados em Delta Lake (S3).
3.  **Curated Zone (Gold):** Dados agregados e modelados para consumo por BI, Machine Learning e aplicações (S3/Delta Lake).

### Fluxo de Dados:

1.  **Ingestão:** `api_ingestor.py` coleta dados de APIs e os armazena na Landing Zone (S3).
2.  **Processamento:** `spark_processor.py` lê da Landing Zone, aplica transformações e salva na Processed Zone (S3/Delta Lake).
3.  **Qualidade:** `data_validator.py` executa validações de qualidade de dados em diferentes estágios do pipeline.

## 🚀 Como Rodar o Projeto (Localmente)

### Pré-requisitos

-   Python 3.8+
-   Java 8+
-   Docker (opcional, para ambiente isolado)
-   `pip`
-   `terraform` CLI
-   Credenciais AWS configuradas (para deploy na nuvem)

### 1. Clonar o Repositório

```bash
git clone https://github.com/brunobapa/cloud-data-platform.git
cd cloud-data-platform
```

### 2. Configurar Ambiente Python

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows
pip install -r requirements.txt # (Criar este arquivo)
```

### 3. Executar Ingestão de Dados

```bash
python src/ingestion/api_ingestor.py
```

Isso irá baixar dados de uma API de exemplo e salvá-los em `/tmp/landing_zone/posts`.

### 4. Executar Processamento Spark

Para rodar o Spark localmente, você precisará ter o Spark instalado ou usar um ambiente Docker. Para simplificar, o `spark_processor.py` pode ser executado com `spark-submit` se o Spark estiver configurado:

```bash
# Exemplo (ajuste conforme sua instalação Spark)
spark-submit --packages io.delta:delta-core_2.12:1.0.0 --conf "spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension" --conf "spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog" src/processing/spark_processor.py
```

### 5. Executar Validação de Qualidade de Dados

```bash
python src/quality/data_validator.py
```

### 6. Provisionar Infraestrutura com Terraform (AWS)

**Atenção:** Certifique-se de ter as credenciais AWS configuradas e permissões adequadas.

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

## 📈 FinOps & Observabilidade

Este projeto incorpora princípios de FinOps e Observabilidade desde o design:

-   **FinOps:**
    -   **IaC (Terraform):** Garante que os recursos são provisionados de forma consistente e otimizada, evitando desperdício.
    -   **Recursos Serverless/Elásticos:** A arquitetura com S3 e Spark (em um ambiente real, Glue/EMR Serverless) permite escalabilidade automática e pagamento por uso, minimizando custos fixos.
    -   **Tagging:** Todos os recursos provisionados via Terraform podem ser taggeados para rastreamento de custos e alocação a projetos/equipes específicas.
-   **Observabilidade:**
    -   **Logging:** Todos os scripts Python incluem logging detalhado, essencial para depuração e monitoramento da saúde do pipeline.
    -   **Métricas:** A estrutura permite a fácil extração de métricas de performance (tempo de execução, volume de dados processados) e qualidade (taxa de sucesso de validações).
    -   **Alertas:** Com a integração a ferramentas de monitoramento, é possível configurar alertas para falhas de pipeline ou desvios na qualidade dos dados.

## 🤝 Contribuição

Sinta-se à vontade para abrir issues, sugerir melhorias ou enviar Pull Requests. Toda contribuição é bem-vinda!

## 📄 Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

**Desenvolvido por Manus AI**
