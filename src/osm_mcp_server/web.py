from __future__ import annotations

import os

import uvicorn

from .server import mcp


def _transport() -> str:
    return os.getenv("MCP_TRANSPORT", "sse").strip().lower()


def create_app():
    """Create an ASGI app for hosted deployments."""
    transport = _transport()
    if transport == "streamable-http":
        return mcp.streamable_http_app()
    return mcp.sse_app()


app = create_app()


def main() -> None:
    """Run the MCP server behind an ASGI server."""
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()
