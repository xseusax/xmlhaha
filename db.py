import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def get_env(*names, default=None):
    for name in names:
        value = os.getenv(name)
        if value:
            return value
    return default


def local_mysql_order_db_available():
    try:
        import pymysql

        connection = pymysql.connect(
            host="127.0.0.1",
            user="root",
            password="",
            port=3306,
            database="order_db",
            connect_timeout=2,
        )
        connection.close()
        return True
    except Exception:
        return False


def build_database_url():
    database_url = get_env("DATABASE_URL", "MYSQL_URL")
    if database_url:
        if database_url.startswith("mysql://"):
            return database_url.replace("mysql://", "mysql+pymysql://", 1)
        return database_url

    db_type = os.getenv("DB_TYPE", "").lower()
    mysql_host = get_env("MYSQL_HOST", "MYSQLHOST")

    if db_type == "mysql" or mysql_host:
        mysql_user = get_env("MYSQL_USER", "MYSQLUSER", default="root")
        mysql_password = get_env("MYSQL_PASSWORD", "MYSQLPASSWORD", default="")
        mysql_port = get_env("MYSQL_PORT", "MYSQLPORT", default="3306")
        mysql_db = get_env("MYSQL_DB", "MYSQLDATABASE", default="order_db")
        return (
            f"mysql+pymysql://{mysql_user}:{mysql_password}"
            f"@{mysql_host or '127.0.0.1'}:{mysql_port}/{mysql_db}"
        )

    if local_mysql_order_db_available():
        return "mysql+pymysql://root:@127.0.0.1:3306/order_db"

    return "sqlite:///order.db"

DATABASE_URL = build_database_url()

engine_kwargs = {"echo": True}

if DATABASE_URL.startswith("mysql"):
    engine_kwargs["pool_pre_ping"] = True

engine = create_engine(DATABASE_URL, **engine_kwargs)

SessionLocal = sessionmaker(bind=engine)

session = SessionLocal()

print(f"Using database: {DATABASE_URL}")
