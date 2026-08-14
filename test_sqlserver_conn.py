from sqlalchemy import create_engine, text

CONNECTION_STRING = "mssql+pymssql://trandc3015:YWrDSI#i3XE58o@45.124.94.158:1433/xomdata_dataset"

def test_sqlserver_connection():
    print("=" * 50)
    print("Testing SQL Server Connection")
    print("=" * 50)

    try:
        engine = create_engine(CONNECTION_STRING)
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1 AS test"))
            row = result.fetchone()
            print(f"SQL Server connected: {row[0]}")

            databases = conn.execute(text("SELECT name FROM sys.databases")).fetchall()
            print(f"Databases: {[d[0] for d in databases]}")

            tables = conn.execute(text("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_TYPE='BASE TABLE'")).fetchall()
            print(f"Tables: {[t[0] for t in tables]}")

            return True
    except Exception as e:
        print(f"SQL Server FAILED: {e}")
        return False

if __name__ == "__main__":
    test_sqlserver_connection()
