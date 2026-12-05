"""Cliente MCP que exercita as tools do servidor de tarefas."""

import asyncio
import json

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> dict:
    parametros = StdioServerParameters(
        command="python", args=["servidor_mcp.py"]
    )
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            tools = await sessao.list_tools()
            nomes = [tool.name for tool in tools.tools]
            criar = await sessao.call_tool(
                "criar_tarefa", {"titulo": "tarefa via mcp"}
            )
            listar = await sessao.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": json.loads(criar.content[0].text),
                "listar_resultado": [
                    json.loads(item.text) for item in listar.content
                ],
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
