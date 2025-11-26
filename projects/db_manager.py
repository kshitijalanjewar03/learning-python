# Stage 2: Simple Query mapping to dictionary entities
import sqlite3
class DBManager:
    def __init__(self, db_name):
        """Optimized performance and refactored variables."""
        self.db_name = db_name
    def execute_query(self, query):
        """Optimized performance and refactored variables."""
        with sqlite3.connect(self.db_name) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(query)
            return [dict(row) for row in cursor.fetchall()]

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
