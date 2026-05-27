from fastapi import FastAPI

from app.api.ingestion import (
    router as ingestion_router
)

from app.api.chat import (
    router as chat_router
)

from app.api.booking import (
    router as booking_router
)

from app.db.database import Base
from app.db.database import engine


Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title="RAG Backend API"
)

app.include_router(
    ingestion_router
)

app.include_router(
    chat_router
)

app.include_router(
    booking_router
)