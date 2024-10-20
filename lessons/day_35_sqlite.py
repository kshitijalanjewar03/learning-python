# SQLite
import sqlite3
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE users (name text, age integer)")
cursor.execute("INSERT INTO users VALUES ('Kshitija', 23)")
conn.commit()
res = cursor.execute("SELECT * FROM users").fetchall()
print("Users:", res)
conn.close()

# Refactored for better style compliance (PEP 8)

# Refactored for better style compliance (PEP 8)

# Refactored for better style compliance (PEP 8)

# Refactored for better style compliance (PEP 8)
