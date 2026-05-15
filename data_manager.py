import psycopg2

DB_CONFIG = {
    "dbname": "authdb",
    "user": "postgres",
    "password": "123",
    "host": "localhost",
    "port": "5432"
}

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

def get_user_by_username(username):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, username, password FROM users WHERE username = %s", (username,))
    user = cur.fetchone()
    
    cur.close()
    conn.close()
    return user

def create_user(user_id, username, hashed_password):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (id, username, password) VALUES (%s, %s, %s)",
        (user_id, username, hashed_password)
    )
    conn.commit()
    
    cur.close()
    conn.close()

def get_user_by_id(user_id):
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT id, username FROM users WHERE id = %s", (user_id,))
    user = cur.fetchone()
    
    cur.close()
    conn.close()
    return user