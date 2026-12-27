# Web Research MCP Server

A beginner-friendly MCP server that gives an AI client real public-web research capabilities through the **Model Context Protocol (MCP)**.

## ✨ Features

This MCP server provides three tools:

1. **search_web** – Searches the internet using the Tavily API and returns relevant results with titles, URLs, and snippets.
2. **read_webpage** – Reads public webpages and extracts their cleaned text.
3. **research_web** – Creates a compact research brief using web search results and source links.

The server uses Tavily for web search and supports webpage reading through HTTP requests.

## 🛠️ Technologies Used

- **Python** – Main programming language
- **Model Context Protocol (MCP)** – Exposes the server tools to AI clients
- **Tavily API** – Provides web search results
- **Requests** – Handles HTTP requests
- **BeautifulSoup4** – Extracts and cleans webpage content
- **Python-dotenv** – Loads API credentials from environment variables
  
## Project structure

```text
Web_Research_MCP_Server/
├── server.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
└── screenshots/
```

## 1. Install

Python 3.10 or newer is recommended.

### Windows PowerShell

```powershell
cd path\to\Web_Research_MCP_Server
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 2. Run with MCP Inspector

The easiest way to test the server is MCP Inspector:

```powershell
.\.venv\Scripts\mcp.exe dev server.py
```

If `mcp.exe` is not found, run:

```powershell
npx -y @modelcontextprotocol/inspector .\.venv\Scripts\python.exe server.py
```

Open the Inspector URL printed in the terminal. Connect to the server and open **Tools**.

## 3. Test the tools

Try these inputs in MCP Inspector:

### `search_web`
- `query`: `Model Context Protocol official documentation`
- `max_results`: `3`

Expected: a list of results containing titles, URLs, and snippets.

### `read_webpage`
Use a public URL returned by `search_web`, or:
- `url`: `https://modelcontextprotocol.io/introduction`
- `max_chars`: `3000`

Expected: a page title and extracted text. If that page changes or blocks automated requests, use another public URL from search results.

### `research_web`
- `query`: `What is the Model Context Protocol?`
- `max_results`: `3`

Expected: a research brief containing source titles, links, and snippets.

## 4. Connect to another MCP client

This server uses **stdio** transport. Configure an MCP-compatible desktop client with the absolute path to your Python executable and `server.py`.

Example configuration shape (replace paths with your own):

```json
{
  "mcpServers": {
    "web-research": {
      "command": "C:\\FULL\\PATH\\TO\\Web_Research_MCP_Server\\.venv\\Scripts\\python.exe",
      "args": ["C:\\FULL\\PATH\\TO\\Web_Research_MCP_Server\\server.py"]
    }
  }
}
```


## 📸 Project Screenshots

### 1. MCP Inspector Connected
screenshots/01_inspector_connected.png.png

### 2. Available MCP Tools
screenshots/02_tools_list.png.png

### 3. Search Web Tool
screenshots/03_search_web_test.png.png

### 4. Read Webpage Tool
screenshots/04_read_webpage_test.png.png

### 5. Research Web Tool
screenshots/05_research_web_test.png.png
01_inspector_connected.png.png
Add MCP Inspector test screenshots
31 minutes ago
02_tools_list.png.png
Add MCP Inspector test screenshots
31 minutes ago
03_search_web_test.png.png
Add MCP Inspector test screenshots
31 minutes ago
04_read_webpage_test.png.png
Add MCP Inspector test screenshots
31 minutes ago
05_research_web_test.png.png
