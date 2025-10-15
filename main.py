import mysql.connector
import time

nodes = [
    {"host": "127.0.0.1", "port": 3307},
    {"host": "127.0.0.1", "port": 3308},
    {"host": "127.0.0.1", "port": 3309},
]

def connect(node):
    return mysql.connector.connect(
        host=node["host"],
        port=node["port"],
        user="root",
        password="rootpass",
        database="testdb"
    )

# Insert data ke node pertama
conn = connect(nodes[0])
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS test_table (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50))")
cursor.execute("INSERT INTO test_table (name) VALUES ('Alice')")
conn.commit()
cursor.close()
conn.close()

# Tunggu beberapa detik agar replikasi terjadi
time.sleep(5)

# Cek data di semua node
for i, node in enumerate(nodes, start=1):
    conn = connect(node)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM test_table")
    rows = cursor.fetchall()
    print(f"Data di node {i}: {rows}")
    cursor.close()
    conn.close()

# Connect ProxySQL 
conn = mysql.connector.connect(
    host="127.0.0.1",
    port=6033,  # ProxySQL port
    user="root",
    password="rootpass",
    database="testdb"
)