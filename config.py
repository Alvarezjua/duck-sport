
import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "duck-sport-dev-secret")
    SQLALCHEMY_DATABASE_URI = os.environ.get("MYSQL_URL") or "sqlite:///" + os.path.join(basedir, "instance", "duck_sport.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
