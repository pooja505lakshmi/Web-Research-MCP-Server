from mcp.server.fastmcp import FastMCP
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import ipaddress
import socket

mcp = FastMCP("Web Research MCP Server")
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; ResearchMCP/1.0)"}

def is_public_url(url: str) -> bool:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        return False
    host = parsed.hostname.lower()
    if host in {"localhost"} or host.endswith((".local", ".internal")):
        return False
    try:
        addresses = socket.getaddrinfo(host, None)
        for item in addresses:
            ip = ipaddress.ip_address(item[4][0])
            if not ip.is_global:
                return False
    except (socket.gaierror, ValueError):
        return False
    return True

@mcp.tool()
def search_web(query: str, max_results: int = 5) -> list[dict]:
    """Search the public web and return titles, URLs, and short snippets."""
    if not query.strip():
        return [{"error": "Please enter a search query."}]
    max_results = max(1, min(max_results, 8))
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return [
            {
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            }
            for item in results
        ]
    except Exception as exc:
        return [{"error": f"Web search failed: {type(exc).__name__}: {exc}"}]

@mcp.tool()
def read_webpage(url: str, max_chars: int = 6000) -> dict:
    """Read a public webpage and return its title and cleaned text."""
    if not is_public_url(url):
        return {"error": "Only public HTTP/HTTPS webpages are allowed."}
    max_chars = max(500, min(max_chars, 12000))
    try:
        response = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=False)
        if 300 <= response.status_code < 400:
            return {"error": "Redirects are not followed. Use the destination URL directly."}
        response.raise_for_status()
        content_type = response.headers.get("content-type", "")
        if "text/html" not in content_type:
            return {"error": f"Unsupported content type: {content_type}"}
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
            tag.decompose()
        title = soup.title.get_text(" ", strip=True) if soup.title else url
        text = " ".join(soup.get_text(" ", strip=True).split())
        return {"url": url, "title": title, "text": text[:max_chars]}
    except requests.RequestException as exc:
        return {"error": f"Could not read webpage: {exc}"}

@mcp.tool()
def research_web(query: str, max_results: int = 3) -> dict:
    """Search the web and return a compact research brief with source links."""
    results = search_web(query, max_results)
    if results and "error" in results[0]:
        return {"query": query, "error": results[0]["error"], "sources": []}
    brief = []
    for result in results:
        brief.append({
            "title": result["title"],
            "url": result["url"],
            "snippet": result["snippet"]
        })
    return {
        "query": query,
        "note": "This is a source-based research brief. Open the source links to verify details.",
        "sources": brief
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
