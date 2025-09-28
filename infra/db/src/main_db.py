import psycopg2
from env_db import DATABASE_NAME, DATABASE_USER, DATABASE_PASSWORD, DATABASE_HOST, DATABASE_PORT
from init_tables import initTables

def getConnection():
    conn = psycopg2.connect(
        database=DATABASE_NAME,
        user=DATABASE_USER,
        password=DATABASE_PASSWORD,
        host=DATABASE_HOST,
        port=DATABASE_PORT
    )
    cursor = conn.cursor()
    initTables(cursor, conn)
    return conn, cursor

def closeConnection(cursor, conn):
    cursor.close()
    conn.close()

getConnection()