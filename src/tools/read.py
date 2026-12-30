from src.github_client import github_get


def register(mcp):
    @mcp.tool()
    def list_repos(username: str) -> list[dict]:
        """List the public repositories of a GitHub user."""
        data = github_get(f"/users/{username}/repos",
                          {"per_page": 20, "sort": "updated"})
        return [{"name": d["name"], "stars": d["stargazers_count"],
                 "description": d["description"]} for d in data]

    @mcp.tool()
    def list_issues(owner: str, repo: str) -> list[dict]:
        """List open issues of one repository (pull requests excluded)."""
        data = github_get(f"/repos/{owner}/{repo}/issues",
                          {"state": "open", "per_page": 20})
        return [{"number": d["number"], "title": d["title"]}
                for d in data if "pull_request" not in d]

    @mcp.tool()
    def search_repos(query: str, limit: int = 5) -> list[dict]:
        """Search public GitHub repositories by keyword. Use when the owner is unknown."""
        data = github_get("/search/repositories",
                          {"q": query, "per_page": max(1, min(limit, 10))})
        return [{"full_name": d["full_name"], "stars": d["stargazers_count"],
                 "description": d["description"]} for d in data["items"]]