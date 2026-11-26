import sqlite3
import os
from sqlite3 import Connection

class ConnectionFactory:
    __path = os.path.normpath(os.path.join(os.path.abspath(__file__), "..", "..", "database",  "database.db"))
    __instance = None
    __conn: Connection = None
    
    def __new__(cls):
        if ConnectionFactory.__instance is None:
            ConnectionFactory.__instance = super().__new__(cls)
        return ConnectionFactory.__instance
    
    def get_connection(self) -> Connection:
        if self.__conn is None:
            try:
                self.__conn = sqlite3.connect(f'{ConnectionFactory.__path}', autocommit=False)
            except sqlite3.Error as e:
                print(f"Error connecting to database: {e}")
                return None
        return self.__conn

    def close_connection(self) -> None:
        if self.__conn:
            self.__conn.close()
            self.__conn = None
            

