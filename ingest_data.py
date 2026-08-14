import os

import dlt
from dlt.sources.sql_database import sql_table
from dlt.sources.credentials import ConnectionStringCredentials
from dotenv import load_dotenv


def load_tables():
    credentials = ConnectionStringCredentials(
        "mssql+pymssql://trandc3015:YWrDSI#i3XE58o@45.124.94.158:1433/xomdata_dataset"
        #f"{os.getenv('drivername')}://{os.getenv('username')}:{os.getenv('password')}@{os.getenv('host')}:{os.getenv('port')}/{os.getenv('database')}"
    )

    tables = [
        sql_table(credentials=credentials, table="customer", schema="e_commerce"),
        sql_table(credentials=credentials, table="ecom_sales", schema="e_commerce"),
        sql_table(credentials=credentials, table="product", schema="e_commerce"),
        sql_table(credentials=credentials, table="region", schema="e_commerce"),
    ]

    pipeline = dlt.pipeline(
        pipeline_name="sqlserver_to_duckdb",
        destination="duckdb",
        dataset_name="sqlserver_data"
    )

    load_info = pipeline.run(tables)
    print(load_info)

if __name__ == '__main__':
    load_tables()
