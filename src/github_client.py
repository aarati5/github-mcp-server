import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from mcp.server.mcpserver.exceptions import ToolError

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def github_get(path: str, params: dict | None = None):
    headers = {"Accept": "application/vnd.github+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        r = httpx.get(f"https://api.github.com{path}",
                      headers=headers, params=params, timeout=15)
    except httpx.RequestError as e:
        raise ToolError(f"Network error: {e}")

    if r.status_code in (403, 429) and r.headers.get("x-ratelimit-remaining") == "0":
        raise ToolError("GitHub rate limit khatam. Thodi der baad try karo.")
    if r.status_code == 404:
        raise ToolError("Not found. Owner/repo ka naam check karo.")
    if r.is_error:
        raise ToolError(f"GitHub API error {r.status_code}")
    return r.json()


def github_post(path: str, payload: dict):
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise ToolError("GITHUB_TOKEN set nahi hai.")
    headers = {"Accept": "application/vnd.github+json",
               "Authorization": f"Bearer {token}"}
    try:
        r = httpx.post(f"https://api.github.com{path}",
                       headers=headers, json=payload, timeout=15)
    except httpx.RequestError as e:
        raise ToolError(f"Network error: {e}")
    if r.is_error:
        raise ToolError(f"GitHub API error {r.status_code}. Token permission check karo.")
    return r.json()