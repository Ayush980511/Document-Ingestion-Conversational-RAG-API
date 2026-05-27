from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from sqlalchemy.orm import Session

from app.services.parser_service import (
    ParserService
)

from app.services.chunking_service import (
    ChunkingService,
    ChunkStrategy
)

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_service import (
    VectorService
)

from app.db.database import SessionLocal

from app.db.models import Document


router = APIRouter()

parser_service = ParserService()

chunking_service = ChunkingService()

embedding_service = EmbeddingService()

vector_service = VectorService()


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    strategy: ChunkStrategy = ChunkStrategy.FIXED
) -> dict:

    extracted_text = await parser_service.extract_text(file)

    chunks = chunking_service.chunk_text(
        extracted_text,
        strategy
    )

    embeddings = embedding_service.generate_embeddings(
        chunks
    )

    vector_service.store_embeddings(
        chunks,
        embeddings
    )

    db: Session = SessionLocal()

    document = Document(
        filename=file.filename,
        file_type=file.content_type,
        chunk_strategy=strategy.value,
        total_chunks=len(chunks)
    )

    db.add(document)

    db.commit()

    db.refresh(document)

    db.close()

    return {
        "document_id": document.id,
        "filename": file.filename,
        "strategy": strategy,
        "total_chunks": len(chunks),
        "message": "Document uploaded successfully"
    }