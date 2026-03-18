

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a467bce6ed1a42049017e8897e1b1057-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MTk4OTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmZmU3LTdhMDEtNzc5OC04NzVjLWUzOTUyNzdhNzlkNyJdfSwicnciOnsibnMiOlsiMDE5Y2ZmZTctN2EwMS03Nzk4LTg3NWMtZTM5NTI3N2E3OWQ3Il19fSwicmlkIjoiYTdiOWQwNjEtMDdmNi00ZmYyLTk0NTgtM2M5NWFhNDI0NDg1In0.RZXFigL4abfMDumQ--mKFG9UtiglKRK3V7z3Kffc1TCSXoVKDF5Z8FL2Uo5YyGUOdgmn6a49OZ_rVsV9Xb98Ag",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

