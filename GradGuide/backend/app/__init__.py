import mysql.connector
from mysql.connector import Error
from config import Config

class Database:
    """Database connection handler"""
    
    def __init__(self):
        self.connection = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=Config.MYSQL_HOST,
                user=Config.MYSQL_USER,
                password=Config.MYSQL_PASSWORD,
                database=Config.MYSQL_DATABASE,
                port=Config.MYSQL_PORT
            )
            if self.connection.is_connected():
                print("Database connection established")
            return self.connection
        except Error as e:
            if e.errno == 1049:
                # Database does not exist; create it and reconnect.
                try:
                    temp_conn = mysql.connector.connect(
                        host=Config.MYSQL_HOST,
                        user=Config.MYSQL_USER,
                        password=Config.MYSQL_PASSWORD,
                        port=Config.MYSQL_PORT
                    )
                    temp_cursor = temp_conn.cursor()
                    temp_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DATABASE}")
                    temp_conn.commit()
                    temp_cursor.close()
                    temp_conn.close()
                    print(f"Created database {Config.MYSQL_DATABASE}")
                    return self.connect()
                except Error as create_error:
                    print(f"Error creating database: {create_error}")
                    return None
            print(f"Error while connecting to MySQL: {e}")
            return None
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed")
    
    def execute_query(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE queries"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error executing query: {e}")
            self.connection.rollback()
            return None
    
    def fetch_one(self, query, params=None):
        """Fetch single row"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchone()
        except Error as e:
            print(f"Error fetching data: {e}")
            return None
    
    def fetch_all(self, query, params=None):
        """Fetch all rows"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching data: {e}")
            return None

# Global database instance
db = Database()
