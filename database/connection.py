import psycopg2
from psycopg2.extras import RealDictCursor


class DatabaseConnection:
    def __init__(self, host, database, user, password):
        self._config = {
            'host': host,
            'database': database,
            'user': user,
            'password': password
        }

    def __enter__(self):
        self.connection  = psycopg2.connect(**self._config)
        return self.connection.cursor(cursor_factory=RealDictCursor)

    def __exit__(self, exc_type, exc_val, traceback):
        if self.connection :
            if exc_type is None:
                self.connection.commit()
            else:
                self.connection.rollback()
            self.connection.close()