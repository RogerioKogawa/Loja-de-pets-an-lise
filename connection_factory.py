from sqlalchemy import create_engine
import pandas as pd

class ConnectionFactory:
    @staticmethod
    def get_connection():
        engine  = create_engine("mysql+pymysql://rogerio:root@localhost/produtos_vendidos")
        print("Conectado ao banco")
        return engine

