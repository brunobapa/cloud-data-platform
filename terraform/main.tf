provider "aws" {
  region = "us-east-1"
}

# 1. S3 Buckets para as camadas do Data Lake
resource "aws_s3_bucket" "landing_zone" {
  bucket = "bapa-data-platform-landing"
  tags = {
    Environment = "Dev"
    Project     = "CloudDataPlatform"
  }
}

resource "aws_s3_bucket" "silver_zone" {
  bucket = "bapa-data-platform-silver"
}

resource "aws_s3_bucket" "gold_zone" {
  bucket = "bapa-data-platform-gold"
}

# 2. AWS Glue Catalog Database
resource "aws_glue_catalog_database" "data_catalog" {
  name = "bapa_data_catalog"
}

# 3. IAM Role para o AWS Glue / Spark Jobs
resource "aws_iam_role" "glue_role" {
  name = "bapa-glue-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "glue.amazonaws.com"
        }
      },
    ]
  })
}

# 4. Política de acesso ao S3 para a Role do Glue
resource "aws_iam_role_policy_attachment" "glue_s3_access" {
  role       = aws_iam_role.glue_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3FullAccess"
}

# Outputs para facilitar o uso
output "landing_bucket_name" {
  value = aws_s3_bucket.landing_zone.id
}

output "glue_role_arn" {
  value = aws_iam_role.glue_role.arn
}
