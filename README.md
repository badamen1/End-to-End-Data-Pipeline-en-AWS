# End-to-End Data Pipeline en AWS

Pipeline de Ingeniería de Datos utilizando arquitectura **Data Lake** en AWS con:

* Amazon S3
* AWS Glue
* Amazon Athena
* Python + boto3
* Parquet

---

# Descripción

Proyecto end-to-end siguiendo un enfoque moderno de Data Engineering:

* ELT (Extract, Load, Transform)
* Arquitectura serverless
* Optimización de costos con Parquet

Flujo del pipeline:

```text
Local Dataset
      ↓
Python + boto3
      ↓
S3 raw/
      ↓
AWS Glue
      ↓
Athena SQL
      ↓
Parquet → processed/
```

---

# Estructura del Data Lake

```text
s3://tu-datalake/

├── raw/
├── processed/
└── analytics/
```

---

# Tecnologías

* Python
* boto3
* AWS S3
* AWS Glue
* AWS Athena
* AWS IAM
* Parquet

---

# Ingesta con Python

```python
import boto3

s3 = boto3.client('s3')

s3.upload_file(
    'data/orders.csv',
    'tu-datalake',
    'raw/ecommerce/orders/orders.csv'
)
```

---

# Bucket S3

![S3 Bucket](./images/s3-bucket-structure.png)

---

# AWS Glue Catalog

![Glue Catalog](./images/glue-catalog-table.png)

---

# Athena Query

```sql
SELECT *
FROM ecommerce_db.orders
LIMIT 10;
```

![Athena Query](./images/athena-query-results.png)

---

# Conversión a Parquet

```sql
CREATE TABLE ecommerce_db.orders_parquet
WITH (
    format = 'PARQUET',
    external_location = 's3://tu-datalake/processed/ecommerce/orders/'
) AS

SELECT *
FROM ecommerce_db.orders;
```

---

# Beneficios de Parquet

* Menor costo en Athena
* Queries más rápidas
* Mejor compresión
* Lectura por columnas

---

# Conceptos Aplicados

* Data Lake
* ELT Pipelines
* Cost Optimization
* Metadata Management
* Layered Architecture
* Serverless Analytics

---

# Resultados

* Bucket S3 estructurado
* Glue Catalog funcionando
* Queries SQL funcionando
* Conversión exitosa a Parquet

---

# Mejoras Futuras

* Particionamiento
* ETL con Pandas
* Airflow
* Terraform
* Data Quality Checks

---

# 👨‍💻 Autor

## Bayron Mena

Ingeniería de Sistemas | Data Engineering
