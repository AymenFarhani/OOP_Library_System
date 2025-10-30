from database.connection import DatabaseConnection

class DatabaseInitializer:
    """Responsible for creating necessary database tables if they don't exist."""

    def __init__(self, db_config: dict):
        self.db_config = db_config

    def create_books_table(self):
        """Create the 'books' table if it doesn't already exist."""
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            author VARCHAR(255),
            year INT
        );
        """
        with DatabaseConnection(**self.db_config) as cursor:
            cursor.execute(create_table_sql)
        print("✅ Table 'books' ensured in database.")

    def initialize_all(self):
        """Create all required tables for the application."""
        self.create_books_table()
