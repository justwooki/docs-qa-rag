from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

# Headings deeper than #-### are too small to be useful chunks on their own
HEADER_SPLITTER = MarkdownHeaderTextSplitter(
    headers_to_split_on=[("#", "h1"), ("##", "h2"), ("###", "h3")]
)
# Chunk size is set to 400 words, which is around 2000 characters
SIZE_SPLITTER = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=200)


def chunk_markdown(text: str) -> list[str]:
    """Split Markdown text into chunks.

    Args:
        text: Markdown text to split.

    Returns:
        list[str]: List of chunks.
    """
    docs = SIZE_SPLITTER.split_documents(HEADER_SPLITTER.split_text(text))
    chunks = [
        "\n".join([" > ".join(doc.metadata.values()), doc.page_content]) for doc in docs
    ]

    return chunks
