import os

import dlt
from dlt.sources.sql_database import sql_table
from dlt.sources.incremental import incremental
from dlt.sources.credentials import ConnectionStringCredentials
from dotenv import load_dotenv


load_dotenv()

DRIVER_NAME = os.getenv('drivername')
USER_NAME = os.getenv('username')
PASSWORD = os.getenv('password')
HOST = os.getenv('host')
PORT = os.getenv('port')
DATABASE = os.getenv('database')


def load_tables():
   
    credentials = ConnectionStringCredentials(
        f"{DRIVER_NAME}://{USER_NAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
    )

    # Replace 'updated' with the actual timestamp column in your SQL Server table
    # e.g., 'modified_date', 'last_modified', 'updated_at'
    incremental_column = "updated"

    tables = [
        sql_table(credentials=credentials, table="customer", schema="e_commerce").apply_hints(
            incremental=incremental(incremental_column)
        ),
        sql_table(credentials=credentials, table="ecom_sales", schema="e_commerce").apply_hints(
            incremental=incremental(incremental_column)
        ),
        sql_table(credentials=credentials, table="product", schema="e_commerce").apply_hints(
            incremental=incremental(incremental_column)
        ),
        sql_table(credentials=credentials, table="region", schema="e_commerce").apply_hints(
            incremental=incremental(incremental_column)
        ),
    ]

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DUCKDB_PATH = os.path.join(BASE_DIR, "..", "database", "sqlserver_to_duckdb.duckdb")
    os.makedirs(os.path.dirname(DUCKDB_PATH), exist_ok=True)

    pipeline = dlt.pipeline(
        pipeline_name="sqlserver_to_duckdb",
        destination=dlt.destinations.duckdb(credentials=DUCKDB_PATH),
        dataset_name="sqlserver_data",
    )

    load_info = pipeline.run(tables, write_disposition="append")
    print(load_info)

if __name__ == '__main__':
    load_tables()
