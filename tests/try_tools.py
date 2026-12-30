import asyncio

from mcp import Client

from src.server import mcp


async def main():
    async with Client(mcp) as client:
        found = await client.call_tool("search_repos", {"query": "mcp server python"})
        print(found.structured_content)


asyncio.run(main())