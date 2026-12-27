# Web Research MCP Server

A beginner-friendly MCP server that gives an AI client real public-web research capabilities through the **Model Context Protocol (MCP)**.

## ✨ Features

This MCP server provides three tools:

1. **search_web** – Searches the internet using the Tavily API and returns relevant results with titles, URLs, and snippets.
2. **read_webpage** – Reads public webpages and extracts their cleaned text.
3. **research_web** – Creates a compact research brief using web search results and source links.

The server uses Tavily for web search and supports webpage reading through HTTP requests.

## Behaviour and limits

- Queries mentioning MCP or Model Context Protocol search only modelcontextprotocol.io.
- `search_web` returns up to 8 results.
- `read_webpage` returns 500 to 12,000 characters, follows redirects and blocks local or private addresses.
- `research_web` collects search snippets. It does not read full pages or write a summary.
- Web content is untrusted and may contain prompt injection.
- The address check does not protect against DNS rebinding.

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

Requires Node.js.

```powershell
npx -y @modelcontextprotocol/inspector .\.venv\Scripts\python.exe server.py
```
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
<img width="1917" height="907" alt="01_inspector_connected png" src="https://github.com/user-attachments/assets/894aa77c-f123-41de-831b-6d7503f1beac" />
### 2. Available MCP Tools
<img width="1905" height="921" alt="02_tools_list png" src="https://github.com/user-attachments/assets/2e4f5cf8-0acf-4cdf-bd53-3946b3de4354" />
### 3. Search Web Tool
<img width="1916" height="922" alt="03_search_web_test png" src="https://github.com/user-attachments/assets/06f98073-d584-4b5c-add9-a07c401f9bbf" />
### 4. Read Webpage Tool
<img width="1917" height="897" alt="04_read_webpage_test png" src="https://github.com/user-attachments/assets/0badf1da-7504-4f80-b752-371c815623bf" />
### 5. Research Web Tool
<img width="1906" height="897" alt="05_research_web_test png" src="https://github.com/user-attachments/assets/4afe9569-97d4-45d2-93f1-9a068d94296b" />


