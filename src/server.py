from mcp.server import MCPServer

from src.tools import read, write

mcp = MCPServer("github-mcp-server")
read.register(mcp)
write.register(mcp)

if __name__ == "__main__":
    mcp.run()