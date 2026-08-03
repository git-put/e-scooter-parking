import os
from sqlalchemy import create_engine, text

def setup_db(logger):

    ENGINE_ENV = os.getenv("ENGINE_ENV")

    # -------------------------------------------------------------------
    # Build Connection String based on Target Platform Environment
    # -------------------------------------------------------------------

    if ENGINE_ENV == "GCP":
        # Google Cloud Run / Cloud Functions (Unix Socket via Cloud SQL Proxy)
        # GCP injected variable for the socket target
        INSTANCE_CONNECTION_NAME = os.getenv("INSTANCE_CONNECTION_NAME")
        socket_path = f"/cloudsql/{INSTANCE_CONNECTION_NAME}"
        
        DB_NAME = os.getenv("MYSQL_GCP_DB_NAME")
        DB_USER = os.getenv("MYSQL_GCP_DB_USER")
        DB_PASS = os.getenv("MYSQL_GCP_DB_PASSWORD")

        conn_str = (
            f"mysql+pymysql://{DB_USER}:{DB_PASS}@/{DB_NAME}"
            f"?unix_socket={socket_path}"
        )

    elif ENGINE_ENV == "AWS":
        # AWS RDS / EC2 / ECS (Standard TCP over private VPC)
        DB_HOST = os.getenv("DB_HOST")  # e.g., your-db.xxxx.us-east-1.rds.amazonaws.com
        DB_PORT = os.getenv("DB_PORT", "3306")

        DB_NAME = os.getenv("MYSQL_AWS_DB_NAME")
        DB_USER = os.getenv("MYSQL_AWS_DB_USER")
        DB_PASS = os.getenv("MYSQL_AWS_DB_PASSWORD")
        
        conn_str = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

    elif ENGINE_ENV == "LOCAL":
        # Default: LOCAL Development (TCP/IP to local MySQL)
        DB_HOST = os.getenv("MYSQL_LOCAL_DB_HOST")
        DB_PORT = os.getenv("MYSQL_LOCAL_DB_PORT")
        DB_NAME = os.getenv("MYSQL_LOCAL_DB_NAME")
        DB_USER = os.getenv("MYSQL_LOCAL_DB_USER")
        DB_PASS = os.getenv("MYSQL_LOCAL_DB_PASSWORD")
        DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
        DB_PORT = os.getenv("DB_PORT", "3306")
        
        conn_str = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        
    # Create Database Engine & Test Connection
    engine = create_engine(conn_str)

    with engine.connect() as conn:
        result = conn.execute(text("SELECT 123"))
        logger.info(f"Successfully connected to '{DB_NAME}' on {ENGINE_ENV} environment.")

    return
