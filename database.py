import sqlite3


class DatabaseConnection:

    def __init__(self, db_path: str = "gestion_cine.db"):
        self.db_path = db_path

    def get_connection(self) -> sqlite3.Connection:
        """Retorna una conexión activa con row_factory configurado."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Permite acceder a columnas por nombre
        return conn
