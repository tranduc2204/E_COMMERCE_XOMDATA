from sqlalchemy import create_engine, text

CONNECTION_STRING = "mssql+pymssql://trandc3015:YWrDSI#i3XE58o@45.124.94.158:1433/xomdata_dataset"

def list_schemas():
    print("=" * 50)
    print("Listing SQL Server Schemas")
    print("=" * 50)

    try:
        engine = create_engine(CONNECTION_STRING)
        with engine.connect() as conn:
            # List all schemas
            schemas = conn.execute(text("SELECT name FROM sys.schemas ORDER BY name")).fetchall()
            print("Available schemas:")
            for schema in schemas:
                print(f"  - {schema[0]}")

            # List tables in each schema
            print("\nTables by schema:")
            for schema in schemas:
                schema_name = schema[0]
                tables = conn.execute(
                    text("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA = :schema AND TABLE_TYPE='BASE TABLE'"),
                    {"schema": schema_name}
                ).fetchall()
                if tables:
                    print(f"\n  Schema '{schema_name}':")
                    for table in tables:
                        print(f"    - {table[0]}")

            return True
    except Exception as e:
        print(f"FAILED: {e}")
        return False

if __name__ == "__main__":
    list_schemas()
