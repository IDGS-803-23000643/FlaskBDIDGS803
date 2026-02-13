from sqlalchemy import create_engine

class Config(object):
    SECRET_KEY = 'mysecretkey'
    SQLALCHEMY_COOKIE_SECURE = False
    
    class DevelopmentConfig(Config):
        DEBUG = True
        SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@localhost:3306/flaskbdidgs803'
        SQLALCHEMY_TRACK_MODIFICATIONS = False