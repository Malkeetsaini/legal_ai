from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


class DocumentChunker:

    @staticmethod
    def chunk(text: str):

        splitter = (
            RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )
        )

        return splitter.split_text(text)