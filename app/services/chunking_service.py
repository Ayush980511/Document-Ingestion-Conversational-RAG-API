from enum import Enum


class ChunkStrategy(str, Enum):

    FIXED = "fixed"

    RECURSIVE = "recursive"


class ChunkingService:

    def fixed_chunk(
        self,
        text: str,
        chunk_size: int = 500,
        overlap: int = 100
    ) -> list[str]:

        chunks = []

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk = text[start:end]

            chunks.append(chunk)

            start += chunk_size - overlap

        return chunks

    def recursive_chunk(
        self,
        text: str,
        chunk_size: int = 500
    ) -> list[str]:

        paragraphs = text.split("\n\n")

        chunks = []

        current_chunk = ""

        for paragraph in paragraphs:

            if (
                len(current_chunk)
                + len(paragraph)
                <= chunk_size
            ):

                current_chunk += (
                    paragraph + "\n\n"
                )

            else:

                if current_chunk:

                    chunks.append(
                        current_chunk.strip()
                    )

                current_chunk = (
                    paragraph + "\n\n"
                )

        if current_chunk:

            chunks.append(
                current_chunk.strip()
            )

        return chunks

    def chunk_text(
        self,
        text: str,
        strategy: ChunkStrategy
    ) -> list[str]:

        if strategy == ChunkStrategy.FIXED:

            return self.fixed_chunk(text)

        elif strategy == ChunkStrategy.RECURSIVE:

            return self.recursive_chunk(text)

        else:

            raise ValueError(
                "Invalid chunking strategy"
            )