from sqlalchemy import create_engine

from fraud_review_backend.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)