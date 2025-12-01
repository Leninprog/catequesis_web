import pyodbc

def get_connection():
    server = r"DESKTOP-0T6NDS3"
    database = "sistema_catequesis"
    username = "catequesis_user"
    password = "Catequesis123*"

    conn_str = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password};"
        "TrustServerCertificate=yes;"
    )
    return pyodbc.connect(conn_str)
