# github-mcp-server

A Model Context Protocol (MCP) server that lets Claude Desktop work with GitHub.
Built with Python and the official MCP Python SDK (v2).

## Demo

![Creating an issue from Claude Desktop with a preview step](docs/demo.png)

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
## Evals

12 prompts check tool selection (`gemini-3.5-flash-lite`).

- First run: 11/12. The model sent `confirm=True` when told not to ask.
- Fix: stricter tool description and a server-side preview requirement.
- Rerun: 11/12. That case passed; the "delete repository" prompt called the
  read-only `list_repos`. Results vary between runs.

Run: `python -m evals.run_evals` (needs `GEMINI_API_KEY` in `.env`)