import os
from contextlib import contextmanager
from importlib import import_module

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_NAME", "test")

from user_backend.__main__ import app
from user_backend.models.base import Base
from user_backend.models.user import User

user_router = import_module("user_backend.routers.user")


@pytest.fixture
def client(monkeypatch, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine)

    with session_factory.begin() as session:
        session.add_all([
            User(name="Ivan Ivanov", age=30, male=True),
            User(name="Petr Petrov", age=35, male=True),
        ])

    @contextmanager
    def test_database():
        session = session_factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    monkeypatch.setattr(user_router, "Database", test_database)
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        engine.dispose()
