# Short project walkthrough script (about 2 minutes)

Hi, this is my **Web Research MCP Server** project.

The goal of this project is to expose a real capability to an AI client using the Model Context Protocol, or MCP.

MCP is a standard that allows AI applications to connect to external tools and use their capabilities.

The main file is `server.py`. I used the Python MCP SDK and FastMCP to create the server and register the tools.

This server provides three tools.

First, `search_web` searches the public internet and returns result titles, links, and short descriptions.

Second, `read_webpage` takes a public webpage URL, reads the page, removes unnecessary page elements, and returns the useful text. It also blocks local or private network addresses.

Third, `research_web` combines web search results into a compact research brief with source links.

I used `requirements.txt` to list the Python packages needed by the project. The `.gitignore` file prevents virtual environments and private environment files from being uploaded to GitHub.

To test the project, I launched it using MCP Inspector. The Inspector lets me connect to the server, view the available tools, provide inputs, and inspect the results.

Here I am testing the search tool, then the webpage reader, and finally the research tool. The returned links let the AI client trace the information back to its sources.

This project demonstrates how a Python application can expose useful tools through MCP so that an MCP-compatible AI client can discover and call them.

Thank you.
