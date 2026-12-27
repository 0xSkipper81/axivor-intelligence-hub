"""Call the local Axivor recipe tool through a real framework. No model or wallet."""
import argparse
import asyncio
import json
from pathlib import Path
import sys

KIT = Path(__file__).resolve().parents[1] / "axivor-kit"
ARGS = ["-I", "-B", "-u", str(KIT / "recipes_mcp.py")]
RECIPES = json.loads((KIT / "recipes.json").read_text(encoding="utf-8"))
TOOL = "axivor_recipe"


def one_text(result):
    """This recipe server promises exactly one text block. Never discard extras."""
    if isinstance(result, dict):
        if result.get("isError") or result.get("is_error"):
            raise ValueError("MCP tool failed")
        result = result.get("content")
    elif hasattr(result, "content"):
        if getattr(result, "isError", False):
            raise ValueError("MCP tool failed")
        result = result.content
    if isinstance(result, str) and result.strip():
        return result
    if isinstance(result, list) and len(result) == 1:
        block = result[0]
        if isinstance(block, dict):
            kind, text = block.get("type"), block.get("text")
        else:
            kind, text = getattr(block, "type", None), getattr(block, "text", None)
        if kind == "text" and isinstance(text, str) and text.strip():
            return text
    raise ValueError("Expected one nonempty MCP text block")


async def openai_recipe(operation):
    from agents.mcp import MCPServerStdio

    async with MCPServerStdio(params={"command": sys.executable, "args": ARGS}) as server:
        tool, = await server.list_tools()
        if tool.name != TOOL:
            raise ValueError("Unexpected server")
        result = await server.call_tool(TOOL, {"operation": operation})
        return one_text(result)


async def langchain_recipe(operation):
    from langchain_mcp_adapters.client import MultiServerMCPClient
    from langchain_mcp_adapters.tools import load_mcp_tools

    client = MultiServerMCPClient({"recipes": {
        "command": sys.executable, "args": ARGS, "transport": "stdio"}})
    async with client.session("recipes") as session:
        tool, = await load_mcp_tools(session, handle_tool_errors=False)
        if tool.name != TOOL:
            raise ValueError("Unexpected server")
        result = await tool.ainvoke({"operation": operation})
        return one_text(result)


async def google_recipe(operation):
    from google.adk.tools.mcp_tool.mcp_toolset import McpToolset, StdioConnectionParams
    from mcp import StdioServerParameters

    toolset = McpToolset(connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(command=sys.executable, args=ARGS)))
    try:
        tool, = await toolset.get_tools()
        if tool.name != TOOL:
            raise ValueError("Unexpected server")
        result = await tool.run_async(args={"operation": operation}, tool_context=None)
        return one_text(result)
    finally:
        await toolset.close()


ADAPTERS = {"openai": openai_recipe, "langchain": langchain_recipe, "google": google_recipe}


async def lookup(framework, operation):
    text = await ADAPTERS[framework](operation)
    label, raw = text.split("\n", 1)
    data = json.loads(raw)
    if label != "Synthetic example only. No live call." or data != RECIPES[operation]:
        raise ValueError("Sample differs from this checkout")
    return data


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("framework", choices=ADAPTERS)
    parser.add_argument("operations", nargs="+")
    opts = parser.parse_args()
    for name in opts.operations:
        if name not in RECIPES:
            parser.error("Choose an operation from CATALOG.md")
        sample = await lookup(opts.framework, name)
        print(f"{opts.framework} · {name} · synthetic example · exact match")
        print(sample["expected"]["markdown"])


if __name__ == "__main__":
    asyncio.run(main())
