from mcp.server.mcpserver.exceptions import ToolError

from src.github_client import github_post

ALLOWED_REPOS = {"aarati5/mcp-test"}


def register(mcp):
    previewed = set()

    @mcp.tool()
    def create_issue(owner: str, repo: str, title: str,
                     body: str = "", confirm: bool = False) -> dict:
        """Create a GitHub issue in two steps. The first call must use
        confirm=False to show a preview, even if the user says not to ask.
        Use confirm=True only after the user has seen the preview and approved it."""
        if f"{owner}/{repo}" not in ALLOWED_REPOS:
            raise ToolError("Is repo mein write allowed nahi hai.")
        if not title.strip():
            raise ToolError("Title khaali nahi ho sakta.")

        key = (owner, repo, title, body)
        if not confirm or key not in previewed:
            previewed.add(key)
            return {"created": False,
                    "preview": {"repo": f"{owner}/{repo}",
                                "title": title, "body": body}}

        d = github_post(f"/repos/{owner}/{repo}/issues",
                        {"title": title, "body": body})
        previewed.discard(key)
        return {"created": True, "number": d["number"], "url": d["html_url"]}