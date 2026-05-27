import fitz

from fastapi import UploadFile


class ParserService:

    async def extract_text(
        self,
        file: UploadFile
    ) -> str:

        if file.filename.endswith(".txt"):

            content = await file.read()

            return content.decode("utf-8")

        if file.filename.endswith(".pdf"):

            pdf_bytes = await file.read()

            document = fitz.open(
                stream=pdf_bytes,
                filetype="pdf"
            )

            text = ""

            for page in document:

                text += page.get_text()

            return text

        raise ValueError("Unsupported file type")