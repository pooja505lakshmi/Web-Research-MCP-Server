import ipaddress
import os
import socket
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

try:
    from mcp.server import MCPServer as Server  # MCP SDK 2.x
except ImportError:
    from mcp.server.fastmcp import FastMCP as Server  # MCP SDK 1.x

load_dotenv(Path(__file__).resolve().parent / ".env")

mcp = Server("Web Research MCP Server")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ResearchMCP/1.0)"}


def is_public_url(url: str) -> bool:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False
    host = parsed.hostname.lower()
    if host == "localhost" or host.endswith((".local", ".internal")):
        return False
    try:
        return all(
            ipaddress.ip_address(item[4][0].split("%")[0]).is_global
            for item in socket.getaddrinfo(host, None)
        )
    except (socket.gaierror, ValueError):
        return False


@mcp.tool()
def search_web(query: str, max_results: int = 5) -> list[dict]:
    """Search the public web and return titles, URLs and snippets."""
    if not query.strip():
        raise ValueError("Please enter a search query.")
    key = os.getenv("TAVILY_API_KEY")
    if not key:
        raise ValueError("TAVILY_API_KEY is missing from the .env file.")

    body = {"query": query, "max_results": max(1, min(max_results, 8))}
    lowered = query.lower()
    if "mcp" in lowered or "model context protocol" in lowered:
        body["include_domains"] = ["modelcontextprotocol.io"]

    response = requests.post(
        "https://api.tavily.com/search",
        headers={"Authorization": f"Bearer {key}"},
        json=body,
        timeout=20,
    )
    response.raise_for_status()
    results = [
        {"title": r.get("title", ""), "url": r.get("url", ""),
         "snippet": r.get("content", "")[:500]}
        for r in response.json().get("results", [])
    ]
    if not results:
        raise ValueError("No search results found.")
    return results


@mcp.tool()
def read_webpage(url: str, max_chars: int = 6000) -> dict:
    """Read a public webpage and return its title and cleaned text (untrusted data)."""
    max_chars = max(500, min(max_chars, 12000))
    for _ in range(6):  # follow redirects, checking every address
        if not is_public_url(url):
            raise ValueError("Only public HTTP/HTTPS webpages are allowed.")
        response = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=False)
        if not response.is_redirect:
            break
        url = urljoin(url, response.headers["location"])
    else:
        raise ValueError("Too many redirects.")
    response.raise_for_status()

    content_type = response.headers.get("content-type", "").lower()
    if not any(kind in content_type for kind in ("text/html", "xhtml", "text/plain")):
        raise ValueError(f"Unsupported content type: {content_type}")

    title, text = url, response.text
    if "text/plain" not in content_type:
        soup = BeautifulSoup(response.content, "html.parser")
        if soup.title:
            title = soup.title.get_text(" ", strip=True) or url
        for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
            tag.decompose()
        text = soup.get_text(" ", strip=True)
    return {"url": url, "title": title, "text": " ".join(text.split())[:max_chars]}


@mcp.tool()
def research_web(query: str, max_results: int = 3) -> dict:
    """Search the web and return a compact research brief with source links."""
    return {
        "query": query,
        "note": "Based on search snippets. Open the source links to verify details.",
        "sources": search_web(query, max_results),
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
