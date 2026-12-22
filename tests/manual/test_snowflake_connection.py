from ingestion.snowflake_connection import get_snowflake_connection

connection = get_snowflake_connection()

print("Snowflake connection successful!")

connection.close()