from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path

from pydantic import Field

SUPPORTED_EXTENSIONS = ("pdf", "docx")


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(
        description="Filesystem path to a PDF or DOCX file to convert to markdown"
    ),
) -> str:
    """Read a PDF or DOCX file from disk and convert its contents to markdown.

    Reads the file at the given path, infers the document type from its file
    extension, and converts the contents to markdown-formatted text. Supports
    PDF (.pdf) and Word (.docx) documents.

    When to use:
    - When you have a local file path and need the document's contents as markdown
    - When summarizing, searching, or otherwise processing the text of a PDF/DOCX

    When not to use:
    - When you already have the document bytes in memory; use
      binary_document_to_markdown instead
    - For unsupported formats (anything other than PDF or DOCX)

    Examples:
    >>> document_path_to_markdown("/path/to/report.pdf")
    '# Report\\n\\nContents...'
    >>> document_path_to_markdown("/path/to/notes.docx")
    '# Notes\\n\\n- item one\\n- item two'
    """
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"No file found at path: {file_path}")

    file_type = path.suffix.lstrip(".").lower()
    if file_type not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '.{file_type}'. "
            f"Supported types: {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    return binary_document_to_markdown(path.read_bytes(), file_type)
