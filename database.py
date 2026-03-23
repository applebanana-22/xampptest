import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="192.168.100.117",
            user="root",
            password="",
            database="wfh_db"
        )
        return conn
    except Exception as e:
        print(f"Database Connection Error: {e}")
        return None