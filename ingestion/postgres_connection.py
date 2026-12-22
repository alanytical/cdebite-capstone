
import psycopg2

from ingestion.credentials import get_postgres_credentials


def get_postgres_connection():
    credentials = get_postgres_credentials()

    connection = psycopg2.connect(
        host=credentials["host"],
        user=credentials["username"],
        password=credentials["password"],
        dbname=credentials["database_name"],
        port=5432,
        sslmode="require",
        connect_timeout=10
    )

    return connection
