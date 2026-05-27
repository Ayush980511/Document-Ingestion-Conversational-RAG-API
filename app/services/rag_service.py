from transformers import pipeline

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_service import (
    VectorService
)


class RAGService:

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_service: VectorService
    ) -> None:

        self.embedding_service = (
            embedding_service
        )

        self.vector_service = (
            vector_service
        )

        self.generator = pipeline(
            "text-generation",
            model="distilgpt2"
        )

    def retrieve_context(
        self,
        query: str
    ) -> str:

        query_embedding = (
            self.embedding_service
            .generate_embeddings([query])[0]
        )

        results = (
            self.vector_service.client.query_points(
                collection_name="documents",
                query=query_embedding,
                limit=3
            )
        )

        context = ""

        for point in results.points:

            context += (
                point.payload["text"]
                + "\n\n"
            )

        return context

    def build_history(
        self,
        history: list
    ) -> str:

        formatted_history = ""

        for message in history:

            formatted_history += (
                f"{message['role']}: "
                f"{message['content']}\n"
            )

        return formatted_history

    def generate_answer(
        self,
        query: str,
        history: list
    ) -> str:

        context = self.retrieve_context(
            query
        )

        history_text = self.build_history(
            history
        )

        prompt = f"""
You are a helpful AI assistant.

Previous Conversation:
{history_text}

Context:
{context}

Question:
{query}

Answer:
"""

        result = self.generator(
            prompt,
            max_new_tokens=100,
            truncation=True
        )

        generated_text = (
            result[0]["generated_text"]
        )

        answer = generated_text.replace(
            prompt,
            ""
        )

        return answer.strip()