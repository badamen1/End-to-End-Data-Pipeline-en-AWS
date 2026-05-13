import os
import logging
import boto3


# =========================================
# CONFIGURAR LOGGING
# =========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# =========================================
# CONFIGURACIÓN
# =========================================

BUCKET_NAME = "bayron-mena-data-lake-2026" # Reemplaza con el nombre de tu bucket

S3_KEY = "raw/ecommerce/orders/orders.csv"


# =========================================
# CONSTRUIR RUTA DEL ARCHIVO
# =========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)

FILE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "orders.csv"
)


# =========================================
# CLIENTE S3
# =========================================

s3 = boto3.client("s3")


# =========================================
# SUBIR ARCHIVO A S3
# =========================================

try:

    logger.info(
        "Iniciando subida del archivo a S3..."
    )

    s3.upload_file(
        FILE_PATH,
        BUCKET_NAME,
        S3_KEY
    )

    logger.info(
        f"Archivo subido correctamente a s3://{BUCKET_NAME}/{S3_KEY}"
    )

except Exception as e:

    logger.error(
        f"Error al subir archivo: {e}"
    )