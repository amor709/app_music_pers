class Config:
    DEBUG = False
    TESTING = False
    SECRET_KEY = "clave_alex"


class DevelepmentConfig(Config):
    DEBUG = True
    SECRET_KEY = "clave_dev"

class ProductionConfig(Config):
    SECRET_KEY = "clave_produccion"

class TestingConfig(Config):
    TESTING = True
    DEBUG = True
