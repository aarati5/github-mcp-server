# github-mcp-server

A Model Context Protocol (MCP) server that lets Claude Desktop work with GitHub.
Built with Python and the official MCP Python SDK (v2).

## Tools

| Tool | Type | What it does |
|---|---|---|
| `list_repos` | read | Lists a user's public repositories |
| `list_issues` | read | Lists open issues (pull requests excluded) |
| `search_repos` | read | Searches public repositories by keyword |
| `create_issue` | write | Previews, then creates an issue |

## Safety

- Writes are limited to an allowlist of repositories (`ALLOWED_REPOS`).
- `create_issue` returns a preview unless `confirm=True`. The model sets this flag,
  so the real human check is the client's tool approval prompt.
- Fine-grained GitHub token with minimal permissions, kept in `.env`.

## Setup (Windows)

```bat
git clone https://github.com/aarati5/github-mcp-server.git
cd github-mcp-server
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create `.env` with `GITHUB_TOKEN=your_token`.

## Claude Desktop config

```json
{
  "mcpServers": {
    "github": {
      "command": "C:\\path\\to\\github-mcp-server\\venv\\Scripts\\python.exe",
      "args": ["-m", "src.server"],
      "env": { "PYTHONPATH": "C:\\path\\to\\github-mcp-server" }
    }
  }
}
```