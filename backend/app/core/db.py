from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app import crud
from app.core.config import settings
from app.models import Base, User, UserCreate

engine = create_engine(str(settings.SQLALCHEMY_DATABASE_URI))
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Make sure all SQLAlchemy models are imported (app.models) before initializing DB
# This ensures that all relationships are properly registered


def init_db(session: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, uncomment the lines below
    # Base.metadata.create_all(engine)

    user = session.query(User).filter(User.email == settings.FIRST_SUPERUSER).first()
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
        )
        user = crud.create_user(session=session, user_create=user_in)

