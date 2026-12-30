from mcp.server.mcpserver.exceptions import ToolError

from src.github_client import github_post

ALLOWED_REPOS = {"aarati5/mcp-test"}


def register(mcp):
    @mcp.tool()
    def create_issue(owner: str, repo: str, title: str,
                     body: str = "", confirm: bool = False) -> dict:
        """Create a GitHub issue. First call with confirm=False to preview,
        then set confirm=True only after the user approves."""
        if f"{owner}/{repo}" not in ALLOWED_REPOS:
            raise ToolError("Is repo mein write allowed nahi hai.")
        if not title.strip():
            raise ToolError("Title khaali nahi ho sakta.")
        if not confirm:
            return {"preview": {"repo": f"{owner}/{repo}",
                                "title": title, "body": body}}
        d = github_post(f"/repos/{owner}/{repo}/issues",
                        {"title": title, "body": body})
        return {"number": d["number"], "url": d["html_url"]}