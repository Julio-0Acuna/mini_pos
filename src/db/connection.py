import mysql.connector
from mysql.connector import MySQLConnection
from src.config import DB_CONFIG

def get_conn() -> MySQLConnection:
    return mysql.connector.connect(**DB_CONFIG)
