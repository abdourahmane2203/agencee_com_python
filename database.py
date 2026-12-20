import os
import mysql.connector as mysql

def connect_db():
    return mysql.connect(
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ['DB_PASSWORD'],
        host=os.environ.get('DB_HOST', 'localhost'),
        database='agence'
    )