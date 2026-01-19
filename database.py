

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-66e4e7e6de094788a9f76b5784c287bd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg0NzI5OTcsInAiOnsicm9hIjp7Im5zIjpbIjcwM2Y1MmM4LTM1NTAtNDA4My05ZmMxLTFiMWYyMjEzODgwZSJdfSwicnciOnsibnMiOlsiNzAzZjUyYzgtMzU1MC00MDgzLTlmYzEtMWIxZjIyMTM4ODBlIl19fSwicmlkIjoiN2E1M2Q0YWItMDNjZS00NTBlLTgzNzEtNzcwMWQ2ODdjODI3In0.rySvhotTfxZLyAbAsI_uI7M0CrcoBSPrPpXc1etOFf-GfBM9bMHy3eaNLEAPo6vTTROBRhH1txXFdpjLHhHdCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

