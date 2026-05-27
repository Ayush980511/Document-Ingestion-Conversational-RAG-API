from app.services.parser_service import ParserService

from app.services.chunking_service import (
    ChunkingService
)

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_service import (
    VectorService
)

from app.services.rag_service import (
    RAGService
)

from app.services.chat_memory_service import (
    ChatMemoryService
)

from app.services.booking_service import (
    BookingService
)

booking_service = BookingService()

chat_memory_service = ChatMemoryService()

parser_service = ParserService()

chunking_service = ChunkingService()

embedding_service = EmbeddingService()

vector_service = VectorService()

rag_service = RAGService(
    embedding_service=embedding_service,
    vector_service=vector_service
)