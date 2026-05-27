from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.db.database import Base


class Document(Base):

    __tablename__ = "documents_metadata"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    filename = Column(String)

    file_type = Column(String)

    chunk_strategy = Column(String)

    total_chunks = Column(Integer)