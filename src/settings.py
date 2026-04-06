# pylint: disable=too-few-public-methods
"""Configurações para o projeto
Para passar determinadas variaveis e constantes para o sistemas
"""
import os
from dotenv import load_dotenv


class Config:
    """Configurações globais para todo o projeto"""
    load_dotenv()
    SECRET_KEY = os.getenv("SECRET_KEY")
    DATABASE_CONNECTION = os.environ.get("DATABASE_CONNECTION")

class TestingConfig(Config):
    """Ambiente de testes"""

    DEBUG = False
    TESTING = True


class ProductionConfig(Config):
    """Ambiente de produção"""

    DEBUG = False
