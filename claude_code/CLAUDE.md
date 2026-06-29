# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A Python package of document-related tools (format conversion/processing) exposed over an **MCP server** (`FastMCP`, server name `"docs"`) for use by AI assistants.

## Commands

```bash
# Environment setup (uses uv)
uv venv
source .venv/bin/activate
uv pip install -e .          # editable install

# Run the MCP server (stdio transport)
uv run main.py

# Tests
uv run pytest                            # all tests
uv run pytest tests/test_document.py     # single file
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf  # single test
```

Requires Python >= 3.10. There is no configured linter/formatter in this repo.

## Architecture

- **`main.py`** — MCP server entrypoint. Creates the `FastMCP("docs")` instance and registers tools. Run via `mcp.run()` (stdio).
- **`tools/`** — Each module holds plain Python functions implementing one tool's logic, decoupled from the MCP layer. `math.py` (`add`) is the reference example for the tool-definition conventions below; `document.py` (`binary_document_to_markdown`) wraps `markitdown` to convert binary DOCX/PDF bytes → markdown.
- **`tests/`** — pytest. `tests/fixtures/` holds real sample documents (`mcp_docs.docx`, `mcp_docs.pdf`); document tests read these from disk and assert on conversion output.

### Registration is separate from definition — and required

A function in `tools/` is **not** an MCP tool until it is explicitly registered in `main.py`:

```python
from tools.math import add
mcp.tool()(add)        # registration is a deliberate, separate step
```

Note functions can exist in `tools/` without being registered (e.g. `binary_document_to_markdown` is implemented and tested but **not yet wired into `main.py`**). When adding a tool, write the function in `tools/`, then register it in `main.py`, then add a test against a fixture.

## Defining MCP Tools (from README)

Tools are defined as Python functions and registered with `mcp.tool()(my_function)`.

**Parameters:** use pydantic `Field` for every parameter description:

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """Comprehensive docstring here"""
```

**Tool descriptions (docstrings) should:**
- Begin with a one-line summary
- Provide a detailed explanation of functionality
- Explain when to use (and when *not* to use) the tool
- Include usage examples with expected input/output

`tools/math.py::add` follows this structure exactly and is the canonical template for new tools.
