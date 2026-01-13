from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from ..core.config import settings

url = settings.database_url or "sqlite:///./app.db"
sqlite_args = {"check_same_thread": False} if "sqlite" in url else {}
engine = create_engine(url, connect_args=sqlite_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

