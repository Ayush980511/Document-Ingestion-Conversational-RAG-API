from qdrant_client import QdrantClient

from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)


class VectorService:

    def __init__(self) -> None:

        self.client = QdrantClient(":memory:")

        self.collection_name = "documents"

        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

    def store_embeddings(
        self,
        chunks: list[str],
        embeddings: list[list[float]]
    ) -> None:

        points = []

        for index, (
            chunk,
            embedding
        ) in enumerate(
            zip(chunks, embeddings)
        ):

            points.append(
                PointStruct(
                    id=index,
                    vector=embedding,
                    payload={
                        "text": chunk
                    }
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )