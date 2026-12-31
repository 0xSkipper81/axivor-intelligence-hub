# Axivor Recipes · offline MCP

Use this sample server to choose a request shape or inspect expected evidence before deciding whether to buy. It exposes **one** read-only tool with 161 possible operation names. The commercial engines, hosted subscriptions, HTTP clients and signing code are excluded. Bundled prices are indicative.

## Choose a setup

- **From source** — follow [local setup](../axivor-kit/README.md#local-mcp-client) for stdio clients including VS Code. No dependencies outside Python 3.10+.
- **From a release** — on Linux or macOS with python3 on PATH, use an MCPB-compatible client. Download axivor-recipes.mcpb from [GitHub Releases](https://github.com/0xSkipper81/axivor-intelligence-hub/releases). Compare its SHA-256 with fileSha256 in [server.json](../server.json) on the matching tag. Inspect the archive and approve installation only if the hash matches. If your client lacks MCPB support use the source setup.

Ask the client to call `axivor_recipe` with `{"operation":"audit_api_release"}`. Inspect the sample ledger client and identify the blocking change. For company data or a live quote, leave the offline server and follow the [separate buyer guide](../axivor-kit/README.md).

## Reproduce from the repository root

```sh
python3 -IB -m unittest discover -s tests -v
python3 -IB mcp/build.py axivor-recipes.mcpb
```

The build checks the registered digest. Running the tests requires no wallet, installation or internet access.

## Verify version 1.0.0

The [official Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.0xSkipper81%2Faxivor-recipes/versions/latest) identifies the latest available bundle. For [version 1.0.0](https://github.com/0xSkipper81/axivor-intelligence-hub/releases/tag/recipes-v1.0.0) the SHA-256 is `c9fcb30b37e35df024ad403b46cb36c1dd51ce44efa489d44554517c6e8a0e69`. From the download directory, run the following command and compare the entire digest before opening the file.

```sh
python3 -c 'import hashlib, pathlib; print(hashlib.sha256(pathlib.Path("axivor-recipes.mcpb").read_bytes()).hexdigest())'
```

The published 1.0.0 bundle uses the archived recipes-v1.0.0.json for reproducibility. Use the current [Developer Kit](../axivor-kit/README.md) for updated Web snapshot inputs and report examples. The archived bundle is offline and does not execute commercial operations.

Current source declares all four MCP hints. The tool reads bundled examples, makes no changes, returns the same example on repeat calls and never contacts an external service. These hints apply only to the local recipe lookup. To preserve the published 1.0.0 checksum, the release builder uses the original source archived in recipes_mcp-v1.0.0.py.txt alongside the frozen data.
