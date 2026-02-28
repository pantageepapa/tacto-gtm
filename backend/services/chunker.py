import tiktoken
from langchain_text_splitters import RecursiveCharacterTextSplitter

_enc = tiktoken.get_encoding("cl100k_base")

_splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,
    chunk_overlap=50,
    length_function=lambda text: len(_enc.encode(text)),
    separators=["\n\n", "\n", ". ", " ", ""],
)


def chunk_text(text: str) -> list[str]:
    return _splitter.split_text(text)
