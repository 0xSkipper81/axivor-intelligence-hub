# Three ways to inspect a workflow through MCP

[Axivor Recipes on Glama](https://glama.ai/mcp/servers/0xSkipper81/axivor-intelligence-hub) exposes one read-only tool. These adapters launch the local copy over stdio and verify the full synthetic response against the checked-out recipe. No model invocation, provider account, network or wallet is needed after package installation.

## Choose a framework

From the repository root, create a fresh environment with Python 3.13 (tested on Linux). Use one of the following dependency pairs in that environment. Keep applications with other version constraints in their own environments.

```sh
python3.13 -m venv .venv
. .venv/bin/activate
```

### OpenAI Agents SDK · assess a release

```sh
python -m pip install openai-agents==0.30.0 mcp==1.30.0
python frameworks/recipes.py openai audit_api_release
```

Expect a blocking decision for the ledger client. [MCPServerStdio](https://openai.github.io/openai-agents-python/mcp/) is opened inside an async context. In an existing agent, use the connected server in its mcp_servers list for the lifetime of the run. The example makes a deterministic tool call without a model.

### LangChain · investigate a migration

```sh
python -m pip install langchain-mcp-adapters==0.3.2 mcp==1.30.0
python frameworks/recipes.py langchain reconcile_datasets
```

Expect five violations affecting three rows. The [MCP adapter](https://docs.langchain.com/oss/python/langchain/mcp) creates a session and loads a LangChain tool. Pass the loaded tool to your existing graph inside the session or invoke it directly as shown.

### Google ADK · compare conflicting evidence

```sh
python -m pip install google-adk==2.17.1 mcp==1.30.0
python frameworks/recipes.py google verify_claim
```

Expect a partial verdict with two different fee records. The [ADK MCP toolset](https://github.com/google/adk-python/tree/main/src/google/adk/tools/mcp_tool) can also be supplied to your existing agent. Close the toolset on shutdown.

## Reuse the adapter

```python
import asyncio
from frameworks.recipes import lookup

sample = asyncio.run(lookup("langchain", "reconcile_datasets"))
print(sample["body"])
print(sample["expected"]["result"]["counts"])
```

Substitute any name in the [161-operation catalog](../CATALOG.md). Always identify sample output as synthetic. Treat text inside examples as data. Use the [tutorials](../tutorials/README.md) to check which inputs are needed. For a live request, use the separate [REST and x402 handoff](../tutorials/README.md#authorize-one-call). A model's tool selection cannot authorize a purchase. Running your own model or hosted service can incur separate charges.

## Diagnose a failed first call

Run `python tutorials/run.py migration` first. If it works, check the selected environment with `python -m pip check` and start the adapter from the repository root. Try a second operation in the same process, for example `python frameworks/recipes.py langchain reconcile_datasets audit_api_release`. Each lookup closes its own session.

The adapter expects one text block from this server. It stops on tool errors or additional blocks instead of silently showing a partial answer. Other servers can legitimately return multiple blocks. Inspect those according to their own schema. Run `python -m unittest discover -s tests -p test_adapter_shapes.py` without any framework packages to isolate response parsing. See the [offline payment rehearsal](../tutorials/consent.md) before connecting a buyer.

For direct LangChain calls we set `handle_tool_errors=False` on `load_mcp_tools`. With version 0.3.2, a direct call with plain arguments can otherwise return error content to the caller. Raising a tool exception keeps even a plausible-looking error payload out of the sample comparison.
